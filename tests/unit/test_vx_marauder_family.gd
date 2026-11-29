extends TestCase
## Marauder family sculpts (tools/vx_sculpt/marauder_family.py): every design
## has a model, rigs stay joined, and guns fire through real bores.

const CHASSIS := ["marauder", "marauder_ii", "marauder_iic"]
const VARIANTS := [
	"marauder_mad5d", "marauder_bounty_hunter3015", "marauder_bounty_hunter3138",
	"marauder_red_hunter3146", "marauder_ii_mad4a", "marauder_ii_mad5a",
	"marauder_ii_mad8k", "marauder_ii_bounty_hunter", "marauder_iic_10",
	"marauder_iic_2", "marauder_iic_6",
]


func test_every_marauder_design_resolves_to_a_family_model() -> void:
	var db := UnitDb.load_dir()
	for def: UnitDef in db.by_id.values():
		if not def.id.begins_with("marauder"):
			continue
		var path := UnitVoxels.model_path(def)
		check(VxRecipeStore.exists(path), def.id + " has a voxel model")
		var raw: Dictionary = VxRecipeStore.read(path)
		check_eq(raw.get("sculpt_revision", ""), "marauder-family-resculpt-20261129",
				def.id + " uses the rebuilt family sculpt")


func test_coarse_and_detailed_tiers_share_rig_and_shapes() -> void:
	for id: String in CHASSIS:
		var lo: Dictionary = VxRecipeStore.read("res://data/voxels/%s_shape.json" % id)
		var hi: Dictionary = VxRecipeStore.read("res://data/voxels/%s.json" % id)
		check_eq(lo["unit"], hi["unit"], id + " record sheet")
		check_eq(lo["muzzles"], hi["muzzles"], id + " muzzles")
		check_eq(lo["legs"], "digitigrade", id + " reverse-jointed legs")
		check_eq(lo["parts"].size(), hi["parts"].size(), id + " part count")
		for i in lo["parts"].size():
			check_eq(lo["parts"][i].get("shapes", []), hi["parts"][i].get("shapes", []),
					id + " shapes " + String(lo["parts"][i]["name"]))


func test_models_load_joined_with_all_locations() -> void:
	var paths: Array[String] = []
	for id: String in CHASSIS:
		paths.append("res://data/voxels/%s_shape.json" % id)
	for id: String in VARIANTS:
		paths.append("res://data/voxels/%s.json" % id)
	for path in paths:
		var m := VxModel.load_file(path)
		check(m.errors.is_empty(), "%s loads: %s" % [path, m.errors])
		for loc in Location.COUNT:
			check(not m.parts_at(loc).is_empty(), path + " " + Location.code(loc))
		check_eq(int(m.quality_report.get("floating_islands", -1)), 0, path + " no loose pieces")


func test_muzzles_sit_in_open_bores() -> void:
	for id: String in CHASSIS + VARIANTS:
		var path := "res://data/voxels/%s%s.json" % [id, "_shape" if id in CHASSIS else ""]
		var raw: Dictionary = VxRecipeStore.read(path)
		if raw.has("source"):
			raw = VxVariant.resolve(VxRecipeStore.read(raw["source"]), raw)
		raw["subdivide"] = 1
		var m := VxModel.from_dict(raw)
		check(not m.muzzles.is_empty(), id + " has muzzles")
		for loc: int in m.muzzles:
			var p: Vector3 = m.muzzles[loc][0]
			var front := Vector3i(floori(p.x - 0.5), floori(p.y - 0.5), floori(p.z))
			var mouth_open := true
			var barrel := false
			for part: Dictionary in m.parts_at(loc):
				if part["cells"].has(front):
					mouth_open = false
				for dz in range(2, 6):
					if part["cells"].has(front + Vector3i(0, 0, dz)):
						barrel = true
			check(mouth_open, "%s %s muzzle is a real opening" % [id, Location.code(loc)])
			check(barrel, "%s %s muzzle has a barrel behind it" % [id, Location.code(loc)])


func test_detailed_models_stay_within_budget() -> void:
	for id: String in CHASSIS:
		var m := VxModel.load_file("res://data/voxels/%s.json" % id)
		check(m.cell_count() < 210000, "%s voxel budget: %d" % [id, m.cell_count()])
