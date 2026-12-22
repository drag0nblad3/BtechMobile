class_name AutoplayOverlay
extends ColorRect
## Covers the map campaign screen while the computer fights a battle for the
## player, one action a frame, then hands the finished MapAutoplay back.
## Cancelling leaves the meeting unfought.

signal finished(battle: MapAutoplay)
signal cancelled

var battle: MapAutoplay
var _progress: Label


func _init(b: MapAutoplay = null) -> void:
	battle = b
	color = Color(0.03, 0.06, 0.09, 0.94)
	mouse_filter = Control.MOUSE_FILTER_STOP


func _ready() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	var center := CenterContainer.new()
	add_child(center)
	center.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	var card := UiKit.panel(center)
	card.custom_minimum_size.x = 520
	UiKit.label(card, "Your lance is fighting", 30)
	UiKit.label(card, "The computer commands both sides under the full rules. Damage, wounds and losses count.", UiKit.SMALL)
	_progress = UiKit.label(card, battle.progress(), UiKit.FONT)
	UiKit.button(card, "CANCEL", func():
		set_process(false)
		cancelled.emit()
		queue_free(), Vector2(0, 56), "subtle").name = "CancelAutoplay"


func _process(_delta: float) -> void:
	if battle.step():
		_progress.text = battle.progress()
		return
	set_process(false)
	finished.emit(battle)
	queue_free()
