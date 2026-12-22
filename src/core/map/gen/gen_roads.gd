class_name GenRoads
extends RefCounted
## Paved roads from edge to edge. A road avoids climbing and water; where
## it must cross water it marks the hexes for a bridge (GenBridges). Roads
## join where they meet.

const CLIMB := 5     ## Cost per level of climb or descent.
const WET := 14      ## Extra cost to bridge a water hex,
const DEEP := 6      ## plus this per depth.
const CLIFF := 200   ## A step too steep to walk: only if there is no other way.


static func apply(g: GenGrid, t: MapTheme, rng: RandomNumberGenerator) -> void:
	for k in t.roads:
		var side: String = ["left", "top"][k % 2] if rng.randf() < 0.7 else ["right", "bottom"][k % 2]
		var edge := GenPath.edge(g, side).filter(func(i: int) -> bool: return not g.is_water(i))
		if edge.is_empty():
			continue
		var lo := int(edge.size() * 0.15)
		var start: int = edge[rng.randi_range(lo, edge.size() - 1 - lo)]
		pave(g, GenPath.find(g, start, GenPath.edge(g, GenPath.opposite(side)),
				func(a: int, b: int) -> int: return step_cost(g, a, b)))


static func step_cost(g: GenGrid, a: int, b: int) -> int:
	if g.token[b] == GenGrid.PAVED or g.bridged.has(b):
		return 1
	var climb := absi(g.level[b] - g.level[a])
	if climb > GenElevation.MAX_STEP:
		return CLIFF
	var c := 3 + CLIMB * climb
	if g.is_water(b):
		c += WET + DEEP * g.depth[b]
	return c


static func pave(g: GenGrid, path: Array) -> void:
	for i: int in path:
		if g.is_water(i):
			g.bridged[i] = true
		else:
			g.token[i] = GenGrid.PAVED
