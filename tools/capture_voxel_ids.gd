extends SceneTree
## 4-view contact sheet (three-quarter, front, side, top) of any voxel recipes.
## Ids are data/voxels names without .json; one id gets a closer camera.
## xvfb-run -a godot --rendering-method gl_compatibility --resolution 1400x800 \
##   -s tools/capture_voxel_ids.gd -- /tmp/out marauder marauder_ii

var IDS: Array = []
const SPACING := 2.85
var output_dir := "/tmp/full-voxel-renders"
var stage: Node3D
var camera: Camera3D
var mechs: Array[Node3D] = []
var views := ["three_quarter", "front", "side", "top"]
var captures: Array[Image] = []
var step := 0
var frame := 0


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	if not args.is_empty():
		output_dir = args[0]
	IDS = args.slice(1)
	DirAccess.make_dir_recursive_absolute(output_dir)
	stage = Node3D.new()
	root.add_child(stage)
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color("232a32")
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color("e6e9ee")
	env.ambient_light_energy = 0.55
	var world := WorldEnvironment.new()
	world.environment = env
	stage.add_child(world)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-50, -40, 0)
	sun.light_energy = 1.2
	stage.add_child(sun)
	var ground := MeshInstance3D.new()
	var floor_mesh := BoxMesh.new()
	floor_mesh.size = Vector3(11.5, 0.08, 7.0)
	ground.mesh = floor_mesh
	ground.position.y = -0.09
	var floor_mat := StandardMaterial3D.new()
	floor_mat.albedo_color = Color("414952")
	ground.material_override = floor_mat
	stage.add_child(ground)
	for i in IDS.size():
		var file := "res://data/voxels/%s.json" % IDS[i]
		var node: Node3D
		if String(IDS[i]).contains("/"):  # vehicles/<id>, battle_armor/<id>
			node = VoxelAsset._build_file(file, 0)
			if node == null:
				printerr("VOXELIZE_ERROR|invalid asset %s" % IDS[i])
				quit(1)
				return
			node.scale = Vector3.ONE * 3.0
			print("VOXELIZED|%s" % IDS[i])
		else:
			var mech := VxMech.from_file(file)
			if not mech.model.errors.is_empty():
				printerr("VOXELIZE_ERROR|invalid model %s" % IDS[i])
				quit(1)
				return
			print("VOXELIZED|%s|%d|%d" % [IDS[i], mech.voxel_count(), mech.triangle_count()])
			node = mech
		node.position.x = (float(i) - (IDS.size() - 1) / 2.0) * SPACING
		stage.add_child(node)
		mechs.append(node)
	camera = Camera3D.new()
	camera.fov = 43
	camera.current = true
	stage.add_child(camera)
	_set_view()


func _set_view() -> void:
	var view: String = views[step]
	for mech: Node3D in mechs:
		mech.rotation.y = PI / 2.0 if view == "side" else 0.0
	var center := Vector3(0, 1.0, 0)
	var zoom := 1.0 if IDS.size() > 1 else 0.45
	match view:
		"three_quarter":
			camera.look_at_from_position(center + Vector3(3.8, 1.0, -6.6) * zoom, center)
		"front":
			camera.look_at_from_position(center + Vector3(0, 0.38, -6.7) * zoom, center)
		"side":
			camera.look_at_from_position(center + Vector3(0, 0.38, -6.7) * zoom, center)
		"top":
			camera.look_at_from_position(center + Vector3(0, 7.6, -0.01),
					center, Vector3(0, 0, 1))


func _process(_delta: float) -> bool:
	frame += 1
	if frame < 10:
		return false
	if root.get_camera_3d() != camera:
		printerr("VOXELIZE_ERROR|camera not current")
		quit(1)
		return true
	var shot := root.get_texture().get_image()
	if shot == null or shot.get_width() < 500:
		printerr("VOXELIZE_ERROR|viewport empty")
		quit(1)
		return true
	captures.append(shot)
	step += 1
	if step >= views.size():
		var tile_w := 1200
		var tile_h := 620
		var sheet := Image.create(tile_w, tile_h * captures.size(),
				false, Image.FORMAT_RGBA8)
		for i in captures.size():
			var tile: Image = captures[i]
			tile.convert(Image.FORMAT_RGBA8)
			tile.resize(tile_w, tile_h, Image.INTERPOLATE_LANCZOS)
			sheet.blit_rect(tile, Rect2i(0, 0, tile_w, tile_h),
					Vector2i(0, i * tile_h))
		var path := output_dir.path_join("_".join(PackedStringArray(IDS)).replace("/", "-").left(120) + ".png")
		if sheet.save_png(path) != OK:
			printerr("VOXELIZE_ERROR|image write failed: " + path)
			quit(1)
			return true
		print("VOXEL_RENDER|" + path)
		quit(0)
		return true
	frame = 0
	_set_view()
	return false
