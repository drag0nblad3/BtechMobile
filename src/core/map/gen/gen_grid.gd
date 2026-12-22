class_name GenGrid
extends RefCounted
## Scratch grid the map generator paints on, indexed by row * w + col
## (mapsheet offset coordinates). `to_dict()` writes the usual map JSON,
## so a generated map loads through MapLoader like a hand-made one.

## Terrain tokens, as in data/terrain.json.
const CLEAR := "c"
const LIGHT_WOODS := "L"
const HEAVY_WOODS := "H"
const ROUGH := "r"
const RUBBLE := "u"
const WATER := "w"
const PAVED := "p"

const ROW_SPACING := sqrt(3.0)  ## Between hex centres, for a hex of size 1.

var w: int
var h: int
var level := PackedInt32Array()
var depth := PackedInt32Array()
var token := PackedStringArray()  ## Terrain token per hex.
var buildings := {}  ## index -> {"type": String, "height": int}
var bridged := {}  ## Water hexes a road crosses: index -> true (GenBridges).
var bridges: Array = []  ## [{"hexes": [index, ...], "type": String, "level": int}]
var _nbrs: Array[PackedInt32Array] = []


func _init(cols: int, rows: int) -> void:
	w = cols
	h = rows
	level.resize(w * h)
	depth.resize(w * h)
	token.resize(w * h)
	token.fill(CLEAR)
	for i in w * h:
		var c := Hex.from_offset(Vector2i(col_of(i), row_of(i)))
		var n := PackedInt32Array()
		for f in 6:
			var o := Hex.to_offset(Hex.neighbor(c, f))
			if o.x >= 0 and o.x < w and o.y >= 0 and o.y < h:
				n.append(o.y * w + o.x)
		_nbrs.append(n)


func size() -> int:
	return w * h


func idx(col: int, row: int) -> int:
	return row * w + col


func col_of(i: int) -> int:
	return i % w


@warning_ignore("integer_division")
func row_of(i: int) -> int:
	return i / w


func neighbors(i: int) -> PackedInt32Array:
	return _nbrs[i]


func is_water(i: int) -> bool:
	return token[i] == WATER and depth[i] > 0


## Dry, unbuilt hex that cover (woods, rough) may grow on.
func is_open_ground(i: int) -> bool:
	return token[i] == CLEAR and not buildings.has(i)


func open_ground() -> Array:
	return range(size()).filter(is_open_ground)


## Splits `cells` into groups of touching hexes.
func patches(cells: Array) -> Array[Array]:
	var left := {}
	for i: int in cells:
		left[i] = true
	var out: Array[Array] = []
	for start: int in cells:
		if not left.erase(start):
			continue
		var patch: Array = [start]
		var k := 0
		while k < patch.size():
			for n in neighbors(patch[k]):
				if left.erase(n):
					patch.append(n)
			k += 1
		out.append(patch)
	return out


## Hex centre in flat space, for sampling noise without stretching.
func world(i: int) -> Vector2:
	var col := col_of(i)
	return Vector2(col * 1.5, (row_of(i) + 0.5 * (col % 2)) * ROW_SPACING)


## Within `n` rows of the top or bottom edge (home edges, deployment).
func near_home_edge(i: int, n: int = 2) -> bool:
	return row_of(i) < n or row_of(i) >= h - n


func make_water(i: int, surface: int, d: int) -> void:
	token[i] = WATER
	level[i] = surface
	depth[i] = d


## Mapsheet label (XXYY) of a hex, as the map JSON names it.
func label(i: int) -> String:
	return Hex.label(Hex.from_offset(Vector2i(col_of(i), row_of(i))))


func to_dict(map_name: String) -> Dictionary:
	var rows: Array = []
	for r in h:
		var toks := PackedStringArray()
		for c in w:
			var i := idx(c, r)
			var t := "%s%d" % [token[i], level[i]]
			if depth[i] > 0:
				t += "d%d" % depth[i]
			toks.append(t)
		rows.append(" ".join(toks))
	var blds: Array = []
	var keys := buildings.keys()
	keys.sort()
	for i: int in keys:
		var b: Dictionary = buildings[i]
		blds.append({"hex": label(i), "type": b["type"], "height": b["height"]})
	var spans: Array = []
	for b: Dictionary in bridges:
		spans.append({"hexes": b["hexes"].map(label), "type": b["type"], "level": b["level"]})
	return {"name": map_name, "rows": rows, "buildings": blds, "bridges": spans}
