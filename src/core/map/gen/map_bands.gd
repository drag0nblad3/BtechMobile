class_name MapBands
extends RefCounted
## Splits a battlefield into three bands running along the advance, to
## tell one choke point from several approaches. A route that stays inside
## one band can't share a hex with a route in another.

const COUNT := 3


## Band 0..2 of a hex, for an advance from `side` to the side facing it.
static func band_of(m: BattleMap, c: Vector2i, side: MapMobility.Edge) -> int:
	var o := Hex.to_offset(c)
	var down := side == MapMobility.Edge.TOP or side == MapMobility.Edge.BOTTOM
	var along := o.x if down else o.y
	var size := m.width if down else m.height
	return mini(COUNT - 1, floori(float(COUNT) * along / maxi(1, size)))


## Bands in which some of `cells` can be reached (`dist` from
## MapMobility.costs). Counts exits, not separate routes.
static func reached(m: BattleMap, side: MapMobility.Edge, cells: Array[Vector2i], dist: Dictionary) -> int:
	var bands := {}
	for c in cells:
		if dist.has(c):
			bands[band_of(m, c, side)] = true
	return bands.size()


## Bands that can be walked from `starts` to `ends`, and back, without
## leaving the band.
static func crossable(m: BattleMap, side: MapMobility.Edge, starts: Array[Vector2i], ends: Array[Vector2i]) -> int:
	var goals := {}
	for c in ends:
		goals[c] = true
	var count := 0
	for band in COUNT:
		if _crosses(m, side, band, starts, goals):
			count += 1
	return count


static func _crosses(m: BattleMap, side: MapMobility.Edge, band: int, starts: Array[Vector2i], goals: Dictionary) -> bool:
	var queue := starts.filter(func(c: Vector2i) -> bool: return band_of(m, c, side) == band)
	var seen := {}
	for c: Vector2i in queue:
		seen[c] = true
	var i := 0
	while i < queue.size():
		var c: Vector2i = queue[i]
		i += 1
		if goals.has(c):
			return true
		for f in 6:
			var n := Hex.neighbor(c, f)
			if not seen.has(n) and MapMobility.usable(m.get_tile(n)) \
					and band_of(m, n, side) == band and _two_way(m, c, n):
				seen[n] = true
				queue.append(n)
	return false


static func _two_way(m: BattleMap, a: Vector2i, b: Vector2i) -> bool:
	for step: int in [MoveCost.enter_cost(m, a, b, MoveMode.Kind.WALK),
			MoveCost.enter_cost(m, b, a, MoveMode.Kind.WALK)]:
		if step <= 0 or step > MapMobility.STEP_LIMIT:
			return false
	return true
