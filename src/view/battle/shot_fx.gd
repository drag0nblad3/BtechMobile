class_name ShotFx
extends RefCounted
## Transient visual-only weapon trails: beams, forked PPC bolts, flame cones,
## tracer bursts and missile salvos. No raycasts, physics or particles, and
## one shared material (shot.gdshader). Each shot's root frees itself.

const MAX_ACTIVE := 28
const BEAM_TIME := 0.18
const PROJECTILE_TIME := 0.34
const SHADER := preload("res://src/view/shaders/shot.gdshader")
const SMOKE := Color(0.80, 0.77, 0.72, 0.5)
const MAX_ROUNDS := 5  ## Drawn per shot; rules count the real missiles.

static var _material: ShaderMaterial
static var _tube: CylinderMesh
static var _cone: CylinderMesh


static func arrival_time(weapon: String) -> float:
	return 0.0 if style(weapon) in ["ppc", "laser", "flame"] else PROJECTILE_TIME


## Weapon families intentionally use different silhouettes and colors.
static func style(weapon: String) -> String:
	var w := weapon.to_lower()
	if "ppc" in w:
		return "ppc"
	if "laser" in w or "pulse" in w or "er_laser" in w:
		return "laser"
	if "flamer" in w or "plasma" in w:
		return "flame"
	if "lrm" in w or "srm" in w or "mrm" in w or "atm" in w or "missile" in w or "rocket" in w or "arrow" in w or "thunderbolt" in w:
		return "missile"
	return "ballistic"


static func tint(kind: String) -> Color:
	match kind:
		"ppc": return Color("#83c9ff")
		"laser": return Color("#ff2a1c")
		"flame": return Color("#ffb350")
		"missile": return Color("#ff9a3c")
		_: return Color("#ffc860")


## Stable aim deviation. Misses are visibly off-target without introducing
## new randomness in combat/replays or changing the game state.
static func miss_offset(attacker: int, target: int, weapon: String) -> Vector3:
	var seed := absi(attacker * 97 + target * 193 + weapon.length() * 53)
	var angle := float(seed % 360) * PI / 180.0
	var radius := 0.46 + float(seed % 5) * 0.12
	return Vector3(cos(angle) * radius, -0.18, sin(angle) * radius)


## Rounds drawn for one shot: LRM-type racks fly in fives, SRMs in pairs and
## autocannons fire a short burst. Purely visual; never read by the rules.
static func rounds(weapon: String) -> int:
	var w := weapon.to_lower()
	match style(w):
		"missile":
			if "srm" in w or "streak" in w:
				return 2
			return 1 if "arrow" in w or "thunderbolt" in w or "narc" in w else MAX_ROUNDS
		"ballistic":
			return 1 if "gauss" in w and not "hag" in w else 3
	return 1


static func spawn(holder: Node3D, start: Vector3, end: Vector3,
		weapon: String, hit: bool) -> Node3D:
	if start.distance_to(end) < 0.12 or holder.get_tree().get_node_count_in_group("battle_shot") >= MAX_ACTIVE:
		return null
	var kind := style(weapon)
	var root := Node3D.new()
	root.name = "ShotTrail"
	root.set_meta("shot_from", start)
	root.set_meta("shot_to", end)
	root.set_meta("shot_hit", hit)
	root.add_to_group("battle_shot")
	holder.add_child(root)
	var life := BEAM_TIME
	match kind:
		"ppc": _ppc(root, start, end)
		"laser": _laser(root, start, end, "pulse" in weapon.to_lower())
		"flame": _flame(root, start, end)
		_:
			life = PROJECTILE_TIME + 0.12
			_volley(root, start, end, weapon.to_lower(), kind)
	var dispose := root.create_tween()
	dispose.tween_interval(life + 0.02)
	dispose.tween_callback(root.queue_free)
	return root


static func _laser(root: Node3D, a: Vector3, b: Vector3, pulse: bool) -> void:
	var hue := tint("laser")
	var core := _beam(root, a, b, 0.020, hue, 0.55)
	var haze := _beam(root, a, b, 0.065, Color(hue, 0.65), 0.0)
	if not pulse:
		_fade([core, haze], BEAM_TIME)
		return
	var blink := root.create_tween()  # pulse lasers stutter instead of holding
	blink.tween_method(func(t: float) -> void:
		var on := 1.0 if fmod(t * 3.0, 1.0) < 0.6 else 0.12
		for line: MeshInstance3D in [core, haze]:
			line.set_instance_shader_parameter("strength", on), 0.0, 0.999, BEAM_TIME)


## A straight core with a forked arc crawling around it.
static func _ppc(root: Node3D, a: Vector3, b: Vector3) -> void:
	var hue := tint("ppc")
	var lines: Array = [_beam(root, a, b, 0.034, hue, 1.0),
		_beam(root, a, b, 0.11, Color("#3f7dff", 0.5), 0.0)]
	var rng := RandomNumberGenerator.new()  # own seed: never the rules' dice
	rng.seed = hash([a, b])
	var steps := clampi(int(a.distance_to(b) * 1.6), 4, 12)
	var arc: Array[Transform3D] = []
	var from := a
	for i in range(1, steps + 1):
		var to := a.lerp(b, float(i) / steps)
		if i < steps:
			to += Vector3(rng.randf_range(-1, 1), rng.randf_range(-1, 1), rng.randf_range(-1, 1)) * 0.15
		arc.append(_span(from, to, 0.013))
		from = to
	var bolt := _batch(root, "Arc", steps, hue.lightened(0.35), 1.0)
	for i in steps:
		bolt.multimesh.set_instance_transform(i, arc[i])
	lines.append(bolt)
	_fade(lines, BEAM_TIME)


