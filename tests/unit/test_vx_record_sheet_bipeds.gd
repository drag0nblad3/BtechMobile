extends TestCase
## Every 'Mech design has a voxel model; the record-sheet bipeds
## (tools/vx_sculpt/biped.py) load joined and fire through open bores.

const BIPEDS := [
	"blood_asp", "hellstar", "naga", "regent", "stone_rhino", "bowman", "flamberge",
	"fire_falcon", "fafnir", "grand_crusader", "naginata", "o_bakemono", "viking",
	"anvil", "bombardier", "no_dachi", "patriot", "war_dog", "anubis", "osiris",
	"huron_warrior", "komodo", "men_shen",
	# Classics rebuilt from tools/vx_sculpt/classic_specs.py.
	"hunchback", "urbanmech", "king_crab", "summoner",
]


func test_every_mech_design_resolves_to_a_voxel_model() -> void:
	var db := UnitDb.load_dir()
	for def: UnitDef in db.by_id.values():
		if def.is_support():
			continue
		check(VxRecipeStore.exists(UnitVoxels.model_path(def)), def.id + " has a voxel model")


func test_bipeds_load_joined_with_all_locations() -> void:
	for id: String in BIPEDS:
		var m := VxModel.load_file("res://data/voxels/%s_shape.json" % id)
		check(m.errors.is_empty(), "%s loads: %s" % [id, m.errors])
		for loc in Location.COUNT:
			check(not m.parts_at(loc).is_empty(), id + " " + Location.code(loc))
		check_eq(int(m.quality_report.get("floating_islands", -1)), 0, id + " no loose pieces")


func test_variants_and_chassis_link_their_own_record_sheet() -> void:
	var db := UnitDb.load_dir()
	for def: UnitDef in db.by_id.values():
		if def.is_support() or not (def.sprite in BIPEDS):
			continue
		var m := VxModel.load_file(UnitVoxels.model_path(def))
		check(m.errors.is_empty(), "%s model loads: %s" % [def.id, m.errors])
		var raw: Dictionary = VxRecipeStore.read(UnitVoxels.model_path(def))
		if raw.has("source"):
			check_eq(raw["unit"], def.id, def.id + " variant overlay names its sheet")


func test_muzzles_sit_in_open_bores() -> void:
	for id: String in BIPEDS:
		var m := VxModel.load_file("res://data/voxels/%s_shape.json" % id)
		check(not m.muzzles.is_empty(), id + " has muzzles")
		for loc: int in m.muzzles:
			var p: Vector3 = m.muzzles[loc][0]
			var mouth := Vector3i(floori(p.x - 0.25), floori(p.y - 0.25), floori(p.z))
			var open := true
			for part: Dictionary in m.parts_at(loc):
				if part["cells"].has(mouth):
					open = false
			check(open, "%s %s muzzle is a real opening" % [id, Location.code(loc)])


func test_detailed_bipeds_stay_within_budget() -> void:
	for id: String in BIPEDS:
		var m := VxModel.load_file("res://data/voxels/%s.json" % id)
		check(m.cell_count() < 200000, "%s voxel budget: %d" % [id, m.cell_count()])


func test_named_sub_assemblies_are_attached_parts() -> void:
	# Weapon clusters, racks, barrels and hand-drawn extras are separate
	# parts, so tools/capture_assemblies.gd can review each one on its own.
	for id: String in BIPEDS:
		var path := "res://data/voxels/%s_shape.json" % id
		var raw: Dictionary = VxRecipeStore.read(path)
		var names: Array = raw.get("assemblies", [])
		check(not names.is_empty(), id + " lists its sub-assemblies")
		var m := VxModel.load_file(path)
		for n: String in names:
			var part: Dictionary = m.part(n)
			check(not part.is_empty() and not part["cells"].is_empty(), "%s/%s has cells" % [id, n])
			check(not String(part.get("parent", "")).is_empty(), "%s/%s is attached" % [id, n])
