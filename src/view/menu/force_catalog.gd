class_name ForceCatalog
extends RefCounted
## Searchable, paginated unit catalog. Only one unit category is built at once.

const TYPES := ["'Mechs", "Vehicles", "Battle Armor", "Support"]
const PAGE_SIZE := 20

var db: UnitDb
var builder: ForceBuilder
var mode := DesignFilter.Mode.ALL
var category := 0
var active_side := 0
var query := ""
var verified_only := false
var weight := 0  ## ForceCatalogQuery.CLASSES index, 0 = all.
var sort_by := 0  ## ForceCatalogQuery.SORTS index.
var _context_key := ""
var _on_add: Callable
var _on_favorite: Callable
var _favorite_revision := -1
var _config := {}
var _shown := PAGE_SIZE
var _cards: Array[Dictionary] = []
var _list: VBoxContainer
var _counter: Label
var _more: Button
var _tech: Button
var _historical: Button
var _tab_buttons: Array[Button] = []
var _class_buttons: Array[Button] = []
var _class_row: HBoxContainer
var _sort: Button


func _init(unit_db: UnitDb, on_add: Callable, force_builder: ForceBuilder,
		on_favorite: Callable = Callable()) -> void:
	db = unit_db
	builder = force_builder
	_on_add = on_add
	_on_favorite = on_favorite


func build(parent: Control) -> void:
	var scroll := ScrollContainer.new()
	scroll.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	scroll.size_flags_stretch_ratio = 1.25
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	parent.add_child(scroll)
	var outer := VBoxContainer.new()
	outer.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	outer.add_theme_constant_override("separation", 8)
	scroll.add_child(outer)
	var search_row := HBoxContainer.new()
	search_row.add_theme_constant_override("separation", 6)
	outer.add_child(search_row)
	var search := LineEdit.new()
	search.name = "UnitSearch"
	search.placeholder_text = "Search name, model, weapons…"
	search.clear_button_enabled = true
	search.custom_minimum_size.y = 56
	search.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	search.add_theme_font_size_override("font_size", 20)
	search.text_changed.connect(func(t: String): query = t; rebuild())
	search_row.add_child(search)
	var tabs := HBoxContainer.new()
	tabs.add_theme_constant_override("separation", 4)
	outer.add_child(tabs)
	for i in TYPES.size():
		var index := i
		var tab := UiKit.button(tabs, TYPES[i], func(): _change_type(index),
			Vector2(0, 49), "subtle")
		tab.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		tab.add_theme_font_size_override("font_size", 18)
		tab.clip_text = true
		_tab_buttons.append(tab)
	var filters := HBoxContainer.new()
	filters.add_theme_constant_override("separation", 4)
	outer.add_child(filters)
	_tech = UiKit.button(filters, "", func():
		mode = DesignFilter.next(mode)
		rebuild(), Vector2(0, 48), "subtle")
	_historical = UiKit.button(filters, "", func():
		verified_only = not verified_only
		rebuild(), Vector2(0, 48), "subtle")
	for b in [_tech, _historical]:
		b.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		b.add_theme_font_size_override("font_size", 17)
		b.clip_text = true
	_class_row = HBoxContainer.new()
	_class_row.add_theme_constant_override("separation", 4)
	outer.add_child(_class_row)
	for i in ForceCatalogQuery.CLASSES.size():
		var index := i
		var chip := UiKit.button(_class_row, ForceCatalogQuery.CLASSES[i], func():
			weight = index
			rebuild(), Vector2(0, 46), "subtle")
		chip.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		chip.add_theme_font_size_override("font_size", 17)
		chip.clip_text = true
		_class_buttons.append(chip)
	_sort = UiKit.button(search_row, "", func():
		sort_by = (sort_by + 1) % ForceCatalogQuery.SORTS.size()
		rebuild(), Vector2(150, 56), "subtle")
	_sort.add_theme_font_size_override("font_size", 17)
	_counter = UiKit.label(outer, "", 17)
	_list = VBoxContainer.new()
	_list.add_theme_constant_override("separation", 8)
	outer.add_child(_list)
	_more = UiKit.button(outer, "SHOW MORE", func():
		_shown += PAGE_SIZE
		_draw(), Vector2(0, 58))
	rebuild()


func set_active_side(side: int) -> void:
	active_side = side
	rebuild()


func _change_type(next_type: int) -> void:
	category = next_type
	rebuild()


func rebuild() -> void:
	_shown = PAGE_SIZE
	_draw()


