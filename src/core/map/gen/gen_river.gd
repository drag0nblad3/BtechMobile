class_name GenRiver
extends RefCounted
## A river from one map edge to the opposite one, following low ground.
## Its surface never climbs downstream, so it cuts a gully through any
## rise it has to cross. Mostly Depth 1, with deeper pools if it is wide.


static func apply(g: GenGrid, t: MapTheme, rng: RandomNumberGenerator, seed_value: int, fords := false) -> void:
	if rng.randf() >= t.river_chance:
		return
	var path := _course(g, rng, seed_value)
	var river := _carve(g, t, rng, path)
	if fords and path.size() >= 6:
		# Two spaced shallow crossings, only on the river's own footprint.
		# Keep deep pools elsewhere and let normal roads/bridges follow.
		for frac: float in [0.33, 0.67]:
			_ford(g, river, path[clampi(roundi((path.size() - 1) * frac), 1, path.size() - 2)])


## A winding way over low ground, from the middle of one edge to the far edge.
static func _course(g: GenGrid, rng: RandomNumberGenerator, seed_value: int) -> Array:
	var side: String = ["left", "top", "right", "bottom"][rng.randi_range(0, 3)]
	var edge := GenPath.edge(g, side)
	var lo := int(edge.size() * 0.2)
	var start: int = edge[rng.randi_range(lo, edge.size() - 1 - lo)]
	var jitter := GenNoise.field(g, seed_value + 17, 0.35, 2)
	return GenPath.find(g, start, GenPath.edge(g, GenPath.opposite(side)),
			func(_a: int, b: int) -> int: return 2 + 4 * g.level[b] + int((jitter[b] + 1.0) * 2.0))


## Floods the path, plus a hex to one side of it for wide rivers. Returns
## the river's hexes as a set.
static func _carve(g: GenGrid, t: MapTheme, rng: RandomNumberGenerator, path: Array) -> Dictionary:
	var river := {}
	var wide := t.river_width > 1
	var surface := g.level[path[0]]
	var bank := rng.randi_range(0, 5)
	for i: int in path:
		surface = mini(surface, g.level[i])
		g.make_water(i, surface, 2 if wide and rng.randf() < 0.3 else 1)
		river[i] = true
		if wide:
			var nb := g.neighbors(i)
			var j: int = nb[bank % nb.size()]
			if not g.is_water(j):
				g.make_water(j, surface, 1)
				river[j] = true
		if rng.randf() < 0.15:
			bank = rng.randi_range(0, 5)
	return river


static func _ford(g: GenGrid, river: Dictionary, i: int) -> void:
	var crossing := [i]
	for n in g.neighbors(i):
		if river.has(n):
			crossing.append(n)
	for c: int in crossing:
		g.depth[c] = 1
		for n in g.neighbors(c):
			if not g.is_water(n):
				# A Depth 1 ford needs its dry banks within two levels of the
				# bottom, not simply within two levels of the water surface.
				g.level[n] = clampi(g.level[n], g.level[c] - 3, g.level[c] + 1)
