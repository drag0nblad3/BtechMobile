class_name AndroidMemoryWatch
extends RefCounted
## Poll Android's last delivered trim level and system memory pressure.
## Godot 4.5 has no Android trim callback bridge; never claim real-time delivery.

var bridge
var manager
var activity_class
var process_info
var memory_info
var trim_field
var low_field
var available_field
var threshold_field
var last_trim := -1
var last_low := -1


func setup() -> bool:
	if OS.get_name() != "Android":
		return false
	var runtime = Engine.get_singleton("AndroidRuntime") if Engine.has_singleton("AndroidRuntime") else null
	bridge = Engine.get_singleton("JavaClassWrapper") if Engine.has_singleton("JavaClassWrapper") else null
	if runtime == null or bridge == null:
		return false
	var context = runtime.getApplicationContext()
	if context == null:
		return false
	manager = context.getSystemService("activity")
	activity_class = bridge.wrap("android.app.ActivityManager")
	var process_class = bridge.wrap("android.app.ActivityManager$RunningAppProcessInfo")
	var memory_class = bridge.wrap("android.app.ActivityManager$MemoryInfo")
	var reflection = bridge.wrap("java.lang.Class")
	if manager == null or activity_class == null or process_class == null or memory_class == null or reflection == null:
		return false
	# JavaClassWrapper uses the binary simple name, including the outer
	# class and dollar sign for nested classes (Godot 4.5 source).
	process_info = process_class.call("ActivityManager$RunningAppProcessInfo")
	if bridge.get_exception() != null or process_info == null:
		return false
	memory_info = memory_class.call("ActivityManager$MemoryInfo")
	if bridge.get_exception() != null or memory_info == null:
		return false
	var process_type = reflection.forName("android.app.ActivityManager$RunningAppProcessInfo")
	var memory_type = reflection.forName("android.app.ActivityManager$MemoryInfo")
	if process_info == null or memory_info == null or process_type == null or memory_type == null:
		return false
	trim_field = process_type.getField("lastTrimLevel")
	low_field = memory_type.getField("lowMemory")
	available_field = memory_type.getField("availMem")
	threshold_field = memory_type.getField("threshold")
	return trim_field != null and low_field != null and available_field != null and threshold_field != null


func sample() -> String:
	activity_class.getMyMemoryState(process_info)
	if bridge.get_exception() != null:
		return ""
	manager.getMemoryInfo(memory_info)
	if bridge.get_exception() != null:
		return ""
	var trim := int(trim_field.getInt(process_info))
	var low := int(bool(low_field.getBoolean(memory_info)))
	if bridge.get_exception() != null:
		return ""
	if trim == last_trim and low == last_low:
		return ""
	last_trim = trim
	last_low = low
	return "last_trim_level=%d system_low_memory=%s available=%sMiB threshold=%sMiB (polled)" % [
		trim, str(bool(low)), str(int(available_field.getLong(memory_info)) / 1048576),
		str(int(threshold_field.getLong(memory_info)) / 1048576)]
