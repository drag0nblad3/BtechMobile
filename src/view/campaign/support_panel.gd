class_name SupportPanel
extends RefCounted
## Support Points controls on the campaign screen: converting WP, waiting
## a month, hiring, and the repair, heal, train and seat buttons on each
## 'Mech and MechWarrior. `act` runs a SupportShop call (a Callable that
## returns "" or why not) and redraws the screen.

const TIP := "Between contracts, turn up to 100 WP a month into Support Points (SP) and spend them on repairs, ammo, healing, training and new MechWarriors. Training costs three times as much for a MechWarrior who sat out the last contract. Waiting a month lets you convert more WP and heal another wound, and brings new contracts and 'Mechs for sale."


static func header(list: VBoxContainer, c: Campaign, db: UnitDb, rules: ChaosRules, act: Callable) -> void:
	UiKit.label(list, "Support", 26).modulate = Color(0.75, 0.85, 1.0)
	if GameSettings.explain_level != ExplainLevel.OFF:
		UiSkin.label(UiKit.label(list, TIP, UiKit.SMALL), "muted")
	UiKit.label(list, "Support Points: %d SP  ·  month %d" % [c.sp, c.month], UiKit.FONT).name = "SupportLabel"
	var row := flow(list)
	var wp := SupportShop.convertible(c, rules)
	var conv := small_button(row, "Convert %d WP → %d SP" % [wp, roundi(wp * SupportShop.rate(c, rules))],
			act.bind(SupportShop.convert.bind(c, rules, wp)), "primary")
	conv.name = "ConvertWp"
	conv.disabled = wp <= 0 or SupportShop.closed(c) != ""
	small_button(row, "Wait a month", act.bind(_wait.bind(c))).name = "WaitMonth"
	var worn := SupportShop.worn(c, db, rules)
	if not worn.is_empty():
		var total := 0
		for m in worn:
			total += SupportShop.service_cost(m, db.get_def(m.design), rules)
		small_button(row, "Repair and rearm every crewed 'Mech (%d) · %d SP" % [worn.size(), total],
				act.bind(SupportShop.service.bind(c, worn, db, rules)), "primary").name = "ServiceAll"
	row = flow(list)
	for level in ["green", "regular", "veteran"]:
		small_button(row, "Hire %s MechWarrior · %d SP" % [level, SupportShop.hire_cost(level, rules)],
				act.bind(SupportShop.hire.bind(c, level, rules)))
	var free := c.free_pilots()
	if not free.is_empty():
		var names: Array[String] = []
		for p in free:
			names.append("%s (Gunnery %d, Piloting %d)" % [p.name, p.gunnery, p.piloting])
		UiKit.label(list, "Without a 'Mech: " + ", ".join(names), UiKit.SMALL)


static func mech_actions(list: VBoxContainer, c: Campaign, m: CampaignMech, def: UnitDef,
		rules: ChaosRules, act: Callable) -> HFlowContainer:
	var row := flow(list)
	var labels := {MechRepair.ARMOR: "Repair armor", MechRepair.STRUCTURE: "Repair structure", MechRepair.AMMO: "Rearm"}
	for job: String in MechRepair.JOBS:
		if MechRepair.needs(m, def, job):
			small_button(row, "%s · %d SP" % [labels[job], MechRepair.cost(def, job, rules)],
					act.bind(SupportShop.repair.bind(c, m, def, job, rules))).name = "Repair_%s_%s" % [m.id, job]
	var p := c.pilot(m.pilot_id)
	if not m.written_off and (p == null or p.dead):
		for f in c.free_pilots():
			small_button(row, "Seat " + f.name, act.bind(SupportShop.assign.bind(c, m, f, def)))
	if p != null and not p.dead:
		if not m.written_off:
			small_button(row, "Free up " + p.name, act.bind(SupportShop.unseat.bind(c, m))).name = "Unseat_" + m.id
		if p.wounds > 0:
			small_button(row, "Heal a wound · %d SP" % rules.sp("heal_wound"), act.bind(SupportShop.heal.bind(c, p, rules)))
		for skill in ["gunnery", "piloting"]:
			small_button(row, "Train %s · %d SP" % [skill, SupportShop.train_cost(p, skill, rules)],
					act.bind(SupportShop.train.bind(c, p, skill, rules)))
	return row


static func _wait(c: Campaign) -> String:
	if c.contract != null:
		return "Finish the current contract first."
	SupportShop.new_month(c)
	c.offers.clear()  # new month, new contract board
	return ""


static func flow(list: VBoxContainer) -> HFlowContainer:
	var row := HFlowContainer.new()
	row.add_theme_constant_override("h_separation", 8)
	row.add_theme_constant_override("v_separation", 8)
	list.add_child(row)
	return row


static func small_button(row: Control, text: String, on_press: Callable, tone := "subtle") -> Button:
	var b := UiKit.button(row, text, on_press, Vector2(0, 52), tone)
	b.add_theme_font_size_override("font_size", UiKit.SMALL)
	return b
