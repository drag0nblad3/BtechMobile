extends TestCase
## Map campaign battles: building a meeting's battle and writing it back.


func _meeting() -> Array:
	var rng := RandomNumberGenerator.new()
	rng.seed = 11
	var mc := MapCampaign.create(designs(), rng)
	var mine := mc.lances_of(0)[0]
	var foe := mc.lances_of(1)[1]
	mine.zone = foe.zone
	MapOrders.give(mc, mine, MapLance.ATTACK)
	var battles := MapTurn.start(mc, LoadedDice.new())
	return [mc, battles[0], mine, foe]


func test_build_and_write_back() -> void:
	var m := _meeting()
	var mc: MapCampaign = m[0]
	var b: Dictionary = m[1]
	var built := MapBattle.build(mc, b, designs(), 5)
	check(not built.is_empty(), "a battle")
	var state: GameState = built["state"]
	check_eq(state.units_of_side(0).size() + state.units_of_side(1).size() + state.hidden.size(), 8, "two lances")
	check_eq(int(state.initiative_bonus[1]) >= 1, true, "the garrison defends: +1 Initiative")
	check_eq(int(state.initiative_bonus[0]), 0)
	for u in state.all_units():
		if u.side == 1:
			Damage.destroy_unit(u, "engine destroyed")
	var report := MapBattle.finish(mc, b, state, built["rosters"], 0)
	check(report[0].contains("won"), report[0])
	check(mc.battles.is_empty(), "fought")
	var foe: MapLance = m[3]
	check(mc.fit_mechs(foe).is_empty(), "the defenders are down")
	MapTurn.finish(mc, designs())
	var loc := mc.region.location_at(foe.zone)
	check_eq(int(loc["owner"]), 0, "the location falls")


func test_battlefield_follows_terrain() -> void:
	var m := _meeting()
	var mc: MapCampaign = m[0]
	var z := Vector2i(0, 5)
	mc.region.terrain[z.y * mc.region.width + z.x] = "woods"
	var map := MapBattle.battlefield(mc, z, 3)
	var woods := 0
	for c in map.tiles:
		if map.tiles[c].terrain.id.ends_with("woods"):
			woods += 1
	check(woods > 10, "a woodland battlefield: %d woods hexes" % woods)


## A day's two distinct meetings must settle individually and advance once.
func test_store_waits_for_final_meeting() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 11
	var mc := MapCampaign.create(designs(), rng)
	var players := mc.lances_of(0)
	var foes := mc.lances_of(1)
	for i in 2:
		players[i].zone = foes[i].zone
		MapOrders.give(mc, players[i], MapLance.ATTACK)
	MapTurn.start(mc, LoadedDice.new())
	check_eq(mc.battles.size(), 2, "two controlled meetings")
	if mc.battles.size() != 2:
		return
	var path := "user://test_map_campaign_two_meetings.json"
	MapCampaignStore.delete(path)
	for i in 2:
		var meeting := mc.battles[0]
		var built := MapBattle.build(mc, meeting, designs(), 20 + i)
		check(not built.is_empty(), "meeting %d builds" % i)
		if built.is_empty():
			MapCampaignStore.delete(path)
			return
		var state: GameState = built["state"]
		for u in state.all_units():
			if u.side == 1:
				Damage.destroy_unit(u, "engine destroyed")
		check(MapCampaignStore.save(mc, {"index": 0, "rosters": built["rosters"]}, path))
		check(not MapCampaignStore.finish(state, 0, [], path).is_empty(), "meeting writes back")
		check(MapCampaignStore.pending(path).is_empty(), "pending battle cleared")
		mc = MapCampaignStore.load_campaign(path)
		check(mc != null, "campaign reloads")
		if mc == null:
			MapCampaignStore.delete(path)
			return
		check_eq(mc.battles.size(), 1 - i, "only the completed meeting is removed")
		check_eq(mc.turn, 1 if i == 0 else 2, "advance only after final meeting")
		check_eq(MapCampaignStore.finish(state, 0, [], path), "", "duplicate finish is harmless")
		if mc.battles.size() != 1 - i:
			break
	MapCampaignStore.delete(path)


func test_beaten_garrison_leaves_its_location() -> void:
	var m := _meeting()
	var mc: MapCampaign = m[0]
	var foe: MapLance = m[3]
	var mine: MapLance = m[2]
	foe.zone = mc.region.locations[0]["zone"]  # the capital, its own home
	mine.zone = foe.zone
	mc.battles[0]["zone"] = foe.zone
	mc.lances = [mine, foe] as Array[MapLance]
	var built := MapBattle.build(mc, m[1], designs(), 5)
	var report := MapBattle.finish(mc, m[1], built["state"], built["rosters"], 0)
	check(foe.zone != mine.zone, "gives up the capital: " + report[-1])
	MapTurn.finish(mc, designs())
	check_eq(int(mc.region.locations[0]["owner"]), 0, "the capital falls")


func test_no_repairs_while_the_enemy_is_there() -> void:
	var m := _meeting()
	var mc: MapCampaign = m[0]
	var foe: MapLance = m[3]
	var city: Dictionary = mc.region.locations[0]
	foe.zone = city["zone"]
	m[2].zone = city["zone"]
	mc.battles.clear()
	var hurt := mc.enemy.mech(foe.mech_ids[0])
	hurt.condition = {"engine_hits": 1}
	MapTurn.finish(mc, designs())
	check(not hurt.condition.is_empty(), "contested: no free repair")
	mc.lances = [foe] as Array[MapLance]
	MapTurn.finish(mc, designs())
	check(hurt.condition.is_empty(), "alone again: repaired")


func test_computer_fights_a_meeting() -> void:
	var m := _meeting()
	var mc: MapCampaign = m[0]
	m[1]["mission"] = "annihilation"
	var a := MapAutoplay.begin(mc, m[1], designs(), 5, BotSkill.Level.REGULAR)
	var kept := {}
	for u in a.controller.state.all_units():  # one against one, nearly beaten, to keep the test short
		if kept.has(u.side):
			Damage.destroy_unit(u, "engine destroyed")
			continue
		kept[u.side] = true
		u.armor.fill(0)
		u.structure.fill(1)
	var guard := 0
	while a.step() and guard < 3000:
		guard += 1
	check(a.done, "the battle ends")
	check(a.controller.state.turn <= MapAutoplay.MAX_TURNS + 1)
	var report := MapBattle.finish(mc, m[1], a.controller.state, a.rosters, a.winner(), a.kills())
	check(mc.battles.is_empty() and mc.reports.size() == 1, report[0])
	check(MapCampaignSummary.text(mc).begins_with("Battles: "))
