extends SceneTree
## Sub-assembly review sheet for one voxel 'Mech: the whole model from front,
## side, eye-level three-quarter and rear, then every named sub-assembly the
## recipe lists under "assemblies" on its own, so a wrong part is fixed alone.
## Each cell is scaled to fill its frame. A recipe's "features" (what its
## references show, written before sculpting) are printed in the next free
## cell, to tick off against the views.
## xvfb-run -a godot --rendering-method gl_compatibility --resolution 1600x1000 \
##   -s tools/capture_assemblies.gd -- /tmp/blood_asp.png blood_asp

const CELL := 3.2
const COLS := 4
const VIEWS := [["front", 0.0], ["side", -90.0], ["3/4", -35.0], ["rear", 180.0]]

var out := ""
var frame := 0


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	out = args[0]
	var id: String = args[1]
	var path := "res://data/voxels/%s_shape.json" % id
	if args.size() > 2 and args[2] == "fine":
		path = "res://data/voxels/%s.json" % id
	var raw: Dictionary = VxRecipeStore.read(path)
	var names: Array = raw.get("assemblies", [])
	var stage := Node3D.new()
	root.add_child(stage)
	_light(stage)
	var cells: Array = []
	for v: Array in VIEWS:
		cells.append({"label": v[0], "yaw": v[1], "pitch": 0.0, "only": ""})
	for n: String in names:
		# Isolated parts are seen from above as well, so flat ones (toes,
		# vents, caps) show their outline.
		cells.append({"label": n, "yaw": -35.0, "pitch": -30.0, "only": n})
	var features: Array = raw.get("features", [])
	var rows := ceili((cells.size() + (1 if features.size() > 0 else 0)) / float(COLS))
	for i in cells.size():
		var c: Dictionary = cells[i]
		var holder := Node3D.new()
		stage.add_child(holder)
		holder.rotation.x = deg_to_rad(c["pitch"])
		var m := VxMech.from_file(path)
		holder.add_child(m)
		m.rotation.y = deg_to_rad(c["yaw"])
		var center := Vector3((i % COLS - (COLS - 1) / 2.0) * -CELL, -(i / COLS) * CELL, 0)
		var box := AABB()
		var first := true
		var size: float = m.model.voxel_size
		var basis := Basis(Vector3.RIGHT, deg_to_rad(c["pitch"])) * Basis(Vector3.UP, deg_to_rad(c["yaw"]))
		var chain := _chain(m, c["only"])
		for pn: String in m.parts.keys():
			var part: VxPart = m.parts[pn]
			var keep: bool = c["only"] == "" or pn == c["only"]
			if not keep:
				# Free unused parts: each holds shader instance slots, and a
				# sheet of whole 'Mechs runs out of them.
				if pn in chain:
					part.mesh = null
				elif is_instance_valid(part):
					part.free()
				if pn not in chain:
					m.parts.erase(pn)
				continue
			# Bounds straight from the grid: a cell sits at cell * voxel_size
			# in body space, whatever state the meshes are in.
			for cell: Vector3i in m.model.part(pn)["cells"]:
				var p: Vector3 = basis * (m.body.transform * (Vector3(cell) * size))
				if first:
					box = AABB(p, Vector3.ZERO)
					first = false
				else:
					box = box.expand(p)
		# Isolated parts are framed on their own centre and enlarged.
		var scale := 1.0
		if not first:
			var fit: float = 2.7 / maxf(maxf(box.size.x, box.size.y), 0.01)
			scale = clampf(fit, 0.5, 4.0)
		m.scale = Vector3.ONE * scale
		var mid := (box.get_center() if not first else Vector3(0, 1, 0)) * scale
		holder.position = center - mid
		var l := Label3D.new()
		l.text = c["label"]
		l.font_size = 40
		l.pixel_size = 0.004
		l.position = center + Vector3(0, -1.35, -1.5)
		l.rotation.y = PI
		stage.add_child(l)
	if features.size() > 0:
		var k := cells.size()
		var f := Label3D.new()
		f.text = "- " + "\n- ".join(PackedStringArray(features))
		f.font_size = 32
		f.pixel_size = 0.0035
		f.width = 1500.0
		f.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		f.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
		f.position = Vector3((k % COLS - (COLS - 1) / 2.0) * -CELL, -(k / COLS) * CELL, -1.5)
		f.rotation.y = PI
		stage.add_child(f)
	var cam := Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	var view := root.get_visible_rect().size
	cam.size = maxf(CELL * maxi(rows, 2), CELL * COLS * view.y / view.x) + 0.4
	cam.current = true
	stage.add_child(cam)
	var mid_y := -(rows - 1) * CELL / 2.0
	cam.look_at_from_position(Vector3(0, mid_y + 1.2, -40), Vector3(0, mid_y, 0))


## The isolated part and its parent parts, which carry it.
func _chain(m: VxMech, only: String) -> Array:
	var out := []
	var n := only
	while n != "":
		out.append(n)
		n = m.model.part(n).get("parent", "")
	return out


func _light(stage: Node3D) -> void:
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color("2a3038")
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color("e6e9ee")
	env.ambient_light_energy = 0.6
	var we := WorldEnvironment.new()
	we.environment = env
	stage.add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-35, 160, 0)
	sun.light_energy = 1.2
	stage.add_child(sun)


func _process(_d: float) -> bool:
	frame += 1
	if frame < 8:
		return false
	root.get_texture().get_image().save_png(out)
	quit()
	return true
