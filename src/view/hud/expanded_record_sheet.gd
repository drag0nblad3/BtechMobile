class_name ExpandedRecordSheet
extends Control
## Index: overlay layout; pilot/design; weapons/ammo; heat; critical slots;
## pip diagram drawing. Reads the live Unit without writing any game state.
signal closed
var unit: Unit
var _overview: GridContainer
var _critical_grid: GridContainer


func _ready() -> void:
	name = "ExpandedRecordSheet"
	process_mode = Node.PROCESS_MODE_ALWAYS
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_STOP
	UiSkin.backdrop(self)
	var body := UiKit.screen_body(self, "%s • %s | RECORD SHEET" % [Names.unit(unit), unit.def.model],
		func(): closed.emit(), 18)
	body.add_theme_constant_override("separation", 12)
	UiKit.label(body, "Battle paused • read-only live condition • Back returns to quick sheet", 20)
	_overview = GridContainer.new()
	_overview.columns = 2
	_overview.add_theme_constant_override("h_separation", 12)
	_overview.add_theme_constant_override("v_separation", 12)
	body.add_child(_overview)
	var armor := _card(_overview, "ARMOR & INTERNAL STRUCTURE")
	UiKit.label(armor, "Filled = remaining • hollow = lost • amber = partial point", 19)
	for internal in [false, true]:
		var diagram := PipDiagram.new()
		diagram.unit = unit
		diagram.internal = internal
		armor.add_child(diagram)
	var status := _card(_overview, "MECH & WARRIOR DATA")
	_design(status)
	_heat(status)
	var load_model := UiKit.button(status, "Open 3D model preview", func(): _preview(status),
		Vector2(0, 54), "subtle")
	load_model.name = "LoadSheetModel"
	UiKit.label(body, "WEAPONS & AMMUNITION", 28)
	_weapons(body)
	UiKit.label(body, "CRITICAL SLOT TABLE", 28)
	UiKit.label(body, "Numbering follows the game's critical layout; crossed out = damaged or destroyed location. Empty slots are shown.", 19)
	_critical_grid = GridContainer.new()
	_critical_grid.add_theme_constant_override("h_separation", 10)
	_critical_grid.add_theme_constant_override("v_separation", 10)
	body.add_child(_critical_grid)
	for loc in [Location.LA, Location.HEAD, Location.RA, Location.LT, Location.CT,
			Location.RT, Location.LL, Location.RL]:
		_critical_location(loc)
	resized.connect(_reflow)
	_reflow()


func _reflow() -> void:
	# Godot's expanded landscape canvas is normally at least 1280 px wide.
	# Narrow windows stack the cards rather than shrink text to illegibility.
	_overview.columns = 2 if size.x >= 1050 else 1
	_critical_grid.columns = 3 if size.x >= 1050 else (2 if size.x >= 700 else 1)


func _unhandled_key_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		get_viewport().set_input_as_handled()
		closed.emit()


static func _card(parent: Control, heading: String) -> VBoxContainer:
	var card := UiKit.panel(parent)
	card.get_parent().set("size_flags_horizontal", Control.SIZE_EXPAND_FILL)
	UiKit.label(card, heading, 25)
	return card


func _design(parent: Control) -> void:
	var d := unit.def
	UiKit.label(parent, "%d tons • %s • BV %s" % [d.tonnage, d.weight_class(),
		str(d.bv) if d.bv > 0 else "not catalogued"], 23)
	UiKit.label(parent, "Tech: %s • Engine: %s • Gyro: %s" % [d.tech_base.replace("_", " "),
		d.engine_type, d.gyro_type], 20)
	UiKit.label(parent, "Armor: %s • Structure: %s" % [d.armor_type.replace("_", " "),
		d.structure_type.replace("_", " ")], 20)
	UiKit.label(parent, "Movement W/R/J: %d / %d / %d (base %d / %d / %d)" % [
		unit.walk_mp(), unit.run_mp(), unit.jump_mp(), d.walk_mp, d.run_mp(), d.jump_mp], 22)
	if not d.role.is_empty():
		UiKit.label(parent, d.role, 20)
	UiSkin.rule(parent)
	UiKit.label(parent, "%s • Gunnery %d • Piloting %d" % [unit.pilot.name,
		unit.pilot.gunnery, unit.pilot.piloting], 23)
	UiKit.label(parent, "Pilot wounds %d / %d • %s" % [unit.pilot.hits, Pilot.MAX_HITS,
		"Dead" if unit.pilot.is_dead() else ("Conscious" if unit.pilot.conscious else "Unconscious")], 20)
	UiKit.label(parent, "Engine hits %d • Gyro hits %d • Sensor hits %d" % [
		unit.engine_hits, unit.gyro_hits, unit.sensor_hits], 20)
	if unit.destroyed:
		UiKit.label(parent, "DESTROYED: " + unit.destroyed_reason, 23).add_theme_color_override("font_color", UiSkin.RED)
	# Retain the existing technology and special-equipment descriptions (not new rules).
	var summary := RecordSheetView.text(unit)
	var lines := summary.split("\n")
	for i in range(4, lines.size()):
		if lines[i].begins_with("MechWarrior:"):
			break
		if not lines[i].is_empty():
			UiKit.label(parent, lines[i], 19)