static func _flame(root: Node3D, a: Vector3, b: Vector3) -> void:
	if _cone == null:
		_cone = _cylinder(0.12)
	var outer := _beam(root, a, b, 0.20, Color(1.0, 0.42, 0.10, 0.75), 0.15, _cone)
	var inner := _beam(root, a, b, 0.09, Color(1.0, 0.80, 0.30, 0.95), 0.2, _cone)
	_fade([outer, inner], BEAM_TIME)


## Moving rounds, each with its own streak. The last round lands exactly at
## PROJECTILE_TIME, when the resolved damage is shown.
static func _volley(root: Node3D, a: Vector3, b: Vector3, weapon: String, kind: String) -> void:
	var missile := kind == "missile"
	var gauss := "gauss" in weapon
	var hue := Color("#9fdcff") if gauss else tint(kind)
	var n := rounds(weapon)
	var body := _batch(root, "Projectile", n, hue, 0.4 if missile else 0.8)
	var trail := _batch(root, "Streak", n, SMOKE if missile else Color(hue, 0.7), 0.0 if missile else 0.4)
	var size := 0.030 if missile else 0.026 if gauss else 0.017
	var length := 0.05 if missile else 0.09
	var tail := 0.30 if missile else 0.9 if gauss else 0.12
	var side := (b - a).cross(Vector3.UP).normalized() if absf((b - a).normalized().y) < 0.99 else Vector3.RIGHT
	var lob := minf(2.2, a.distance_to(b) * 0.18) if missile else 0.0
	var lag := 0.22 / maxf(1.0, n - 1.0) if n > 1 else 0.0
	var at := func(i: int, t: float) -> Vector3:
		var p := a.lerp(b, t) + Vector3.UP * sin(t * PI) * lob
		if missile and n > 1:  # spread out in flight, converge on the target
			var turn := TAU * i / n + t * 4.0
			p += (side * cos(turn) + Vector3.UP * sin(turn)) * 0.15 * sin(t * PI)
		return p
	var place := func(t: float) -> void:
		for i in n:
			var u := clampf((t - lag * i) / (1.0 - lag * (n - 1)), 0.0, 1.0)
			var flying := u > 0.0 and u < 1.0
			var tip: Vector3 = at.call(i, u)
			var span := _span(at.call(i, maxf(0.0, u - length)), tip, size)
			body.multimesh.set_instance_transform(i, span if flying else _hidden(tip))
			trail.multimesh.set_instance_transform(i, _span(at.call(i, maxf(0.0, u - tail)), tip, size * 0.8) if u > 0.0 else _hidden(tip))
	place.call(0.0)
	var travel := root.create_tween()
	travel.tween_method(place, 0.0, 1.0, PROJECTILE_TIME)
	travel.tween_method(func(v: float) -> void:
		trail.set_instance_shader_parameter("strength", v), 1.0, 0.0, 0.12)


## Thins and dims together, so a beam decays rather than switching off.
static func _fade(lines: Array, seconds: float) -> void:
	for line: GeometryInstance3D in lines:
		line.create_tween().tween_method(func(v: float) -> void:
			line.set_instance_shader_parameter("strength", v), 1.0, 0.0, seconds) \
				.set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)


static func _beam(parent: Node3D, a: Vector3, b: Vector3, radius: float,
		color: Color, heat: float, mesh: Mesh = null) -> MeshInstance3D:
	var line := MeshInstance3D.new()
	line.mesh = mesh if mesh != null else _tube_mesh()
	line.transform = _span(a, b, radius)
	_style(line, color, heat)
	parent.add_child(line)
	return line


static func _batch(parent: Node3D, title: String, count: int, color: Color, heat: float) -> MultiMeshInstance3D:
	var mm := MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	mm.mesh = _tube_mesh()
	mm.instance_count = count
	var inst := MultiMeshInstance3D.new()
	inst.name = title
	inst.multimesh = mm
	inst.extra_cull_margin = 2.0
	_style(inst, color, heat)
	parent.add_child(inst)
	return inst


static func _style(node: GeometryInstance3D, color: Color, heat: float) -> void:
	node.material_override = material()
	node.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	node.set_instance_shader_parameter("hue", color)
	node.set_instance_shader_parameter("heat", heat)
	node.set_instance_shader_parameter("strength", 1.0)


static func material() -> ShaderMaterial:
	if _material == null:
		_material = ShaderMaterial.new()
		_material.shader = SHADER
	return _material


static func _tube_mesh() -> CylinderMesh:
	if _tube == null:
		_tube = _cylinder(1.0)
	return _tube


## Unit tube (radius 1, height 1) that _span stretches between two points.
static func _cylinder(bottom: float) -> CylinderMesh:
	var mesh := CylinderMesh.new()
	mesh.top_radius = 1.0
	mesh.bottom_radius = bottom
	mesh.height = 1.0
	mesh.radial_segments = 8
	mesh.rings = 0
	return mesh


static func _span(a: Vector3, b: Vector3, radius: float) -> Transform3D:
	var d := b - a
	var length := d.length()
	if length < 0.001:
		return _hidden(b)
	var up := d / length
	var turn := Basis(Quaternion(Vector3.UP, up)) if up.y > -0.999 else Basis(Vector3.RIGHT, PI)
	return Transform3D(turn * Basis.from_scale(Vector3(radius, length, radius)), (a + b) * 0.5)


## Collapsed, but never singular, so the renderer can still invert it.
static func _hidden(at: Vector3) -> Transform3D:
	return Transform3D(Basis.from_scale(Vector3.ONE * 0.0001), at)
