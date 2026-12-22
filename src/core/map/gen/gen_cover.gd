class_name GenCover
extends RefCounted
## Woods and rough ground on open dry hexes. Woods come in clumps from a
## noise field, with heavy woods at the clump cores; rough ground leans
## towards hilltops and slopes.


static func apply(g: GenGrid, t: MapTheme, seed_value: int) -> void:
	_woods(g, t, seed_value + 101)
	_rough(g, t, seed_value + 202)


static func _woods(g: GenGrid, t: MapTheme, seed_value: int) -> void:
	var f := GenNoise.field(g, seed_value, t.woods_scale, 2)
	var woods := _best_ground(g, f, t.woods)
	for i: int in woods:
		g.token[i] = GenGrid.LIGHT_WOODS
	for i: int in GenNoise.top(f, woods, t.heavy):
		g.token[i] = GenGrid.HEAVY_WOODS


static func _rough(g: GenGrid, t: MapTheme, seed_value: int) -> void:
	var f := GenNoise.field(g, seed_value, 0.3, 2)
	for i in g.size():
		f[i] += 0.12 * g.level[i] + 0.15 * _steepness(g, i)
	for i: int in _best_ground(g, f, t.rough):
		g.token[i] = GenGrid.ROUGH


## The open hexes ranking highest in `f`, enough to cover `share` of the map.
static func _best_ground(g: GenGrid, f: PackedFloat32Array, share: float) -> Array:
	var open := g.open_ground()
	return GenNoise.top(f, open, minf(1.0, share * g.size() / maxi(1, open.size())))


static func _steepness(g: GenGrid, i: int) -> int:
	var s := 0
	for n in g.neighbors(i):
		s = maxi(s, absi(g.level[n] - g.level[i]))
	return s
