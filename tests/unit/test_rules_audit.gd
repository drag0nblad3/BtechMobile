extends TestCase
## Regressions found by checking the rules code against docs/rules-coverage.md.

var events: Array[GameEvent] = []


func _emit(t: StringName, d: Dictionary) -> void:
	events.append(GameEvent.new(t, d))


func _unit(uid: int, side: int, at: Vector2i, facing: int, eq := {}, extra := {}) -> Unit:
	var d := {"id": "t%d" % uid, "name": "T%d" % uid, "tonnage": 50, "walk_mp": 4,
			"armor": {"CT": 20, "LT": 20, "RT": 20, "LA": 16, "RA": 16, "LL": 20, "RL": 20, "HD": 9},
			"equipment": eq}
	d.merge(extra, true)
	return Unit.new(uid, UnitDef.from_dict(d, weapons()), side, at, facing)


func _state(units: Array, map: BattleMap = null) -> GameState:
	events.clear()
	var s := GameState.new(map if map != null else open_map(9, 9))
	for u in units:
		s.add_unit(u)
	return s


## Location that holds heat sink slots, and how many separate sinks are there.
func _sink_loc(u: Unit) -> Array:
	for loc in Location.COUNT:
		var refs := {}
		for s: CritSlot in u.slots[loc]:
			if s.kind == CritSlot.Kind.HEAT_SINK:
				refs[s.ref] = true
		if not refs.is_empty() and loc != Location.CT and loc != Location.HEAD:
			return [loc, refs.size()]
	return [-1, 0]


func test_heat_sinks_go_with_their_location() -> void:
	for design in ["hunchback_hbk4g", "test_griffin_grf1n_sc"]:
		var u := mech(design, 0, hex_at(1, 1), 0, 1)
		var at := _sink_loc(u)
		if int(at[0]) < 0:
			continue
		Damage.destroy_location(u, at[0])
		check(u.heat_sinks_lost >= int(at[1]), "%s: sinks blown off with the location" % design)


func test_double_heat_sink_floods_as_one_sink() -> void:
	var u := _unit(1, 0, hex_at(1, 1), 0)
	for i in 3:  # an Inner Sphere double fills three slots
		u.slots[Location.LT].append(CritSlot.new(CritSlot.Kind.HEAT_SINK, "Double Heat Sink", 90))
	var s := _state([u], make_map(["c0 c0 c0", "c0 w0d2 c0", "c0 c0 c0"]))
	HullBreach.flood(s, _emit, u, Location.LT)
	check_eq(u.heat_sinks_lost, 1, "one sink, not three")
	Damage.destroy_location(u, Location.LT)
	check_eq(u.heat_sinks_lost, 1, "already lost to the flood")


func test_quad_on_two_legs_is_not_immobile() -> void:
	var q := _unit(1, 0, hex_at(1, 1), 0, {}, {"quad": true,
			"armor": {"HD": 9, "CT": 20, "LT": 15, "RT": 15, "FLL": 15, "FRL": 15, "RLL": 15, "RRL": 15}})
	q.structure[Location.LL] = 0
	q.structure[Location.RA] = 0
	check(not ToHitCalc.is_immobile(q), "still walks on two legs")
	q.structure[Location.RL] = 0
	q.structure[Location.LA] = 0
	check(ToHitCalc.is_immobile(q), "no legs left")
	var b := _unit(2, 0, hex_at(2, 1), 0)
	b.structure[Location.LL] = 0
	b.structure[Location.RL] = 0
	check(ToHitCalc.is_immobile(b))


