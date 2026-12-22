class_name VxBlast
extends RefCounted
## One-shot voxel explosions: a fireball, a soot cloud and tumbling debris
## cubes in a single MultiMesh, animated by vx_blast.gdshader from one
## tweened parameter. The node frees itself when done.

const SHADER := preload("res://src/view/shaders/vx_blast.gdshader")

## Presets: cube counts, cube size, burst speed, seconds.
const KINDS := {
	"impact": {"fire": 8, "smoke": 5, "debris": 6, "cube": 0.065, "speed": 1.1, "time": 0.75},
	"impact_heavy": {"fire": 14, "smoke": 8, "debris": 12, "cube": 0.085, "speed": 1.6, "time": 0.95},
	"miss": {"fire": 0, "smoke": 5, "debris": 7, "cube": 0.055, "speed": 0.65, "time": 0.6,
		"smoke_color": Color(0.40, 0.37, 0.31), "debris_color": Color(0.33, 0.29, 0.25)},
	"jet_launch": {"fire": 1, "smoke": 9, "debris": 3, "cube": 0.065, "speed": 0.9, "time": 0.65,
		"smoke_color": Color(0.44, 0.40, 0.36), "debris_color": Color(0.41, 0.38, 0.34)},
	"jet_land": {"fire": 0, "smoke": 14, "debris": 8, "cube": 0.075, "speed": 1.1, "time": 0.80,
		"smoke_color": Color(0.45, 0.41, 0.36), "debris_color": Color(0.40, 0.37, 0.32)},
	"jet_splash": {"fire": 0, "smoke": 13, "debris": 8, "cube": 0.060, "speed": 0.95, "time": 0.68,
		"smoke_color": Color(0.42, 0.69, 0.74), "debris_color": Color(0.53, 0.78, 0.86)},
	"step": {"fire": 0, "smoke": 4, "debris": 2, "cube": 0.05, "speed": 0.35, "time": 0.42,
		"smoke_color": Color(0.42, 0.39, 0.33), "debris_color": Color(0.38, 0.35, 0.30)},
	"splash": {"fire": 0, "smoke": 5, "debris": 4, "cube": 0.055, "speed": 0.48, "time": 0.50,
		"smoke_color": Color(0.45, 0.68, 0.74), "debris_color": Color(0.55, 0.78, 0.84)},
	"fall": {"fire": 0, "smoke": 16, "debris": 12, "cube": 0.09, "speed": 1.0, "time": 1.0,
		"smoke_color": Color(0.34, 0.33, 0.31), "debris_color": Color(0.35, 0.34, 0.32)},
	"blast": {"fire": 26, "smoke": 14, "debris": 18, "cube": 0.11, "speed": 2.2, "time": 1.6, "shock": 1.3},
	"mech": {"fire": 56, "smoke": 22, "debris": 30, "cube": 0.13, "speed": 3.0, "time": 2.2, "shock": 2.1},
	"dust": {"fire": 0, "smoke": 30, "debris": 24, "cube": 0.14, "speed": 1.6, "time": 2.0,
		"smoke_color": Color(0.36, 0.33, 0.29), "debris_color": Color(0.42, 0.4, 0.37)},
}

static var _box: BoxMesh
static var _ring: TorusMesh


## Spawns a blast of `kind` (see KINDS) at a world position under holder.
static func spawn(holder: Node, at: Vector3, kind := "blast", seed := 0) -> MultiMeshInstance3D:
	var p: Dictionary = KINDS[kind]
	var rng := RandomNumberGenerator.new()
	rng.seed = seed if seed != 0 else hash(at)
	var mm := MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	mm.use_custom_data = true
	mm.mesh = _cube()
	var parts: Array = []  # [w, count]
	for k: String in ["fire", "smoke", "debris"]:
		parts.append([{"fire": 0.0, "smoke": 0.5, "debris": 1.0}[k], int(p[k])])
	mm.instance_count = int(p["fire"]) + int(p["smoke"]) + int(p["debris"])
	var i := 0
	var s: float = p["cube"]
	for part: Array in parts:
		for n in part[1]:
			var dir := Vector3(rng.randf_range(-1, 1), rng.randf_range(0.1, 1.0), rng.randf_range(-1, 1)).normalized()
			var vel := dir * float(p["speed"]) * rng.randf_range(0.4, 1.0)
			if part[0] == 1.0:
				vel.y += float(p["speed"]) * 0.8
			var size := s * rng.randf_range(0.6, 1.3) * (0.6 if part[0] == 1.0 else 1.0)
			mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * size / 0.1), Vector3.ZERO))
			mm.set_instance_custom_data(i, Color(vel.x, vel.y, vel.z, part[0]))
			i += 1
	var inst := MultiMeshInstance3D.new()
	inst.name = "Blast"
	inst.multimesh = mm
	inst.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	inst.extra_cull_margin = 4.0  # cubes fly well outside the instances' bounds
	var mat := ShaderMaterial.new()
	mat.shader = SHADER
	for key: String in ["smoke_color", "debris_color"]:
		if p.has(key):
			mat.set_shader_parameter(key, p[key])
	inst.material_override = mat
	holder.add_child(inst)
	if inst.is_inside_tree():
		inst.global_position = at
	else:
		inst.position = at
	var tw := inst.create_tween()
	tw.tween_method(func(v: float) -> void: mat.set_shader_parameter("t", v), 0.0, 1.0, float(p["time"]))
	tw.tween_callback(inst.queue_free)
	if p.has("shock"):
		_shock(inst, float(p["shock"]))
	return inst


## Big explosions also light their surroundings and push out a pressure ring.
## Children of the blast, so they are freed with it.
static func _shock(blast: Node3D, reach: float) -> void:
	var glare := OmniLight3D.new()
	glare.name = "Glare"
	glare.light_color = Color("#ffb060")
	glare.light_energy = 2.5
	glare.omni_range = reach * 2.0
	glare.shadow_enabled = false
	blast.add_child(glare)
	if _ring == null:
		_ring = TorusMesh.new()
		_ring.inner_radius = 0.90
		_ring.outer_radius = 1.0
		_ring.rings = 32
		_ring.ring_segments = 4
	var ring := MeshInstance3D.new()
	ring.name = "Shock"
	ring.mesh = _ring
	ring.material_override = ShotFx.material()
	ring.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	ring.set_instance_shader_parameter("hue", Color("#ffd9a0", 0.8))
	ring.position.y = -0.3
	ring.scale = Vector3.ONE * 0.1
	blast.add_child(ring)
	var tw := blast.create_tween().set_parallel()
	tw.tween_property(glare, "light_energy", 0.0, 0.45)
	tw.tween_property(ring, "scale", Vector3(reach, 0.4, reach), 0.42).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	tw.tween_method(func(v: float) -> void: ring.set_instance_shader_parameter("strength", v), 1.0, 0.0, 0.42)
	tw.chain().tween_callback(ring.hide)


static func _cube() -> BoxMesh:
	if _box == null:
		_box = BoxMesh.new()
		_box.size = Vector3.ONE * 0.1
	return _box
