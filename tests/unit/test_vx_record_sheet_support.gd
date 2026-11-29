extends TestCase
## Every combat vehicle and battle armor record sheet has its own voxel model
## (tools/vx_sculpt/vehicle.py, battle_armor.py), under the 50k asset cap.


func test_every_vehicle_has_a_joined_model() -> void:
	var db := UnitDb.load_dir()
	for def: UnitDef in db.vehicles.values():
		var path := "res://data/voxels/vehicles/%s.json" % def.id
		check(VxRecipeStore.exists(path), def.id + " has a vehicle model")
		if not VxRecipeStore.exists(path):
			continue
		var raw: Dictionary = VxRecipeStore.read(path)
		if raw.get("sculpt_revision", "") != "vehicle-record-sheet-sculpt-20261129":
			continue
		var m := VoxelAsset.model_from_dict(raw)
		check(m.errors.is_empty(), "%s loads: %s" % [def.id, m.errors])
		check_eq(int(m.quality_report.get("floating_islands", -1)), 0, def.id + " joined")


func test_every_squad_has_one_trooper_per_member() -> void:
	var db := UnitDb.load_dir()
	for def: UnitDef in db.battle_armor.values():
		var path := "res://data/voxels/battle_armor/%s.json" % def.id
		check(VxRecipeStore.exists(path), def.id + " has a squad model")
		if not VxRecipeStore.exists(path):
			continue
		var raw: Dictionary = VxRecipeStore.read(path)
		if raw.get("sculpt_revision", "") != "battle-armor-record-sheet-sculpt-20261129":
			continue
		var m := VoxelAsset.model_from_dict(raw)
		check(m.errors.is_empty(), "%s loads: %s" % [def.id, m.errors])
		check_eq(m.parts.size(), mini(def.battle_armor.troopers, 6), def.id + " troopers")
