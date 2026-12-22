class_name LancePanel
extends RefCounted
## Under each company 'Mech that's ready to fight: whether it goes on the
## next contract, and the button that changes it (LancePick).


static func add(list: Control, c: Campaign, m: CampaignMech, act: Callable) -> void:
	if not c.ready_mechs().has(m):
		return
	var going := LancePick.chosen(c).has(m)
	var b := UiKit.button(list, "☑ In the lance  ·  tap to hold back" if going else "☐ Held back  ·  tap to add to the lance",
			act.bind((LancePick.hold_back if going else LancePick.deploy).bind(c, m)),
			Vector2(0, 52), "selected" if going else "subtle")
	b.name = "Deploy_" + m.id
	b.alignment = HORIZONTAL_ALIGNMENT_LEFT
	b.add_theme_font_size_override("font_size", UiKit.SMALL)
