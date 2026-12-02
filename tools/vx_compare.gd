extends SceneTree
## Matched-view render for checking a sculpt against its reference picture:
## one model, orthographic, seen from the reference's angle, on white.
## yaw: degrees toward the 'Mech's left (0 = straight on the front),
## pitch: degrees looking down. Pair with tools/vx_sculpt/compare_sheet.py.
## xvfb-run -a godot --rendering-method gl_compatibility --resolution 900x1000 \
##   -s tools/vx_compare.gd -- out.png war_dog 25 20

var _frame := 0
var _out := ""
var _mech: Node3D
var _cam: Camera3D
var _dir := Vector3.BACK


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	_out = a[0]
	var yaw := deg_to_rad(float(a[2]) if a.size() > 2 else 25.0)
	var pitch := deg_to_rad(float(a[3]) if a.size() > 3 else 20.0)
	var stage := Node3D.new()
	root.add_child(stage)
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color.WHITE
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color("e6e9ee")
	env.ambient_light_energy = 0.7
	var we := WorldEnvironment.new()
	we.environment = env
	stage.add_child(we)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -150, 0)
	sun.light_energy = 1.1
	stage.add_child(sun)
	var m := VxMech.from_file("res://data/voxels/%s.json" % a[1])
	stage.add_child(m)
	_mech = m
	_dir = Vector3(-sin(yaw) * cos(pitch), sin(pitch), -cos(yaw) * cos(pitch))
	_cam = Camera3D.new()
	_cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	_cam.current = true
	stage.add_child(_cam)


func _bounds(n: Node) -> AABB:
	var out := AABB()
	var first := true
	for c in n.find_children("*", "MeshInstance3D", true, false):
		var mi := c as MeshInstance3D
		var b := mi.global_transform * mi.get_aabb()
		out = b if first else out.merge(b)
		first = false
	return out


func _process(_d: float) -> bool:
	_frame += 1
	if _frame == 3:  # meshes exist now: frame the whole model
		var box := _bounds(_mech)
		_cam.size = box.size.length() * 0.85
		_cam.look_at_from_position(box.get_center() + _dir * 20.0, box.get_center())
	if _frame < 8:
		return false
	root.get_texture().get_image().save_png(_out)
	quit()
	return true
