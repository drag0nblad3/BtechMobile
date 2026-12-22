class_name MapMobility
extends RefCounted
## Conservative ground-route audit: ordinary standing 'Mech, no jumps,
## building entry, deep-water travel, facing costs or combat occupancy.
## Uses the real per-hex MoveCost; results are lower bounds, not turn counts.

const UNREACHABLE := 1 << 28
const STEP_LIMIT := 4
const EDGE_DEPTH := 2  ## Rows or columns in a deployment edge.

## An axis is a side and the one after it: TOP/BOTTOM or LEFT/RIGHT.
enum Edge { TOP, BOTTOM, LEFT, RIGHT }


static func usable(t: MapTile) -> bool:
	return t != null and t.building == null and (t.bridge != null or t.depth < 2)


## Usable hexes in the deployment strip along one side.
static func edge(m: BattleMap, side: Edge) -> Array[Vector2i]:
	var out: Array[Vector2i] = []
	for c: Vector2i in m.coords():
		var o := Hex.to_offset(c)
		var inside := false
		match side:
			Edge.TOP:
				inside = o.y < EDGE_DEPTH
			Edge.BOTTOM:
				inside = o.y >= m.height - EDGE_DEPTH
			Edge.LEFT:
				inside = o.x < EDGE_DEPTH
			Edge.RIGHT:
				inside = o.x >= m.width - EDGE_DEPTH
		if inside and usable(m.get_tile(c)):
			out.append(c)
	return out


## Cheapest walk from any of `starts` to every hex it can reach: hex -> MP.
## Steps dearer than `limit` are closed (slow 'Mechs can't take them).
static func costs(m: BattleMap, starts: Array[Vector2i], limit: int = STEP_LIMIT) -> Dictionary:
	var dist := {}
	var heap := MinHeap.new()
	for c in starts:
		if usable(m.get_tile(c)):
			dist[c] = 0
			heap.push(0, c)
	while not heap.is_empty():
		var entry := heap.pop()
		var d: int = entry[0]
		var c: Vector2i = entry[1]
		if d != dist[c]:
			continue
		for f in 6:
			var n := Hex.neighbor(c, f)
			if not usable(m.get_tile(n)):
				continue
			var step := MoveCost.enter_cost(m, c, n, MoveMode.Kind.WALK)
			if step <= 0 or step > limit:
				continue
			if d + step < int(dist.get(n, UNREACHABLE)):
				dist[n] = d + step
				heap.push(d + step, n)
	return dist


static func nearest(dist: Dictionary, cells: Array[Vector2i]) -> int:
	var best := UNREACHABLE
	for c in cells:
		best = mini(best, int(dist.get(c, UNREACHABLE)))
	return best


## Usable hexes within 2 of the middle of the map.
static func center_cells(m: BattleMap) -> Array[Vector2i]:
	@warning_ignore("integer_division")
	var center := Hex.from_offset(Vector2i(m.width / 2, m.height / 2))
	var out: Array[Vector2i] = []
	for c: Vector2i in m.coords():
		if Hex.distance(center, c) <= 2 and usable(m.get_tile(c)):
			out.append(c)
	return out


## Both ways along one axis: `side` (TOP or LEFT) and the side facing it.
static func axis(m: BattleMap, side: Edge, center: Array[Vector2i], detailed := false) -> Dictionary:
	var a := edge(m, side)
	var far := (side + 1) as Edge
	var b := edge(m, far)
	var da := costs(m, a)
	var db := costs(m, b)
	var common := 0
	var usable_count := 0
	for c: Vector2i in m.coords():
		if usable(m.get_tile(c)):
			usable_count += 1
			if da.has(c) and db.has(c):
				common += 1
	var ca := nearest(da, center)
	var cb := nearest(db, center)
	var ratio := 0.0 if maxi(ca, cb) >= UNREACHABLE else float(mini(ca, cb) + 1) / float(maxi(ca, cb) + 1)
	var shared_center := 0
	for c in center:
		if da.has(c) and db.has(c):
			shared_center += 1
	var out := {"deploy_a": a.size(), "deploy_b": b.size(), "shared": float(common) / maxi(1, usable_count),
		"exits": mini(MapBands.reached(m, side, b, da), MapBands.reached(m, side, a, db)),
		"center_a": ca, "center_b": cb, "center_balance": ratio, "shared_center": shared_center,
		"cross_mp": maxi(nearest(da, b), nearest(db, a)),
		"independent_bands": MapBands.crossable(m, side, a, b)}
	if detailed:
		var slow_a := costs(m, a, 3)
		var slow_b := costs(m, b, 3)
		out["slow_cross_mp"] = maxi(nearest(slow_a, b), nearest(slow_b, a))
		out["slow_center_a"] = nearest(slow_a, center)
		out["slow_center_b"] = nearest(slow_b, center)
	return out
