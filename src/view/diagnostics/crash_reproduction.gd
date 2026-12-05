class_name CrashReproduction
extends RefCounted
## Data-only reproduction package, independent of user save slots. Store initial
## deployment and most recent settled controller checkpoint, plus recent events.

const MAX_BYTES := 256 * 1024  ## Keep base64 clipboard under Android Binder limits.
const MAX_RAW_BYTES := 16 * 1024 * 1024
const MAX_EVENTS := 64
const FILE := "current.repro"
var initial := {}
var latest := {}
var last_pose := {}
var events: Array = []
var dirty := false


func begin(controller: GameController, bots: Array, skill: int, folder: String) -> bool:
	# Never associate an older battle's snapshot with a failed new deployment.
	var old := folder.path_join(FILE)
	if FileAccess.file_exists(old):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(old))
	initial = snapshot(controller, bots, skill)
	latest = initial
	last_pose = {}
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
	if dirty:
		latest = snapshot(controller, bots, skill)
	var package := {"format": "BtechMobile-repro-v1", "initial": initial,
		"checkpoint": latest, "events": events,
		"camera": BattleCodec.pack(pose), "tick_ms": Time.get_ticks_msec(),
		"engine": Engine.get_version_info().get("string", ""),
		"build": DiagnosticMetrics.build_revision(),
		"voxels": GameSettings.voxel_mechs, "cinematic": GameSettings.cinematic_camera}
	var raw := JSON.stringify(package).to_utf8_buffer()
	if raw.size() > MAX_RAW_BYTES:
		return false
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
		last_pose = pose.duplicate()
	return ok


## Decode only data, with compressed and expanded length checks. For QA tools;
## not an automatic import of arbitrary clipboard content into live gameplay.
static func decode(payload: String) -> Dictionary:
	if payload.length() > MAX_BYTES * 2:
		return {}
	var pieces := payload.split(":", true, 2)
	if pieces.size() != 3 or pieces[0] != "BTECH-REPRO-V1" or not pieces[1].is_valid_int():
		return {}
	var size := int(pieces[1])
	if size <= 0 or size > MAX_RAW_BYTES:
		return {}
	var compressed := Marshalls.base64_to_raw(pieces[2])
	if compressed.is_empty() or compressed.size() > MAX_BYTES:
		return {}
	var raw := compressed.decompress(size, FileAccess.COMPRESSION_ZSTD)
	if raw.size() != size:
		return {}
	var result: Variant = JSON.parse_string(raw.get_string_from_utf8())
	if result is Dictionary and result.get("format") == "BtechMobile-repro-v1":
		return result
	return {}
