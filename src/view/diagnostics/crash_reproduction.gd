class_name CrashReproduction
extends RefCounted
## Data-only reproduction package, independent of user save slots. Store initial
## deployment and most recent settled controller checkpoint, plus recent events.

const MAX_BYTES := 1024 * 1024
const MAX_EVENTS := 64
const FILE := "current.repro"
var initial := {}
var events: Array = []
var dirty := false


func begin(controller: GameController, bots: Array, skill: int, folder: String) -> bool:
	initial = snapshot(controller, bots, skill)
	events.clear()
	dirty = true
	return checkpoint(controller, bots, skill, folder)


static func snapshot(controller: GameController, bots: Array, skill: int) -> Dictionary:
	# Same data-only schema accepted by BattleSave.restore. Do not copy the
	# player's entire historical replay or other save/profile data.
	return {"schema": BattleSave.VERSION, "state": BattleCodec.pack(controller.state),
		"seed": str(controller.dice._rng.seed), "rng": str(controller.dice._rng.state),
		"bots": bots.duplicate(), "skill": skill, "training": -1, "frames": [],
		"finished": controller.state.game_over}


func record(event: GameEvent, state: GameState) -> void:
	events.append({"ms": Time.get_ticks_msec(), "turn": state.turn, "phase": state.phase,
		"type": String(event.type), "data": BattleCodec.pack(event.data)})
	if events.size() > MAX_EVENTS:
		events.pop_front()
	dirty = true


func checkpoint(controller: GameController, bots: Array, skill: int, folder: String,
		pose: Dictionary = {}) -> bool:
	if initial.is_empty():
		return false
	var package := {"format": "BtechMobile-repro-v1", "initial": initial,
		"checkpoint": snapshot(controller, bots, skill), "events": events,
		"camera": BattleCodec.pack(pose), "tick_ms": Time.get_ticks_msec(),
		"engine": Engine.get_version_info().get("string", ""),
		"build": DiagnosticMetrics.build_revision(),
		"voxels": GameSettings.voxel_mechs, "cinematic": GameSettings.cinematic_camera}
	var raw := JSON.stringify(package).to_utf8_buffer()
	var compressed := raw.compress(FileAccess.COMPRESSION_ZSTD)
	if compressed.is_empty() or compressed.size() > MAX_BYTES:
		return false
	var payload := "BTECH-REPRO-V1:" + str(raw.size()) + ":" + Marshalls.raw_to_base64(compressed)
	var path := folder.path_join(FILE)
	var temp := path + ".tmp"
	var file := FileAccess.open(temp, FileAccess.WRITE)
	if file == null:
		return false
	file.store_string(payload)
	file.flush()
	file = null
	var ok := DirAccess.rename_absolute(ProjectSettings.globalize_path(temp), ProjectSettings.globalize_path(path)) == OK
	if ok:
		dirty = false
	return ok
