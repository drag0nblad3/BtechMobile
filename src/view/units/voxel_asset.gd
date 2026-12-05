class_name VoxelAsset
extends RefCounted
## Voxel visuals for Battlefield Support Assets. This code never mutates
## AssetCard, the combat Unit, or the official damage state.
## All asset recipes, including whole infantry squads, have a 50k voxel cap.

const MAX_VOXELS := 50000
const DIR := "res://data/voxels/assets/"

static func recipe_for(def: UnitDef) -> String:
	if def.asset == null:
		return ""
	if def.id == "savior_repair_vehicle":
		return "savior_repair_vehicle"
	var c: AssetCard = def.asset
	if c.kind == AssetCard.BATTLE_ARMOR:
		return "battle_armor_elementals"
	if c.kind == AssetCard.INFANTRY:
		if c.mechanized or c.motive == "w":
			return "infantry_motorized"
		return "infantry_jump" if c.motive == "j" else "infantry_rifles"
	if c.kind == AssetCard.EMPLACEMENT:
		return "missile_emplacement" if c.has("IF") else "field_emplacement"
	if c.kind == AssetCard.VTOL:
		return "transport_vtol" if c.has("APC") else "attack_vtol"
	match c.motive:
		"h":
			return "hover_scout" if c.has("NOTUR") else "hover_tank"
		"w":
			return "wheeled_apc" if c.has("APC") else "wheeled_supply_truck"
		"t":
			return "lrm_carrier" if c.has("IF") else "tracked_tank"
	return ""


## Asset models intentionally do NOT use the eight-location Mech validator.
## The model painter / mesher is shared, while gameplay hit locations aren't.
static func model_from_dict(data: Dictionary) -> VxModel:
	var recipe: Dictionary = VxArtQuality.apply_asset(data)
	var m := VxModel.new()
	if int(recipe.get("voxel_cap", MAX_VOXELS)) > MAX_VOXELS:
		m.errors.append("declared asset cap exceeds 50000")
		return m
	m.voxel_size = float(recipe.get("voxel_size", 0.028))
	for material: Dictionary in recipe.get("materials", []):
		m._mat[material["name"]] = m.colors.size()
		m.colors.append(Color(material["color"]))
		m.roles.append(material.get("role", "armor"))
	for p: Dictionary in recipe.get("parts", []):
		m._add_part(p)
	VxRefine.apply(m, int(recipe.get("subdivide", 1)))
	for p: Dictionary in recipe.get("parts", []):
		m._paint(m.part(p["name"]).get("cells", {}), p.get("detail", []))
	if bool(recipe.get("exclusive_parts", false)):
		m._claim_exclusive_cells()
		m.quality_report = VxIntegrity.repair(m, recipe)
	if m.cell_count() > MAX_VOXELS:
		m.errors.append("asset exceeds 50000 voxels (%d)" % m.cell_count())
	return m


static func build(def: UnitDef, side: int) -> Node3D:
	var id := recipe_for(def)
	if id == "":
		return null
	return _build_file(DIR + id + ".json", side)


## A combat-vehicle record sheet uses its own model, not a generic tank.
static func build_record_vehicle(def: UnitDef, side: int) -> Node3D:
	if def.vehicle == null:
		return null
	return _build_file("res://data/voxels/vehicles/" + def.id + ".json", side)


## Battle armor loads the specific squad's visual recipe.
static func build_record_squad(def: UnitDef, side: int) -> Node3D:
	if def.battle_armor == null:
		return null
	return _build_file("res://data/voxels/battle_armor/" + def.id + ".json", side)


## Support recipes use a different painter/validator from Mechs and bake
## their original per-team vertex tint into the surface arrays.
static func model_path(def: UnitDef) -> String:
	if def.asset != null:
		var id := recipe_for(def)
		return DIR + id + ".json" if not id.is_empty() else ""
	if def.vehicle != null:
		return "res://data/voxels/vehicles/" + def.id + ".json"
	if def.battle_armor != null:
		return "res://data/voxels/battle_armor/" + def.id + ".json"
	return ""


static func baked_key(path: String, side: int) -> String:
	return "%s#team=%d" % [path, posmod(side, PlaceholderMech.SIDE_COLORS.size())]


static func prepare(path: String, side: int) -> Dictionary:
	var started := Time.get_ticks_msec()
	var data: Variant = VxRecipeStore.read(path)
	if not data is Dictionary:
		return {}
	var model := model_from_dict(data)
	if not model.errors.is_empty() or model.cell_count() > MAX_VOXELS:
		push_warning("VoxelAsset %s: %s" % [path, model.errors])
		return {}
	var color: Color = PlaceholderMech.SIDE_COLORS[posmod(side, PlaceholderMech.SIDE_COLORS.size())]
	for i in model.colors.size():
		if model.roles[i] == "armor":
			model.colors[i] = model.colors[i].lerp(color, 0.18)
	return VxPreparedGeometry.prepare_model(model, Time.get_ticks_msec() - started)


static func _build_file(path: String, side: int) -> Node3D:
	if not VxRecipeStore.exists(path):
		return null
	var prepared := VxBakedGeometry.load_bundled(baked_key(path, side))
	if prepared.is_empty():
		prepared = prepare(path, side)
	else:
		CrashMonitor.note("MODEL_BAKE", "%s team=%d decoded=%dms" % [path, side, int(prepared.get("decode_ms", 0))])
	if prepared.is_empty():
		return null
	var model: VxModel = prepared["model"]
	var root := Node3D.new()
	root.name = "VoxelAsset_" + path.get_file().get_basename()
	for spec: Dictionary in model.parts:
		var part := VxPart.new()
		var entry: Dictionary = prepared["parts"][spec["name"]]
		part.setup(spec, model, entry["paint_bounds"])
		root.add_child(part)
		part.touching = entry["touching"]
		part.apply_surface(entry)
	return root
