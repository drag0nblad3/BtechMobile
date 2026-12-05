class_name CrashMonitor
extends Node
## App-lifetime diagnostics owner. All journal operations run on the main thread.
## Engine errors use Godot's own file logger; native OS kills may leave no stack.

const PERIOD := 2.0
static var journal: DiagnosticJournal
static var battle_active := false
var _elapsed := 0.0
var _background := false
var _memory := AndroidMemoryWatch.new()
var _memory_ready := false


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	journal = DiagnosticJournal.new()
	var old_identity: Variant = JSON.parse_string(journal.read("session.json")) if not journal.read("session.json").is_empty() else {}
	var exit_report := {}
	if not journal.read("current.log").is_empty() and DiagnosticJournal.end_status(journal.read("current.log")) != "clean":
		exit_report = AndroidExitReport.collect(old_identity if old_identity is Dictionary else {})
	journal.start(_previous_engine_tail(), exit_report)
	_memory_ready = _memory.setup()
	if OS.get_name() == "Android" and not _memory_ready:
		note("MEMORY_PRESSURE", "Android trim polling unavailable")
	note("BUILD", DiagnosticMetrics.build_revision())
	var ram := int(OS.get_memory_info().get("physical", 0))
	note("DEVICE", "%s | %s | Godot %s | %s / %s | RAM=%s" % [
		OS.get_name(), OS.get_version(), Engine.get_version_info().get("string", ""),
		RenderingServer.get_video_adapter_name(), RenderingServer.get_video_adapter_api_version(),
		("%.0f MiB" % (ram / 1048576.0)) if ram > 0 else "unavailable"])
	note("RENDERER", "%s | %s | model=%s | screen=%s" % [
		RenderingServer.get_current_rendering_method(), RenderingServer.get_current_rendering_driver_name(),
		OS.get_model_name(), str(DisplayServer.screen_get_size())])


static func note(kind: String, detail: String = "") -> void:
	if journal != null:
		journal.append(kind, detail)


func _process(delta: float) -> void:
	if _background or not battle_active:
		return
	_elapsed += delta
	if _elapsed < PERIOD:
		return
	_elapsed = 0.0
	_sample_memory_pressure()
	var camera := get_viewport().get_camera_3d()
	var pose := "no camera"
	if is_instance_valid(camera):
		pose = "camera=%s rotation=%s" % [str(camera.global_position), str(camera.global_rotation_degrees)]
	note("SAMPLE", "fps=%d static=%.1fMiB video=%.1fMiB objects=%d draw_calls=%d primitives=%d | %s | %s" % [
		Engine.get_frames_per_second(), Performance.get_monitor(Performance.MEMORY_STATIC) / 1048576.0,
		Performance.get_monitor(Performance.RENDER_VIDEO_MEM_USED) / 1048576.0,
		int(Performance.get_monitor(Performance.OBJECT_COUNT)),
		int(Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)),
		int(Performance.get_monitor(Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME)), pose, DiagnosticMetrics.process_memory()])


func _sample_memory_pressure() -> void:
	if _memory_ready:
		var detail := _memory.sample()
		if not detail.is_empty():
			note("MEMORY_PRESSURE", detail)


func _notification(what: int) -> void:
	if what == NOTIFICATION_APPLICATION_PAUSED:
		_background = true
		_sample_memory_pressure()
		note("SESSION_PAUSED")
	elif what == NOTIFICATION_APPLICATION_RESUMED:
		_background = false
		note("SESSION_RESUMED")
		_sample_memory_pressure()


func _exit_tree() -> void:
	if journal != null:
		journal.close()
		journal = null


static func _previous_engine_tail() -> String:
	var path := String(ProjectSettings.get_setting("debug/file_logging/log_path", "user://logs/godot.log"))
	var dir := path.get_base_dir()
	var prefix := path.get_file().get_basename()
	var newest := ""
	var stamp := -1
	for file in DirAccess.get_files_at(dir):
		if file == path.get_file() or not file.begins_with(prefix) or not file.ends_with(".log"):
			continue
		var candidate := dir.path_join(file)
		var modified := FileAccess.get_modified_time(candidate)
		if modified > stamp or (modified == stamp and candidate > newest):
			newest = candidate
			stamp = modified
	return DiagnosticJournal.file_tail(newest) if not newest.is_empty() else ""


static func report(mode: int) -> String:
	if journal == null:
		return "Diagnostics are not initialized."
	match mode:
		0: return journal.read("last-interrupted.txt")
		1: return journal.read("previous.log")
		_: return journal.read("current.log") + "\n--- Current engine log tail ---\n" + DiagnosticJournal.file_tail(
			String(ProjectSettings.get_setting("debug/file_logging/log_path", "user://logs/godot.log")))


static func reproduction(mode: int) -> String:
	if journal == null:
		return ""
	return journal.read(["last-interrupted.repro", "previous.repro", "current.repro"][clampi(mode, 0, 2)])


static func native_trace(mode: int) -> String:
	if journal == null or mode != 0:
		return ""
	return journal.read("last-interrupted.trace")
