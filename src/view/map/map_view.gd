class_name MapView
extends Node3D
## Renders a BattleMap: one MultiMesh of hex prisms per terrain type,
## plus woods, water and building props from their own helpers.

const SHADER := preload("res://src/view/shaders/terrain.gdshader")
const INSET := 0.985  ## Narrower seams: a continuous landscape with a legible hex grid.
## Hex top colors for ice, mud and snow (Surfaces), replacing the terrain's.
const SURFACE_TOPS := {"ice": Color("#b8d4e3"), "mud": Color("#5a4632"), "snow": Color("#e8ecef")}
## Shader pattern index per TerrainType.pattern (see terrain.gdshader).
const PATTERNS := {"grass": 0, "rocks": 1, "paving": 2, "rubble": 3, "riverbed": 4, "forest": 5}

var map: BattleMap
var buildings: BuildingProps
var building_scars := {}  ## Cosmetic wall holes per hex; kept across rebuilds.
var bridges: BridgeProps
var bridge_scars := {}  ## The same for bridge stonework.
var weather_tint := Color.WHITE
static var _terrain_mesh: Mesh
static var _terrain_noise: NoiseTexture2D
var _rebuild_pending := false
var _geometry_dirty := false
var _effects_dirty := false
var _fires: Node3D
var geometry_builds := 0  ## Diagnostics for smoke tests.
var effects_builds := 0


func build(battle_map: BattleMap) -> void:
	map = battle_map
	for task: Array in _build_tasks():
		task[1].call()


func build_staged(battle_map: BattleMap, progress: Callable) -> void:
	map = battle_map
	var tasks := _build_tasks()
	for i in tasks.size():
		await progress.call(tasks[i][0], 22.0 + 24.0 * float(i) / tasks.size())
		tasks[i][1].call()


func _build_tasks() -> Array:
	return [
		["Building terrain", _build_terrain],
		["Placing woods", func(): add_child(WoodsProps.build(map, OS.get_name() != "Android"))],
		["Placing ground details", func(): add_child(GroundScatter.build(map))],
		["Preparing water", func(): add_child(WaterSurfaces.build(map))],
		["Constructing bridges", _build_bridges],
		["Constructing buildings", _build_buildings],
		["Preparing environmental effects", _build_fire],
		["Finishing battlefield", func(): add_child(_ground_plane())],
	]


func _build_terrain() -> void:
	geometry_builds += 1
	if _terrain_noise == null:
		_terrain_noise = _noise_texture()
	if _terrain_mesh == null:
		_terrain_mesh = HexMesh.prism(HexLayout.HEX_SIZE * INSET)
	var range_ := map.level_range()
	var by_type := {}  # [TerrainType, surface] -> Array[MapTile]
	for t: MapTile in map.tiles.values():
		by_type.get_or_add([t.terrain, t.surface], []).append(t)
	for key: Array in by_type:
		add_child(_prism_layer(_terrain_mesh, by_type[key], key[0], _terrain_noise, range_, key[1]))



func _build_bridges() -> void:
	bridges = BridgeProps.build(map, bridge_scars)
	add_child(bridges)


func _build_buildings() -> void:
	buildings = BuildingProps.build(map, building_scars)
	add_child(buildings)


func _build_fire() -> void:
	effects_builds += 1
	_fires = FireProps.build(map)
	add_child(_fires)


## Full rebuild for changed terrain; detach immediately so old geometry
## cannot overlap the replacement for a frame.
func rebuild() -> void:
	for c in get_children():
		remove_child(c)
		c.queue_free()
	build(map)


## Multiple synchronous combat events can invalidate the same layer.
## Smoke/fire never need to regenerate terrain or buildings.
func queue_refresh(geometry: bool) -> void:
	_geometry_dirty = _geometry_dirty or geometry
	_effects_dirty = true
	if not _rebuild_pending:
		_rebuild_pending = true
		_flush_refresh.call_deferred()


