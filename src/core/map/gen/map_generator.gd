class_name MapGenerator
extends RefCounted
## Builds an original battlefield from a MapTheme and a seed. A mapsheet
## is 15 hexes wide and 17 high (book p. 223); battlefields are made of
## whole sheets, two side by side being the standard size. The same theme,
## size and seed always give the same map.

const SHEET_COLS := 15
const SHEET_ROWS := 17
## Mapsheets across x down. Two side by side is the standard battlefield.
const SIZES: Array[Vector2i] = [Vector2i(1, 1), Vector2i(2, 1), Vector2i(2, 2)]

const RESEED_STEP := 104729  ## Added to the seed for the last-resort layout.


## Keeps good seeds untouched. A layout with gross mobility problems is
## tried again with river fords, then with another layout seed, and the best
## of the three wins. The requested seed stays the battlefield's identity.
static func generate(t: MapTheme, sheets: Vector2i, seed_value: int, terrain: TerrainDb = null) -> Dictionary:
	if terrain == null:
		terrain = TerrainDb.load_file()
	var best := generate_raw(t, sheets, seed_value)
	var best_penalty := _penalty(best, terrain)
	var layout_seed := seed_value
	var repaired := false
	for retry_seed: int in [seed_value, seed_value + RESEED_STEP]:
		if best_penalty <= 0.0:
			break
		var candidate := generate_raw(t, sheets, retry_seed, true)
		if candidate == best:
			continue  # No river to ford: the same terrain again.
		var p := _penalty(candidate, terrain)
		if p < best_penalty:
			best = candidate
			best_penalty = p
			layout_seed = retry_seed
			repaired = true
	best["name"] = "%s #%d" % [t.name, seed_value]
	best["seed"] = seed_value
	best["layout_seed"] = layout_seed
	best["layout_repaired"] = repaired
	return best


static func _penalty(d: Dictionary, terrain: TerrainDb) -> float:
	return MapTactics.penalty(MapTactics.assess(MapLoader.from_dict(d, terrain), false))


## Unfiltered baseline for regression comparisons and generator tuning.
static func generate_raw(t: MapTheme, sheets: Vector2i, seed_value: int, repair := false) -> Dictionary:
	var g := GenGrid.new(SHEET_COLS * sheets.x, SHEET_ROWS * sheets.y)
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_value
	GenElevation.apply(g, t, seed_value)
	GenRiver.apply(g, t, rng, seed_value, repair)
	GenElevation.relax(g)
	GenElevation.raise_banks(g)
	GenTown.streets(g, t, rng)
	GenRoads.apply(g, t, rng)
	GenBridges.apply(g, t)
	GenTown.buildings(g, t, rng)
	GenTown.rubble(g, t, rng)
	GenCover.apply(g, t, seed_value)
	var d := g.to_dict("%s #%d" % [t.name, seed_value])
	d["theme"] = t.id
	d["seed"] = seed_value
	d["sheets"] = [sheets.x, sheets.y]
	if not t.colors.is_empty():
		d["colors"] = t.colors
	return d


static func build(t: MapTheme, sheets: Vector2i, seed_value: int, terrain: TerrainDb) -> BattleMap:
	return MapLoader.from_dict(generate(t, sheets, seed_value, terrain), terrain)


static func size_name(sheets: Vector2i) -> String:
	var n := sheets.x * sheets.y
	return "%d mapsheet%s (%d×%d hexes)" % [n, "" if n == 1 else "s",
			SHEET_COLS * sheets.x, SHEET_ROWS * sheets.y]
