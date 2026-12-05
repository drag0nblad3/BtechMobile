class_name DiagnosticMetrics
extends RefCounted
## Read-only, bounded diagnostics. Mesh counts describe allocated scene geometry,
## not the GPU's per-frame submission counters (which include additional passes).

const BUILD_INFO := "res://data/build_info.json"


static func build_revision() -> String:
	if not FileAccess.file_exists(BUILD_INFO):
		return "unknown (unstamped build)"
	var raw: Variant = JSON.parse_string(FileAccess.get_file_as_string(BUILD_INFO))
	if raw is Dictionary:
		return str(raw.get("commit", "unknown"))
	return "unknown (invalid build stamp)"


## Android/Linux procfs may be restricted. Never report an unavailable value as zero.
static func process_memory() -> String:
	if OS.get_name() not in ["Android", "Linux"]:
		return "rss=unavailable peak_rss=unavailable"
	var file := FileAccess.open("/proc/self/status", FileAccess.READ)
	if file == null:
		return "rss=unavailable peak_rss=unavailable"
	var fields := {}
	for i in 128:
		var line := file.get_line()
		if line.is_empty():
			break
		if line.begins_with("VmRSS:") or line.begins_with("VmHWM:"):
			var pair := line.split(":", true, 1)
			var kb := pair[1].strip_edges().get_slice(" ", 0)
			if kb.is_valid_int() and int(kb) > 0:
				fields[pair[0]] = "%.1fMiB" % (float(kb) / 1024.0)
	return "rss=%s peak_rss=%s" % [fields.get("VmRSS", "unavailable"), fields.get("VmHWM", "unavailable")]


static func log_geometry(map_view: Node3D, units: Node3D) -> void:
	var cached := {}
	var categories := {}
	for child in map_view.get_children():
		var category := str(child.name)
		if category.begins_with("Terrain_"):
			category = "Terrain"
		var subtotal := count_geometry(child, cached)
		var previous: Vector3i = categories.get(category, Vector3i.ZERO)
		categories[category] = previous + subtotal
	categories["Units"] = count_geometry(units, cached)
	for category in categories:
		var n: Vector3i = categories[category]
		CrashMonitor.note("GEOMETRY", "%s batches=%d instances=%d triangles=%d (scene total)" % [category, n.x, n.y, n.z])


## x: mesh batches, y: mesh instances, z: triangles including instances.
static func count_geometry(root: Node, cached: Dictionary) -> Vector3i:
	var count := Vector3i.ZERO
	var stack: Array[Node] = [root]
	while not stack.is_empty():
		var node: Node = stack.pop_back()
		var mesh: Mesh
		var instances := 0
		if node is MultiMeshInstance3D and node.multimesh != null:
			mesh = node.multimesh.mesh
			instances = node.multimesh.instance_count
		elif node is MeshInstance3D:
			mesh = node.mesh
			instances = 1
		if mesh != null and instances > 0:
			var id := mesh.get_instance_id()
			if not cached.has(id):
				cached[id] = _triangles(mesh)
			count += Vector3i(1, instances, int(cached[id]) * instances)
		for child in node.get_children():
			stack.append(child)
	return count


static func _triangles(mesh: Mesh) -> int:
	if mesh is ArrayMesh:
		var triangles := 0
		for i in mesh.get_surface_count():
			if mesh.surface_get_primitive_type(i) != Mesh.PRIMITIVE_TRIANGLES:
				continue
			var length: int = mesh.surface_get_array_index_len(i)
			if length <= 0:
				length = mesh.surface_get_array_len(i)
			triangles += int(length / 3.0)
		return triangles
	# Primitive meshes are small; cache the result once per resource.
	return int(mesh.get_faces().size() / 3.0)