func test_declared_shot_survives_losing_its_ammo() -> void:
	var a := _unit(1, 0, hex_at(3, 2), 3, {"RT": ["ac5"], "LT": ["ammo:ac5"]})
	var t := _unit(2, 1, hex_at(3, 6), 0, {"RT": ["ac5"], "LT": ["ammo:ac5"]})
	var s := _state([a, t])
	for r in [[a, t], [t, a]]:
		s.declared_fire.append({"attacker_id": r[0].id, "target_id": r[1].id, "weapon_index": 0,
				"to_hit": ToHitCalc.weapon(s, r[0], r[0].weapons[0], r[1])})
	var shots: int = t.ammo[0].shots
	var lose_bin := func(type: StringName, d: Dictionary) -> void:
		_emit(type, d)
		if type == GameEvent.WEAPON_FIRED and int(d["attacker_id"]) == a.id:
			t.ammo[0].destroyed = true
	WeaponFire.resolve_declared(s, LoadedDice.new(), lose_bin)
	var fired := events.filter(func(e: GameEvent) -> bool: return e.type == GameEvent.WEAPON_FIRED)
	check_eq(fired.size(), 2)
	check(not fired[1].data.get("no_ammo", false), "both shots leave at the same time")
	check_eq(t.ammo[0].shots, shots - 1)
	check_eq(t.weapons[0].loaded, -1, "nothing carries over")


func test_streak_without_lock_keeps_its_ammo() -> void:
	var a := _unit(1, 0, hex_at(3, 2), 3, {"RT": ["streak_srm2"], "LT": ["ammo:streak_srm2"]})
	var t := _unit(2, 1, hex_at(3, 6), 0)
	var s := _state([a, t])
	s.declared_fire.append({"attacker_id": 1, "target_id": 2, "weapon_index": 0,
			"to_hit": ToHitCalc.weapon(s, a, a.weapons[0], t)})
	var shots: int = a.ammo[0].shots
	var dice := LoadedDice.new()
	dice.queue_2d6(2)
	WeaponFire.resolve_declared(s, dice, _emit)
	check_eq(a.ammo[0].shots, shots, "the shot goes back in its bin")


func test_only_ams_stops_every_missile() -> void:
	var w := _unit(1, 0, hex_at(1, 1), 0, {"RT": ["mrm30", "ammo:mrm30"]}).weapons[0]
	var dice := LoadedDice.new()
	dice.queue_2d6(2)
	check_eq(WeaponModes.cluster(w, 1, dice)["n"], 10, "MRM -1 on a 2 still uses the bottom row")
	dice.queue_2d6(5)
	check_eq(WeaponModes.cluster(w, 1, dice, true)["n"], 0, "AMS takes the roll below 2")


func test_every_squad_volley_has_a_cluster_column() -> void:
	var squads := designs().sorted_battle_armor()
	check(not squads.is_empty())
	for def in squads:
		for w in Unit.new(1, def, 0, Vector2i.ZERO, 0).weapons:
			if w.def.is_cluster():
				check(ClusterTable.TABLE.has(w.def.missiles), "%s %s: %d missiles" % [def.id, w.def.name, w.def.missiles])
	check_eq(ClusterTable.hits(8, 7), 5)


func test_on_a_bridge_over_water_is_dry() -> void:
	var m := MapLoader.from_dict({"rows": ["c1 c1 c1", "w0d1 w0d2 w0d1", "c1 c1 c1"],
			"bridges": [{"hexes": ["0202"], "type": "medium"}]}, terrain())
	var u := _unit(1, 0, hex_at(1, 1), 0)
	var s := _state([u], m)
	check(EndPhase.submerged(s, u), "under the deck: in the water")
	check(HeatPhase.water_cooling(m.get_tile(u.coord), u) > 0)
	u.on_bridge = true
	check(not EndPhase.submerged(s, u), "on the deck: dry")
	check_eq(HeatPhase.water_cooling(m.get_tile(u.coord), u), 0)
	check(not LineOfSight.check_hex(m, u, hex_at(1, 0), 2)["blocked"])
	m.get_tile(u.coord).depth = 1
	check(not ToHitCalc.in_partial_cover(m, u))


