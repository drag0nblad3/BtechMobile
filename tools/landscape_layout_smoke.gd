extends SceneTree
## Check real Control rectangles at two landscape viewport sizes.


func _initialize() -> void:
	call_deferred("_run")


func _run() -> void:
	for dimensions: Vector2i in [Vector2i(1280, 720), Vector2i(1600, 720)]:
		var viewport := SubViewport.new()
		viewport.size = dimensions
		root.add_child(viewport)
		for screen: Control in [GameLauncher.new(), BattlePauseMenu.new(), DrillScreen.new()]:
			viewport.add_child(screen)
			for frame in 4:
				await process_frame
			var bounds := Rect2(Vector2.ZERO, Vector2(dimensions))
			if screen is BattlePauseMenu and screen.size != bounds.size:
				printerr("LAYOUT_FAILED: pause menu covers ", screen.size, " of ", dimensions)
				quit(1)
				return
			var count := 0
			for node in screen.find_children("*", "Button", true, false):
				var button := node as Button
				if not button.is_visible_in_tree():
					continue
				count += 1
				if not bounds.encloses(button.get_global_rect()):
					printerr("LAYOUT_FAILED ", dimensions, " ", screen.get_script().resource_path,
						" ", button.text, " ", button.get_global_rect())
					quit(1)
					return
			if count < 5:
				printerr("LAYOUT_FAILED: missing controls")
				quit(1)
				return
			if screen is GameLauncher:
				if screen.find_child("VoxelLabButton", true, false) != null or screen.find_child("VxShowcaseButton", true, false) != null:
					printerr("LAYOUT_FAILED: development labs exposed")
					quit(1)
					return
				var first := screen.find_child("TrainingButton", true, false) as Button
				var second := screen.find_child("CampaignButton", true, false) as Button
				if first == null or second == null or second.get_global_rect().position.x < first.get_global_rect().end.x:
					printerr("LAYOUT_FAILED: launcher not using two columns")
					quit(1)
					return
			screen.free()
		for screen: Control in [TrainingScreen.new(), CampaignScreen.new(), MapCampaignScreen.new(),
				TechnicalReadout.new(), SaveSlotScreen.new()]:
			viewport.add_child(screen)
			for frame in 4:
				await process_frame
			var back := screen.find_child("MenuBack", true, false) as Button
			var scroll := screen.find_child("ScreenScroll", true, false) as ScrollContainer
			var bounds := Rect2(Vector2.ZERO, Vector2(dimensions))
			if back == null or scroll == null or not bounds.encloses(back.get_global_rect()) \
					or scroll.size.x < dimensions.x * 0.9 or scroll.size.y < 400.0:
				printerr("LAYOUT_FAILED: narrow screen or inaccessible Back ", screen.get_script().resource_path)
				quit(1)
				return
			if screen is TechnicalReadout:
				var tabs := screen.find_child("ReadoutTabs", true, false) as TabContainer
				var heading := screen.find_child("UnitHeading", true, false) as Label
				if tabs == null or tabs.size.y < scroll.size.y - 32.0 or heading == null or not heading.text.contains("BV"):
					printerr("LAYOUT_FAILED: readout not filling available height or missing identity")
					quit(1)
					return
				var results := screen.find_child("EquipmentResults", true, false) as ItemList
				var detail := screen.find_child("EquipmentDetails", true, false) as Label
				tabs.current_tab = 1
				for frame in 3:
					await process_frame
				if results == null or detail == null or results.item_count == 0 or results.get_selected_items().is_empty() or detail.text.is_empty() or results.size.y < 120.0:
					printerr("LAYOUT_FAILED: equipment list empty or not visible by default")
					quit(1)
					return
			screen.free()
		if not await _check_battle_hud(viewport, dimensions):
			quit(1)
			return
		viewport.free()
	print("landscape layout smoke ok")
	quit(0)


## Long advice, a large log and an open side panel together must leave every
## battle button on screen and big enough for a finger.
func _check_battle_hud(viewport: SubViewport, dimensions: Vector2i) -> bool:
	var hud := BattleHud.new()
	viewport.add_child(hud)
	hud.undo_button.visible = true
	hud.log_view.cycle_size()  # large
	for i in 40:
		hud.log_view.add_line("Line %d of a long battle log." % i)
	hud.set_info("Hunchback HBK-4G  ·  Walk 4/4 MP  ·  to 0613  ·  heat 12 (+1)")
	hud.set_tip("Moving three hexes makes you harder to hit, but spoils your own aim. ".repeat(20))
	var filler := Control.new()
	filler.custom_minimum_size = Vector2(500, 1200)
	hud.show_side(filler)
	var ok := true
	var bounds := Rect2(Vector2.ZERO, Vector2(dimensions))
	for attacking: bool in [false, true]:
		hud.show_move_controls(not attacking)
		hud.show_attack_controls(attacking)
		hud.flip_button.visible = attacking
		for frame in 4:
			await process_frame
		if hud.tip.size.y < 100.0:
			printerr("LAYOUT_FAILED: advice text collapsed to ", hud.tip.size)
			ok = false
		for node in hud.find_children("*", "Button", true, false):
			var button := node as Button
			if not button.is_visible_in_tree():
				continue
			var rect := button.get_global_rect()
			if not bounds.encloses(rect) or minf(rect.size.x, rect.size.y) < UiKit.TOUCH_MIN:
				printerr("LAYOUT_FAILED ", dimensions, " battle button ", button.text, " ", rect)
				ok = false
	hud.free()
	return ok
