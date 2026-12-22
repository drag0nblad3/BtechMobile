class_name MapBattlePanel
extends RefCounted
## This turn's battles on the map campaign screen: who meets where, how the
## two lances compare, and the buttons to fight it or leave it to the lance.

const DELEGATE_TIP := "The computer plays both sides under the full rules. It can take a minute."


static func add(list: Control, mc: MapCampaign, db: UnitDb, on_fight: Callable, on_delegate: Callable) -> void:
	UiKit.label(list, "Battles today", 26).modulate = Color(1.0, 0.8, 0.55)
	for i in mc.battles.size():
		var b := mc.battles[i]
		var attacking := String(b["attacker"]).begins_with("p")
		var mine := mc.lance(String(b["attacker" if attacking else "defender"]))
		var foe := mc.lance(String(b["defender" if attacking else "attacker"]))
		UiKit.label(list, "%s at %s: %s, you %s  (roll %d%+d, %s column)" % [
				ScenarioTable.name_of(b["scenario"]), MapLancePanel.where(mc, b["zone"]),
				mine.name if mine != null else "your lance", "attack" if attacking else "defend",
				int(b["roll"]), int(b["mod"]), String(b["column"])], UiKit.SMALL)
		if mine != null and foe != null:
			UiKit.label(list, "Yours: %s\nTheirs: %s" % [_strength(mc, mine, db), _strength(mc, foe, db)], UiKit.SMALL)
		var row := HBoxContainer.new()
		list.add_child(row)
		var fight := UiKit.button(row, "FIGHT", on_fight.bind(i), Vector2(0, 60), "primary")
		fight.name = "Fight_%d" % i
		var delegate := UiKit.button(row, "DELEGATE", on_delegate.bind(i), Vector2(0, 60), "secondary")
		delegate.name = "Delegate_%d" % i
		delegate.tooltip_text = DELEGATE_TIP
		for button: Button in [fight, delegate]:
			button.size_flags_horizontal = Control.SIZE_EXPAND_FILL


## "3 'Mechs, 3900 BV, 2 damaged".
static func _strength(mc: MapCampaign, l: MapLance, db: UnitDb) -> String:
	var c := mc.roster(l.side)
	var fit := mc.fit_mechs(l)
	var bv := 0
	var hurt := 0
	for id in fit:
		var m := c.mech(id)
		var p := c.pilot(m.pilot_id)
		bv += BvSkill.adjusted(BattleValue.of(db.get_def(m.design)), p.gunnery, p.piloting)
		hurt += 1 if m.damaged() else 0
	return "%d 'Mech%s, %d BV%s" % [fit.size(), "" if fit.size() == 1 else "s", bv,
			", %d damaged" % hurt if hurt > 0 else ""]