func _preview(parent: Control) -> void:
	var trigger := parent.get_node_or_null("LoadSheetModel") as Button
	if trigger == null or trigger.disabled:
		return
	trigger.disabled = true
	trigger.hide()
	var preview := ReadoutModel.new()
	preview.custom_minimum_size.y = 320
	parent.add_child(preview)
	preview.select_design(unit.def)
	# ReadoutModel has its own explicit Load 3D Model button; no meshes loaded here.


func _weapons(parent: Control) -> void:
	var panel := _card(parent, "Mounted weapons • heat / damage / range")
	for w: MountedWeapon in unit.weapons:
		var line := "%s%s • %s • %d heat • %s damage • %s" % [
			Location.code_for(unit.def, w.loc), " (rear)" if w.rear else "", w.def.name,
			w.def.heat, ("%d×%d" % [w.def.missiles, w.def.damage]) if w.def.is_cluster() else RecordSheetView._dmg(w.def),
			w.def.range_text()]
		var status := "destroyed" if w.destroyed else ("spent" if w.spent else ("jammed" if w.jammed else ("ready" if unit.can_fire(w) else "unavailable")))
		var label := UiKit.label(panel, line + " • " + status, 21)
		label.add_theme_color_override("font_color", UiSkin.TEXT if status == "ready" else UiSkin.MUTED)
	if unit.weapons.is_empty():
		UiKit.label(panel, "No mounted weapons", 20)
	var bins := _card(parent, "Ammunition bins")
	for a: AmmoBin in unit.ammo:
		UiKit.label(bins, "%s • %s%s • %s" % [Location.code_for(unit.def, a.loc),
			a.weapon.name, " (" + a.kind + ")" if not a.kind.is_empty() else "",
			"destroyed" if a.destroyed else "%d shots left" % a.shots], 21)
	if unit.ammo.is_empty():
		UiKit.label(bins, "No ammunition bins", 20)


func _heat(parent: Control) -> void:
	UiSkin.rule(parent)
	UiKit.label(parent, "HEAT %d / %d • %s" % [unit.heat, HeatScale.MAX_HEAT,
		HeatScale.effects_text(unit.heat)], 23)
	UiKit.label(parent, "%d / %d working sinks%s • %d heat dissipation • %d switched off" % [
		unit.working_heat_sinks(), unit.def.heat_sinks, " (double)" if unit.def.double_heat_sinks else "",
		unit.dissipation(), unit.sinks_off], 20)
	var scale := GridContainer.new()
	scale.columns = 8
	parent.add_child(scale)
	for level in range(HeatScale.MAX_HEAT, -1, -1):
		var cell := PanelContainer.new()
		cell.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		var selected := level == clampi(unit.heat, 0, HeatScale.MAX_HEAT)
		var hue := Color(RecordSheetView._heat_color(level))
		cell.add_theme_stylebox_override("panel", UiSkin.panel_style(hue.darkened(0.75) if selected else UiSkin.SURFACE_HIGH,
			hue if selected else UiSkin.BORDER, 3, 3))
		scale.add_child(cell)
		var label := UiKit.label(cell, ("%d*" if selected else "%d") % level, 18)
		label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		label.add_theme_color_override("font_color", hue if selected else UiSkin.TEXT)
	UiKit.label(parent, "* current level • standard heat thresholds", 18)
	for level in range(HeatScale.MAX_HEAT, 0, -1):
		if HeatScale.effects_text(level) != HeatScale.effects_text(level - 1):
			UiKit.label(parent, "%d: %s" % [level, HeatScale.effects_text(level)], 19)


static func slot_text(slot: CritSlot, index: int, location_destroyed: bool) -> String:
	var prefix := "%02d  " % (index + 1)
	if slot.kind == CritSlot.Kind.EMPTY:
		return prefix + "[color=#a9bfcb]— Empty —[/color]"
	var title := slot.name.replace("_", " ").replace("[", "[lb]")
	if slot.hit or location_destroyed:
		return prefix + "[color=#f28a7b][s]" + title + "[/s][/color]"
	return prefix + title


func _critical_location(loc: int) -> void:
	var card := _card(_critical_grid, Location.name_for(unit.def, loc))
	var destroyed := unit.is_location_destroyed(loc)
	if destroyed or unit.flooded.get(loc, false):
		UiKit.label(card, "LOCATION DESTROYED" if destroyed else "LOCATION FLOODED", 19)
	var list := RichTextLabel.new()
	list.bbcode_enabled = true
	list.fit_content = true
	list.scroll_active = false
	list.add_theme_font_size_override("normal_font_size", 20)
	list.add_theme_color_override("default_color", UiSkin.TEXT)
	card.add_child(list)
	var rows: Array[String] = []
	for i in unit.slots[loc].size():
		rows.append(slot_text(unit.slots[loc][i], i, destroyed))
	list.text = "\n".join(rows)