func _flush_refresh() -> void:
	_rebuild_pending = false
	var geometry := _geometry_dirty
	var effects := _effects_dirty
	_geometry_dirty = false
	_effects_dirty = false
	if geometry:
		rebuild()
	elif effects:
		if is_instance_valid(_fires):
			remove_child(_fires)
			_fires.queue_free()
		_build_fire()


func _prism_layer(mesh: Mesh, tiles: Array, terrain: TerrainType, noise: Texture2D,
		range_: Vector2i, surface := "") -> MultiMeshInstance3D:
	var mm := MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	mm.use_colors = true
	mm.mesh = mesh
	mm.instance_count = tiles.size()
	for i in tiles.size():
		var t: MapTile = tiles[i]
		var top := HexLayout.tile_top(t)
		var height := top.y - HexLayout.BASE_Y
		mm.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3(1, height, 1)), top))
		mm.set_instance_color(i, _level_tint(t.floor_level(), range_, t.coord))
	var mat := ShaderMaterial.new()
	mat.shader = SHADER
	var own: Variant = map.colors.get(terrain.id)
	mat.set_shader_parameter("top_color", SURFACE_TOPS.get(surface, own if own != null else terrain.top_color))
	mat.set_shader_parameter("detail_color", own.darkened(0.25) if own != null else terrain.detail_color)
	mat.set_shader_parameter("noise_tex", noise)
	mat.set_shader_parameter("pattern", 0 if surface != "" else PATTERNS.get(terrain.pattern, 0))
	mat.set_shader_parameter("weather_tint", weather_tint)
	var inst := MultiMeshInstance3D.new()
	inst.name = "Terrain_%s%s" % [terrain.id, "_" + surface if surface != "" else ""]
	inst.multimesh = mm
	inst.material_override = mat
	return inst


## Cosmetic weather wash; retained when the terrain meshes rebuild.
func set_conditions(c: Conditions) -> void:
	weather_tint = Color("#9ca8bd") if c.night else Color("#c6d9f1") if c.cold > 0 \
			else Color("#f4d7b6") if c.heat > 0 else Color.WHITE
	for node in get_children():
		if node is MultiMeshInstance3D and node.material_override is ShaderMaterial:
			(node.material_override as ShaderMaterial).set_shader_parameter("weather_tint", weather_tint)


## Higher ground is slightly brighter so levels read at a glance.
func _level_tint(level: int, range_: Vector2i, coord: Vector2i = Vector2i.ZERO) -> Color:
	var span := maxf(1.0, range_.y - range_.x)
	var elevation := 0.78 + 0.22 * (level - range_.x) / span
	# Deterministic microvariation: adjacent tiles stay visually separate,
	# but rebuilding the map never makes the soil colors jump.
	var grain := float(posmod(coord.x * 73 + coord.y * 139, 23)) / 22.0
	var v := elevation * lerpf(0.965, 1.035, grain)
	return Color(v, v, v)


## Dark slab under the map; shows through the gaps as grid lines.
func _ground_plane() -> MeshInstance3D:
	var box := HexLayout.map_bounds(map)
	var plane := PlaneMesh.new()
	plane.size = Vector2(box.size.x, box.size.z)
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color("#101b22")
	mat.roughness = 1.0
	mat.diffuse_mode = BaseMaterial3D.DIFFUSE_LAMBERT  # see VxGrid.material
	plane.material = mat
	var inst := MeshInstance3D.new()
	inst.mesh = plane
	inst.position = box.get_center() + Vector3(0, HexLayout.BASE_Y, 0)
	return inst


func _noise_texture() -> NoiseTexture2D:
	var n := FastNoiseLite.new()
	n.noise_type = FastNoiseLite.TYPE_SIMPLEX_SMOOTH
	n.frequency = 0.02
	n.fractal_octaves = 4
	var tex := NoiseTexture2D.new()
	tex.width = 256
	tex.height = 256
	tex.seamless = true
	tex.generate_mipmaps = true
	tex.noise = n
	return tex
