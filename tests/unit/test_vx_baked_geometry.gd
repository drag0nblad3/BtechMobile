extends TestCase
## File round-trip, version/build invalidation and corruption fallback.
## Synthetic geometry is tiny; CI separately bakes a real Atlas and loads it
## through the actual battle worker alongside normal recipe fallbacks.


func test_baked_model_preserves_surface_and_damage_order() -> void:
	var m := VxModel.new()
	m.id = "bake_fixture"
	m.name = "Bake fixture"
	m.colors.append(Color.WHITE)
	m.roles.append("armor")
	m._mat["armor"] = 0
	var cells := {}
	for c in [Vector3i(2, 0, 0), Vector3i.ZERO, Vector3i.RIGHT]:
		cells[c] = 0
	m.parts.append({"name": "ct", "loc": Location.CT, "parent": "", "joint": "", "pivot": Vector3.ZERO, "cells": cells})
	var touching := {Vector3i.LEFT: true}
	var part := VxPreparedGeometry.surface(cells, cells, touching, m.colors, VxPart.paint_mask(m), Vector3.ZERO, m.voxel_size)
	part["touching"] = touching
	part["paint_bounds"] = VxPart.bounds_of(cells)
	var data := {"model": m, "parts": {"ct": part}}
	var target := "user://test_bake_%d.vxb" % Time.get_ticks_usec()
	var logical := "res://data/voxels/fixture.json"
	check(VxBakedGeometry.write_file(target, logical, "revision", data))
	var decoded := VxBakedGeometry.read_file(target, logical, "revision")
	check(not decoded.is_empty())
	if not decoded.is_empty():
		var loaded: VxModel = decoded["model"]
		check_eq(loaded.parts[0]["cells"].keys(), cells.keys())
		check_eq(loaded.parts[0]["cells"], cells)
		check_eq(decoded["parts"], data["parts"])
		check_eq(loaded._mat, m._mat)
		check_eq(loaded.damage_orders, {})
		check_eq(VxDamage.new(loaded, {})._order(Location.CT, "a"), VxDamage.new(m, {})._order(Location.CT, "a"))
	check(VxBakedGeometry.read_file(target, logical, "new_revision").is_empty())
	check(VxBakedGeometry.read_file(target, logical + "wrong", "revision").is_empty())
	# Replace the last compressed byte: checksum rejects before decompression.
	var file := FileAccess.open(target, FileAccess.READ_WRITE)
	if file != null:
		var end := file.get_length() - 1
		file.seek(end)
		var old := file.get_8()
		file.seek(end)
		file.store_8(old ^ 1)
		file.close()
		check(VxBakedGeometry.read_file(target, logical, "revision").is_empty())
	else:
		check(false, "compiled fixture could not be reopened")
	DirAccess.remove_absolute(target)
	check(VxBakedGeometry.read_file(target, logical, "revision").is_empty())


func test_baked_support_team_surfaces_match_original_mesher() -> void:
	var path := VoxelAsset.DIR + "tracked_tank.json"
	for side in 2:
		var prepared := VoxelAsset.prepare(path, side)
		check(not prepared.is_empty(), "support recipe prepares")
		if prepared.is_empty():
			continue
		var model: VxModel = prepared["model"]
		for spec: Dictionary in model.parts:
			var p := VxPart.new()
			p.setup(spec, model)
			var entry: Dictionary = prepared["parts"][spec["name"]]
			p.touching = entry["touching"]
			p.rebuild()
			check_eq(p.faces_before_merge, entry["faces"])
			if p.mesh != null:
				check_eq(p.mesh.surface_get_arrays(0)[Mesh.ARRAY_VERTEX], entry["arrays"][Mesh.ARRAY_VERTEX])
			p.free()
		var key := VoxelAsset.baked_key(path, side)
		var target := "user://test_support_bake_%d_%d.vxb" % [Time.get_ticks_usec(), side]
		check(VxBakedGeometry.write_file(target, key, "test", prepared))
		var restored := VxBakedGeometry.read_file(target, key, "test")
		check(not restored.is_empty())
		if not restored.is_empty():
			check_eq(VxBakedGeometry.pack(key, "test", restored), VxBakedGeometry.pack(key, "test", prepared))
		check(VxBakedGeometry.read_file(target, VoxelAsset.baked_key(path, 1 - side), "test").is_empty())
		DirAccess.remove_absolute(target)