## Return remaining and maximum physical pips; partial marks a worn but
## unremoved point (special armor/structure), never a second damage calculation.
static func pip_counts(u: Unit, loc: int, internal: bool, rear: bool = false) -> Vector3i:
	if internal:
		return Vector3i(u.structure[loc], StructureTable.points(u.def.tonnage, loc, u.def.quad), u.structure_partial[loc])
	if rear:
		return Vector3i(u.rear_armor[loc], u.def.rear_armor[loc], u.rear_partial[loc])
	return Vector3i(u.armor[loc], u.def.armor[loc], u.armor_partial[loc])


class PipDiagram extends Control:
	const CANVAS := Vector2(430, 252)
	var unit: Unit
	var internal := false

	func _ready() -> void:
		custom_minimum_size = Vector2(0, 298)
		size_flags_horizontal = Control.SIZE_EXPAND_FILL
		mouse_filter = Control.MOUSE_FILTER_IGNORE
		resized.connect(queue_redraw)

	func _draw() -> void:
		var scale_factor := minf(size.x / CANVAS.x, size.y / CANVAS.y)
		if scale_factor <= 0.0:
			return
		draw_set_transform(Vector2((size.x - CANVAS.x * scale_factor) * 0.5, 0),
			0.0, Vector2.ONE * scale_factor)
		draw_rect(Rect2(Vector2.ZERO, CANVAS), UiSkin.BACKGROUND)
		var offset := Vector2(53, 0) if internal else Vector2.ZERO
		_center(Rect2(offset.x, 0, 324, 22), ("INTERNAL STRUCTURE" if internal else "FRONT ARMOR") + (" • QUAD" if unit.def.quad else ""), 15, UiSkin.CYAN)
		var parts := MechDamageDoll.layout(unit.def.quad)
		for loc: int in parts:
			var rect: Rect2 = parts[loc]
			rect.position += offset
			_section(rect, loc, false)
		if not internal:
			_center(Rect2(331, 0, 96, 22), "REAR", 15, UiSkin.CYAN)
			for i in 3:
				var loc: int = [Location.RT, Location.CT, Location.LT][i]
				_section(Rect2(333, 24 + i * 72, 94, 68), loc, true)

	func _section(rect: Rect2, loc: int, rear: bool) -> void:
		var counts := ExpandedRecordSheet.pip_counts(unit, loc, internal, rear)
		var remaining := clampi(counts.x, 0, counts.y)
		var destroyed := unit.is_location_destroyed(loc)
		var hue := UiSkin.RED if destroyed or remaining == 0 else (UiSkin.AMBER if remaining * 2 <= counts.y else UiSkin.GREEN)
		if unit.flooded.get(loc, false) and not destroyed:
			hue = Color("#68b8f5")
		draw_rect(rect, UiSkin.SURFACE_HIGH)
		draw_rect(rect, hue, false, 1.2)
		_center(Rect2(rect.position, Vector2(rect.size.x, 17)), Location.code_for(unit.def, loc) + (" ×" if destroyed else ""), 13, hue)
		_center(Rect2(rect.position + Vector2(0, 15), Vector2(rect.size.x, 14)), "%d/%d" % [remaining, counts.y], 12, UiSkin.TEXT)
		if counts.y <= 0:
			return
		var area := Rect2(rect.position + Vector2(5, 31), rect.size - Vector2(10, 35))
		# Fit a circle for every point, including high-tonnage torsos.
		var columns := maxi(1, ceili(sqrt(float(counts.y) * area.size.x / maxf(area.size.y, 1.0))))
		var rows := ceili(float(counts.y) / columns)
		var step := minf(area.size.x / columns, area.size.y / rows)
		var radius := minf(3.6, step * 0.4)
		var origin := area.get_center() - Vector2(columns, rows) * step * 0.5 + Vector2.ONE * step * 0.5
		for i in counts.y:
			var at := origin + Vector2(i % columns, floori(float(i) / columns)) * step
			var fill := UiSkin.AMBER if counts.z > 0 and i == remaining - 1 else hue
			if i < remaining:
				draw_circle(at, radius, fill, true, -1.0, true)
			else:
				draw_circle(at, radius, UiSkin.MUTED.darkened(0.25), false, 1.0, true)

	func _center(rect: Rect2, text: String, font_size: int, hue: Color) -> void:
		var font := get_theme_default_font()
		var baseline := rect.position.y + (rect.size.y - font.get_height(font_size)) * 0.5 + font.get_ascent(font_size)
		draw_string(font, Vector2(rect.position.x, baseline), text, HORIZONTAL_ALIGNMENT_CENTER, rect.size.x, font_size, hue)
