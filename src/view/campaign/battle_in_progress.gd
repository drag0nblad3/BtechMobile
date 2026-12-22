class_name BattleInProgress
extends RefCounted
## The card shown instead of new orders while a campaign battle is saved
## part-way: go back to it, or give it up (tap twice).


static func add(list: Control, text: String, give_up: String, armed: bool, on_give_up: Callable) -> void:
	var card := UiKit.panel(list)
	UiKit.label(card, "Battle in progress", 26)
	UiKit.label(card, text, UiKit.SMALL)
	UiKit.button(card, "RESUME BATTLE", resume.bind(list), Vector2(0, 64), "primary").name = "ResumeBattle"
	UiKit.button(card, "TAP AGAIN TO CONFIRM" if armed else give_up, on_give_up, Vector2(0, 52), "subtle").name = "GiveUpBattle"


static func resume(from: Node) -> void:
	BattleLaunch.load_autosave = true
	from.get_tree().change_scene_to_file(BattleLaunch.BATTLE_SCENE)
