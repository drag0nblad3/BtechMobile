extends TestCase
## Choosing the lance, servicing it, getting out of debt and recovering a
## contract whose battle was lost.

const PATH := "user://test_campaign_lance.json"


func _company() -> Campaign:
	return Campaign.create(CampaignRules.load_file(), ChaosRules.load_file())


func _spare(c: Campaign) -> CampaignMech:
	var m := c.add_mech("commando_com2d")
	m.pilot_id = c.add_pilot("Spare", 2, 3).id
	return m


func test_pick_the_lance() -> void:
	var c := _company()
	var spare := _spare(c)
	var first := c.mechs[0]
	check(not LancePick.chosen(c).has(spare), "roster order fills the lance")
	check(LancePick.deploy(c, spare) != "", "a full lance takes no more")
	var other := _spare(c)
	check_eq(LancePick.hold_back(c, first), "")
	check_eq(LancePick.chosen(c).size(), 3, "nobody jumps into the free place")
	check_eq(LancePick.deploy(c, other), "")
	check(LancePick.chosen(c).has(other) and not LancePick.chosen(c).has(spare), "the one picked goes")
	var again := Campaign.from_dict(JSON.parse_string(JSON.stringify(c.to_dict())))
	check(again.mech(first.id).benched and not again.mech(other.id).benched, "saved")
	for m in LancePick.chosen(c):
		LancePick.hold_back(c, m)
	c.offers = ContractBoard.offer(ChaosRules.load_file(), RandomNumberGenerator.new())
	check(Warchest.cant_take(c, c.offers[0], ChaosRules.load_file()).contains("held back"), "someone has to go")


func test_enemy_is_sized_to_the_lance_and_its_skill() -> void:
	var c := _company()
	var fb := ForceBuilder.new(designs(), ForceBuilder.BUDGETS.back())
	for m in c.mechs:
		fb.add(0, m.design)
	check_eq(LancePick.bv(c, designs()), fb.bv(0), "4/5 pilots change nothing")
	c.pilots[0].gunnery = 2
	check(LancePick.bv(c, designs()) > fb.bv(0), "a better MechWarrior is worth more")
	LancePick.hold_back(c, c.mechs[0])
	LancePick.hold_back(c, c.mechs[1])
	var rng := RandomNumberGenerator.new()
	rng.seed = 3
	var s := CampaignLaunch.build(c, designs(), rng)
	check_eq(s.units_of_side(0).size(), 2)
	check_eq(s.units_of_side(1).size(), 2, "two against two")
	CampaignStore.delete()


func test_service_all_and_unseat() -> void:
	var c := _company()
	var rules := ChaosRules.load_file()
	var db := designs()
	for i in 2:
		var u := c.mechs[i].to_unit(db, 1, 0, Pilot.new(4, 5))
		u.armor[Location.LA] = 0
		u.structure[Location.LA] = 1
		c.mechs[i].condition = MechCondition.lasting(u)
	var worn := SupportShop.worn(c, db, rules)
	check_eq(worn.size(), 2)
	var total := 0
	for m in worn:
		total += db.get_def(m.design).tonnage * 3  # armor 1 + structure 2 per ton
	c.sp = total - 1
	check(SupportShop.service(c, worn, db, rules) != "", "all or nothing")
	check(c.mechs[0].damaged() and c.sp == total - 1)
	c.sp = total
	check_eq(SupportShop.service(c, worn, db, rules), "")
	check(c.sp == 0 and not c.mechs[0].damaged() and not c.mechs[1].damaged())
	var p := c.pilot(c.mechs[0].pilot_id)
	check_eq(SupportShop.unseat(c, c.mechs[0]), "")
	check(c.free_pilots().has(p) and not c.ready_mechs().has(c.mechs[0]))


func test_debt_is_not_a_dead_end() -> void:
	var c := _company()
	var rules := ChaosRules.load_file()
	var big := Contract.new()
	big.mission_id = "focal_point"
	big.objectives.assign(["bring_the_pain", "annihilate", "being_difficult"])
	c.battles = 3
	c.on_debt = true
	for wp: int in [400, 100]:
		c.wp = wp
		c.offers.assign([big])
		check(Warchest.cant_take(c, big, rules) != "")
		check_eq(ContractBoard.ensure_recovery_choice(c, rules), 0, "a small job at %d WP" % wp)
		check(c.offers[0].cost(rules) <= wp and Warchest.cant_take(c, c.offers[0], rules) == "")
		check(not Warchest.broke(c, rules))
	c.wp = 10
	c.offers.assign([big])
	check_eq(ContractBoard.ensure_recovery_choice(c, rules), -1)
	check(Warchest.broke(c, rules), "nothing costs that little")
	c.on_debt = false
	check(not Warchest.broke(c, rules), "it can still borrow")


func test_updates_keep_the_battle_and_lost_battles_refund() -> void:
	var rules := ChaosRules.load_file()
	var c := _company()
	var k := Contract.new()
	k.objectives.assign(["advance_attack"])
	Warchest.take(c, k, rules)
	CampaignStore.save(c, {4: c.mechs[0].id}, PATH)
	CampaignStore.update(c, PATH)
	check_eq(CampaignStore.pending_roster(PATH).size(), 1, "a screen save doesn't forget the battle")
	CampaignStore.save(c, {}, PATH)
	check(CampaignStore.recover(c, rules, PATH), "no battle to go back to")
	check(c.contract == null and c.wp == rules.starting_wp(), "cost refunded")
	check(not CampaignStore.recover(c, rules, PATH))
	CampaignStore.delete(PATH)


func test_draw_is_reported() -> void:
	var c := _company()
	var s := GameState.new(open_map(4, 4))
	var report := CampaignBattle.finish(c, s, {}, false, {}, null, 0, true)
	check(report[0].contains("draw"), report[0])