func _matches() -> Array[Dictionary]:
	var matches: Array[Dictionary] = []
	if category == 0:
		for g: Array in DesignFilter.groups(db, mode):
			var variants: Array = g.filter(func(d: UnitDef) -> bool:
				return ForceCatalogQuery.matches(d, query) and ForceCatalogQuery.in_class(d, weight) and (
					not verified_only or builder.availability_for(active_side, d.id)["status"] == "available"))
			if variants.is_empty():
				continue
			variants = UnitFavorites.prioritized(variants, UnitFavorites.design_id)
			var key: String = g[0].chassis if not String(g[0].chassis).is_empty() else g[0].id
			var selected := String(_config.get(key, ""))
			var index := 0
			for i in variants.size():
				if variants[i].id == selected:
					index = i
					break
			matches.append({"def": variants[index], "group": variants, "key": key})
	else:
		var source: Array = db.sorted_vehicles() if category == 1 else (
			db.sorted_battle_armor() if category == 2 else db.sorted_assets())
		for def: UnitDef in source:
			if DesignFilter.keeps(def, mode) and ForceCatalogQuery.matches(def, query) \
					and ForceCatalogQuery.in_class(def, weight if category < 2 else 0) and (
					not verified_only or builder.availability_for(active_side, def.id)["status"] == "available"):
				matches.append({"def": def, "group": [def]})
	ForceCatalogQuery.sort(matches, sort_by, builder, active_side)
	var ordered: Array[Dictionary] = []
	ordered.assign(UnitFavorites.prioritized(matches, func(entry: Dictionary) -> String:
		return UnitFavorites.first_favorite(entry["group"])))
	return ordered


func _draw() -> void:
	if _list == null:
		return
	_favorite_revision = UnitFavorites.revision
	UiKit.clear(_list)
	_cards.clear()
	for i in _tab_buttons.size():
		UiSkin.button(_tab_buttons[i], "selected" if i == category else "subtle")
	_tech.text = "TECH: " + ["ALL", "INNER SPHERE", "CLAN"][mode] + " ▸"
	_historical.text = "HISTORY: " + ("VERIFIED" if verified_only else "ALL") + " ▸"
	_class_row.visible = category < 2
	for i in _class_buttons.size():
		UiSkin.button(_class_buttons[i], "selected" if i == weight else "subtle")
	_sort.text = "SORT: " + ForceCatalogQuery.SORTS[sort_by].to_upper()
	var matches := _matches()
	var count := mini(_shown, matches.size())
	_counter.text = "%d of %d matches  •  Add to %s" % [
		count, matches.size(), Names.side(active_side)]
	if matches.is_empty():
		UiSkin.label(UiKit.label(_list, "No verified units here. Broaden your search or turn off the history filter." if verified_only else "No matching units. Try a different name or filter.", 19), "muted")
	for i in count:
		var entry: Dictionary = matches[i]
		var def: UnitDef = entry["def"]
		var group: Array = entry["group"]
		var group_key: String = entry.get("key", def.id)
		var card := ForceCatalogCard.build(_list, def, group,
			func(): _on_add.call(active_side, def.id),
			func():
				_config[group_key] = group[(group.find(def) + 1) % group.size()].id
				_draw(), _favorites_changed)
		_cards.append(card)
	_more.visible = count < matches.size()
	_context_key = "%d:%s" % [builder.era_year, builder.factions[active_side]]
	refresh()


func _favorites_changed() -> void:
	if _on_favorite.is_valid():
		_on_favorite.call()
	else:
		_draw()


func refresh() -> void:
	if _list == null:
		return
	if _favorite_revision != UnitFavorites.revision:
		_draw()
		return
	if verified_only and _context_key != ("%d:%s" % [builder.era_year, builder.factions[active_side]]):
		rebuild()
		return
	for card: Dictionary in _cards:
		var def: UnitDef = card["def"]
		var button: Button = card["button"]
		var why := builder.cant_add(active_side, def.id)
		var current := builder.bv(active_side)
		var proposed := builder.bv(active_side, def.id)
		(card["cost"] as Label).text = "+%d BV  •  %d left after" % [
			proposed - current, builder.budget - proposed]
		var warning := ""
		if builder.availability_mode != EraAvailability.Mode.OFF:
			var report := builder.availability_for(active_side, def.id)
			if report["status"] != "available":
				warning = "HISTORY: " + String(report["reason"])
		var info := card["info"] as Label
		info.text = why if why != "" else warning
		info.visible = info.text != ""
		button.disabled = why != ""
		button.text = "ADD TO " + Names.side(active_side).to_upper()
		UiSkin.button(button, "primary" if why == "" else "subtle")
	_counter.text = _counter.text.get_slice("  •  ", 0) + "  •  Add to " + Names.side(active_side)
