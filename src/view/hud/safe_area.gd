class_name SafeArea
extends RefCounted
## Insets (in HUD pixels) that keep controls clear of notches, camera cutouts and
## gesture bars on phones. All zero on desktop.


static func insets(viewport: Viewport) -> Dictionary:
	var out := {"left": 0, "right": 0, "top": 0, "bottom": 0}
	if not OS.has_feature("mobile"):
		return out
	var screen := Vector2(DisplayServer.screen_get_size())
	var safe := Rect2(DisplayServer.get_display_safe_area())
	if screen.x <= 0.0 or screen.y <= 0.0 or safe.size.x <= 0.0:
		return out
	var to_hud := viewport.get_visible_rect().size / screen
	out["left"] = ceili(safe.position.x * to_hud.x)
	out["top"] = ceili(safe.position.y * to_hud.y)
	out["right"] = ceili((screen.x - safe.end.x) * to_hud.x)
	out["bottom"] = ceili((screen.y - safe.end.y) * to_hud.y)
	return out


## Call `on_change` when the insets move. Flipping a phone from one landscape
## side to the other swaps the notch side without resizing anything, so no
## engine signal reports it; a slow timer on `owner` does.
static func watch(owner: Node, on_change: Callable) -> void:
	if not OS.has_feature("mobile"):
		return
	var last := [insets(owner.get_viewport())]
	var timer := Timer.new()
	timer.wait_time = 1.0
	timer.autostart = true
	timer.process_mode = Node.PROCESS_MODE_ALWAYS
	timer.timeout.connect(func() -> void:
		var now := insets(owner.get_viewport())
		if now != last[0]:
			last[0] = now
			on_change.call())
	# Internal, so containers and UiKit.clear() never see it as content.
	owner.add_child(timer, false, Node.INTERNAL_MODE_BACK)
