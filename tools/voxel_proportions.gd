extends SceneTree
## Proportion check for generated 'Mechs: leg length and limb thickness as
## fractions of the model, against targets measured off miniature photos
## (spec "proportions", written into the recipe). Off by more than 15% = OFF.
## godot --headless -s tools/voxel_proportions.gd -- blood_asp regent

const TOLERANCE := 0.15


func _init() -> void:
	for id: String in OS.get_cmdline_user_args():
		var m := VxModel.load_file("res://data/voxels/%s_shape.json" % id)
		var raw: Dictionary = VxRecipeStore.read("res://data/voxels/%s_shape.json" % id)
		var got := measure(m)
		var want: Dictionary = raw.get("proportions", {})
		var line := id
		for k: String in got:
			line += "  %s=%.2f" % [k, got[k]]
			if want.has(k):
				var off := absf(got[k] - float(want[k])) / maxf(float(want[k]), 0.01)
				line += "/%.2f %s" % [float(want[k]), "OK" if off <= TOLERANCE else "OFF"]
		print(line)
	quit()


## Bounds per part name, from the shape grid.
static func _box(m: VxModel, names: Array) -> AABB:
	var box := AABB()
	var first := true
	for pd: Dictionary in m.parts:
		if pd["name"] not in names:
			continue
		for c: Vector3i in pd["cells"]:
			if first:
				box = AABB(Vector3(c), Vector3.ONE)
				first = false
			else:
				box = box.expand(Vector3(c)).expand(Vector3(c) + Vector3.ONE)
	return box


static func measure(m: VxModel) -> Dictionary:
	var all := []
	for pd: Dictionary in m.parts:
		all.append(pd["name"])
	var whole := _box(m, all)
	var torso := _box(m, ["ct", "lt", "rt"])
	var shin := _box(m, ["ll_shin"])
	var fore := _box(m, ["la_fore"])
	var rfore := _box(m, ["ra_fore"])
	if rfore.size.x > fore.size.x:  # arms can differ: measure the bigger gun
		fore = rfore
	var hip := 0.0
	for pd: Dictionary in m.parts:
		if pd["name"] == "ll":
			hip = float(pd["pivot"].y)
	var out := {"legs": (hip - whole.position.y) / whole.size.y,
		"shin": shin.size.x / torso.size.x, "depth": torso.size.z / torso.size.x}
	if fore.size.x > 0.0:
		out["forearm"] = fore.size.x / torso.size.x
	return out
