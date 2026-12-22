class_name MapAutoplay
extends RefCounted
## A map campaign meeting fought by the computer on both sides, through the
## same rules, dice and Bot as a played battle. Call `step` until `done`,
## one action at a time so the screen stays alive, then write the result
## back with `MapBattle.finish` like any other battle.

const MAX_TURNS := 30  ## Longer than any timed mission; a draw after that.
const MAX_REFUSED := 5

var controller: GameController
var rosters: Array = []
var skill := BotSkill.Level.VETERAN
var done := false
var _refused := 0


## null if a side can't field a 'Mech.
static func begin(mc: MapCampaign, b: Dictionary, db: UnitDb, seed_value: int, level: int) -> MapAutoplay:
	var built := MapBattle.build(mc, b, db, seed_value)
	if built.is_empty():
		return null
	var a := MapAutoplay.new()
	a.controller = GameController.new(built["state"], seed_value)
	a.rosters = built["rosters"]
	a.skill = level
	a.controller.start_turn()
	return a


## One action; false once the battle is over.
func step() -> bool:
	var s := controller.state
	if not done and not s.game_over:
		_refused = 0 if Bot.act(controller, controller.deciding_side(), skill) else _refused + 1
	done = s.game_over or s.turn > MAX_TURNS or _refused >= MAX_REFUSED
	return not done


## The winning side, or -1 for a draw or a battle called off.
func winner() -> int:
	return controller.state.winner if controller.state.game_over else -1


func kills() -> Dictionary:
	return CampaignBattle.kill_credit(controller.history)


## "Turn 5 · 3 of yours against 2".
func progress() -> String:
	var s := controller.state
	var left := [0, 0]
	for u in s.all_units():
		if s.mission.remains(u):
			left[u.side] += 1
	return "Turn %d  ·  %d of yours against %d" % [s.turn, left[0], left[1]]