func test_flooded_electronics_stop_working() -> void:
	var u := _unit(1, 0, hex_at(1, 1), 0, {"LT": ["guardian_ecm"], "RT": ["beagle_probe"]})
	check(Ecm.working(u) and ActiveProbe.working(u))
	u.flooded[u.def.ecm_loc] = true
	u.flooded[u.def.probe_loc] = true
	check(not Ecm.working(u) and not ActiveProbe.working(u))


func test_going_prone_in_water_floods_bare_locations() -> void:
	var u := _unit(1, 0, hex_at(1, 1), 0)
	for loc in Location.HAS_REAR:
		u.rear_armor[loc] = 5
	u.armor[Location.LA] = 0
	var s := _state([u], make_map(["c0 c0 c0", "c0 w0d1 c0", "c0 c0 c0"]))
	HullBreach.check_exposed(s, _emit, u)
	check(not u.is_location_out(Location.LA), "the arm is above water")
	MoveExecutor.go_prone(s, _emit, u)
	check(u.is_location_out(Location.LA), "lying down puts it under")


func test_building_fire_uses_the_weapons_own_numbers() -> void:
	var m := MapLoader.from_dict({"rows": ["c0 c0 c0", "c0 c0 c0", "c0 c0 c0", "c0 c0 c0"],
			"buildings": [{"hex": "0201", "type": "heavy", "height": 2}]}, terrain())
	var a := _unit(1, 0, hex_at(1, 3), 0, {"RT": ["vsp_medium_laser", "er_flamer"], "LT": ["c_arrow_iv"], "RA": ["ammo:c_arrow_iv"]})
	var s := _state([a], m)
	var c := hex_at(1, 0)
	var laser := gun(a, "vsp_medium_laser")
	var th := BuildingFire.to_hit(s, a, laser, c)
	check(th.mods.any(func(x: Dictionary) -> bool: return x["label"] == laser.def.name), "pulse bonus counts")
	BuildingFire.resolve(s, LoadedDice.new(), _emit, a, laser, c, th)
	var hit := events.filter(func(e: GameEvent) -> bool: return e.type == GameEvent.BUILDING)
	check(hit.size() == 1 and int(hit[0].data["damage"]) == laser.def.damage_at(3), "damage at that range")
	check(not BuildingFire.to_hit(s, a, gun(a, "c_arrow_iv"), c).possible(), "artillery has its own rules")
	BuildingFire.resolve(s, LoadedDice.new(), _emit, a, gun(a, "er_flamer"), c, th)
	check_eq(int(s.fire_heat.get(c, 0)), 1, "an ER flamer adds 1 heat")
	a.flat_out = true
	check(not BuildingFire.to_hit(s, a, laser, c).possible(), "no attacks after a flat-out run")


func test_restart_uses_weather_and_rolls_once() -> void:
	var u := _unit(1, 0, hex_at(1, 1), 0)
	var s := _state([u])
	u.shutdown = true
	u.voluntary_shutdown = true
	u.heat = 26  # 16 after sinking: avoid on 4+
	u.power_request = VoluntaryShutdown.ON
	var dice := LoadedDice.new()
	dice.queue_2d6(12)
	dice.queue_2d6(2)
	HeatPhase.run(s, dice, _emit)
	check(not u.shutdown, "no second roll to stay on")
	check_eq(events.filter(func(e: GameEvent) -> bool: return e.type == GameEvent.HEAT_ROLL).size(), 1)
	var cold := Conditions.new()
	cold.cold = 3
	u.shutdown = true
	u.voluntary_shutdown = true
	u.heat = 14
	u.power_request = VoluntaryShutdown.ON
	check(VoluntaryShutdown.apply(LoadedDice.new(), _emit, u, cold), "extreme cold makes it automatic")


func test_snow_cools_every_leg_of_a_quad() -> void:
	var q := _unit(1, 0, hex_at(1, 1), 0, {}, {"quad": true})
	var s := _state([q])
	s.map.get_tile(q.coord).surface = Surfaces.SNOW
	check_eq(Surfaces.snow_cooling(s, q), 4)
