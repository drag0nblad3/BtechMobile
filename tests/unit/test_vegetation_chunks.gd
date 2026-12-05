extends TestCase
## Chunking must preserve the deterministic prop population and shadow policy.


func test_chunk_boundaries() -> void:
	check_eq(WoodsProps.chunk_for(Vector2i(7, 7)), Vector2i.ZERO)
	check_eq(WoodsProps.chunk_for(Vector2i(8, 8)), Vector2i.ONE)
	check_eq(WoodsProps.chunk_for(Vector2i(-1, -9)), Vector2i(-1, -2))


func test_woodland_batches_and_shadows() -> void:
	var map := open_map(24, 2)
	var woods := terrain().get_type("light_woods")
	for tile: MapTile in map.tiles.values():
		tile.terrain = woods
	var mobile := WoodsProps.build(map, false)
	var desktop := WoodsProps.build(map, true)
	var scatter := GroundScatter.build(map)
	check(mobile.get_child_count() > 6, "more than the six global tree variants")
	check_eq(mobile.get_child_count(), desktop.get_child_count(), "shadow policy does not change batches")
	var trees := 0
	var props := 0
	for i in mobile.get_child_count():
		var a := mobile.get_child(i) as MultiMeshInstance3D
		var b := desktop.get_child(i) as MultiMeshInstance3D
		trees += a.multimesh.instance_count
		check_eq(a.multimesh.instance_count, b.multimesh.instance_count)
		check_eq(a.cast_shadow, GeometryInstance3D.SHADOW_CASTING_SETTING_OFF)
		check_eq(b.cast_shadow, GeometryInstance3D.SHADOW_CASTING_SETTING_ON)
	for child in scatter.get_children():
		var batch := child as MultiMeshInstance3D
		props += batch.multimesh.instance_count
		check_eq(batch.cast_shadow, GeometryInstance3D.SHADOW_CASTING_SETTING_OFF)
	check_eq(trees, 48 * 3, "all light woods trees retained")
	check_eq(props, 48 * 3, "all light woods ground props retained")
	check_eq(DiagnosticMetrics.count_geometry(mobile, {}).y, trees, "diagnostics count all tree instances")
	mobile.free()
	desktop.free()
	scatter.free()
