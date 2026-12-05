class_name AndroidExitReport
extends RefCounted
## Android-only postmortem lookup. Match PID and session start; never attach a
## different process's historical crash. Trace is raw (native protobuf or ANR text).

const TRACE_LIMIT := 256 * 1024
const REASONS := {0: "unknown", 1: "exit self", 2: "signaled", 3: "low memory",
	4: "Java crash", 5: "native crash", 6: "ANR", 7: "initialization failure",
	8: "permission change", 9: "excess resource usage", 10: "user requested",
	11: "user stopped", 12: "dependency died", 13: "other", 14: "freezer",
	15: "package state change", 16: "package updated"}


static func session_identity() -> Dictionary:
	return {"pid": OS.get_process_id(), "started_ms": int(Time.get_unix_time_from_system() * 1000.0)}


static func matches(pid: int, stamp: int, identity: Dictionary, now: int) -> bool:
	return pid > 0 and pid == int(identity.get("pid", -1)) \
		and stamp >= int(identity.get("started_ms", now + 1)) and stamp <= now


static func collect(identity: Dictionary) -> Dictionary:
	if OS.get_name() != "Android":
		return {}
	if identity.is_empty():
		return {"summary": "No saved process identity; cannot safely match previous exit."}
	var runtime = Engine.get_singleton("AndroidRuntime") if Engine.has_singleton("AndroidRuntime") else null
	var bridge = Engine.get_singleton("JavaClassWrapper") if Engine.has_singleton("JavaClassWrapper") else null
	if runtime == null or bridge == null:
		return {"summary": "AndroidRuntime unavailable."}
	var version = bridge.wrap("android.os.Build$VERSION")
	if version == null or int(version.SDK_INT) < 30:
		return {"summary": "Historical exit reasons require Android 11 (API 30)."}
	var context = runtime.getApplicationContext()
	if context == null:
		return {"summary": "Android context unavailable."}
	var manager = context.getSystemService("activity")
	if manager == null:
		return {"summary": "ActivityManager unavailable."}
	var records = manager.getHistoricalProcessExitReasons(context.getPackageName(), int(identity.get("pid", 0)), 8)
	if bridge.get_exception() != null or records == null:
		return {"summary": "Android exit history unavailable."}
	var now := int(Time.get_unix_time_from_system() * 1000.0)
	for i in mini(int(records.size()), 8):
		var record = records.get(i)
		if record == null:
			continue
		var pid := int(record.getPid())
		var stamp := int(record.getTimestamp())
		if not matches(pid, stamp, identity, now):
			continue
		var reason := int(record.getReason())
		var summary := "reason=%d (%s) status=%s timestamp_ms=%d pid=%d importance=%s PSS=%sKiB RSS=%sKiB description=%s" % [
			reason, REASONS.get(reason, "unrecognized"), str(record.getStatus()), stamp, pid,
			str(record.getImportance()), str(record.getPss()), str(record.getRss()), str(record.getDescription()).left(2048)]
		var trace := _trace(record, int(version.SDK_INT), bridge)
		return {"summary": summary + "\n" + str(trace.get("note", "")), "trace": trace.get("data", "")}
	return {"summary": "No Android exit record matched the previous PID and session start."}


static func _trace(record, sdk: int, bridge) -> Dictionary:
	var stream = record.getTraceInputStream()
	if bridge.get_exception() != null or stream == null:
		return {"note": "No native/ANR trace retained by Android."}
	var data := PackedByteArray()
	var failed := false
	if sdk >= 33:
		var raw = stream.readNBytes(TRACE_LIMIT + 1)
		failed = bridge.get_exception() != null
		if raw is PackedByteArray:
			data = raw
	else:
		# ByteBuffer stays on Java side; do not rely on JNI copying mutations
		# back into a GDScript byte array. Channels are available before API 30.
		var channels = bridge.wrap("java.nio.channels.Channels")
		var buffers = bridge.wrap("java.nio.ByteBuffer")
		var channel = channels.newChannel(stream)
		var buffer = buffers.allocate(TRACE_LIMIT + 1)
		if channel != null and buffer != null:
			for i in 1024:
				if int(buffer.remaining()) <= 0:
					break
				var read_count := int(channel.read(buffer))
				if bridge.get_exception() != null:
					failed = true
					break
				if read_count <= 0:
					break
			var raw = buffer.array()
			if raw is PackedByteArray:
				data = raw.slice(0, int(buffer.position()))
			channel.close()
		else:
			failed = true
	stream.close()
	if failed or data.is_empty():
		return {"note": "Trace could not be read (or was empty)."}
	var truncated := data.size() > TRACE_LIMIT
	if truncated:
		data.resize(TRACE_LIMIT)
	return {"note": "Trace retained: %d bytes%s; use Copy Native Trace. Native traces are protobuf, not text." % [
		data.size(), " (truncated)" if truncated else ""],
		"data": Marshalls.raw_to_base64(data)}
