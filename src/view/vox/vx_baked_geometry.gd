# Index: worker entry, bounded file envelope, model and surface serialization.
class_name VxBakedGeometry
extends RefCounted
## Immutable build-time CPU geometry. No Object/Resource decoding, scene nodes,
## GPU uploads, persistent user cache, or changes to live damage algorithms.
## Authored recipes remain the fallback and the editor's source of truth.

const ROOT := "res://data/voxel_baked"
const MAGIC := 0x42545658
const VERSION := 1
const MAX_RAW := 64 * 1024 * 1024
const MAX_COMPRESSED := 32 * 1024 * 1024
const HEADER_BYTES := 44
static var force_baked := false  ## Headless integration smoke only.


static func file_path(path: String, root: String = ROOT) -> String:
	return root.path_join(path.sha256_text() + ".vxb")


## The worker owns the decoded model and arrays until main-thread publication.
static func prepare(path: String) -> Dictionary:
	var result := load_bundled(path)
	return VxPreparedGeometry.prepare(path) if result.is_empty() else result


static func load_bundled(path: String) -> Dictionary:
	if OS.has_feature("editor") and not force_baked:
		return {}
	var started := Time.get_ticks_msec()
	var result := read_file(file_path(path), path, DiagnosticMetrics.build_revision())
	if not result.is_empty():
		result["baked"] = true
		result["decode_ms"] = Time.get_ticks_msec() - started
		# Existing worker timing consumers can distinguish raster/mesh from decode.
		result["raster_ms"] = 0
		result["surface_ms"] = 0
	return result


## Same Variant types as the recipe/mesher output, including insertion order of
## cell dictionaries (seeded damage orders depend on it). The binary Variant
## codec is native; avoid reconstructing hundreds of thousands of cells in GDScript.
static func pack(path: String, revision: String, prepared: Dictionary) -> Dictionary:
	var m: VxModel = prepared["model"]
	return {"version": VERSION, "path": path, "revision": revision, "model": {
		"id": m.id, "name": m.name, "voxel_size": m.voxel_size, "detail": m.detail,
		"colors": m.colors, "roles": m.roles, "parts": m.parts, "unit_id": m.unit_id,
		"legs": m.legs, "can_punch": m.can_punch, "ready_arm": m.ready_arm,
		"ready_roll": m.ready_roll, "muzzles": m.muzzles, "jets": m.jets,
		"weapons": m.weapons, "quality_report": m.quality_report, "mat": m._mat},
		"parts": prepared["parts"]}


static func _digest(bytes: PackedByteArray) -> PackedByteArray:
	var context := HashingContext.new()
	context.start(HashingContext.HASH_SHA256)
	context.update(bytes)
	return context.finish()


## Compiler-only. Each model is independently compressed so opening a battle
## never decompresses the whole catalog.
static func write_file(target: String, path: String, revision: String, prepared: Dictionary) -> bool:
	var m: VxModel = prepared.get("model")
	if m == null or not m.errors.is_empty():
		return false
	var raw := var_to_bytes(pack(path, revision, prepared))
	if raw.is_empty() or raw.size() > MAX_RAW:
		return false
	var compressed := raw.compress(FileAccess.COMPRESSION_ZSTD)
	if compressed.is_empty() or compressed.size() > MAX_COMPRESSED:
		return false
	var f := FileAccess.open(target + ".tmp", FileAccess.WRITE)
	if f == null:
		return false
	f.store_32(MAGIC)
	f.store_32(VERSION)
	f.store_32(raw.size())
	f.store_buffer(_digest(compressed))
	f.store_buffer(compressed)
	f.flush()
	var ok := f.get_error() == OK
	f.close()
	if not ok:
		DirAccess.remove_absolute(target + ".tmp")
		return false
	return DirAccess.rename_absolute(target + ".tmp", target) == OK


## Bounded, checksummed envelope. Only bundled files are passed by gameplay.
## Missing, stale, truncated or incompatible blobs are ordinary cache misses.
static func read_file(target: String, path: String, revision: String) -> Dictionary:
	if not FileAccess.file_exists(target):
		return {}
	var f := FileAccess.open(target, FileAccess.READ)
	if f == null or f.get_length() <= HEADER_BYTES or f.get_length() > HEADER_BYTES + MAX_COMPRESSED:
		return {}
	if f.get_32() != MAGIC or f.get_32() != VERSION:
		return {}
	var length := f.get_32()
	if length <= 0 or length > MAX_RAW:
		return {}
	var expected := f.get_buffer(32)
	var compressed := f.get_buffer(f.get_length() - HEADER_BYTES)
	f.close()
	if _digest(compressed) != expected:
		return {}
	var raw := compressed.decompress(length, FileAccess.COMPRESSION_ZSTD)
	if raw.size() != length:
		return {}
	# bytes_to_var does not deserialize Objects (unlike bytes_to_var_with_objects).
	var data: Variant = bytes_to_var(raw)
	if not data is Dictionary or data.get("version") != VERSION or data.get("path") != path or data.get("revision") != revision:
		return {}
	return _unpack(data)


static func _unpack(data: Dictionary) -> Dictionary:
	var d: Variant = data.get("model")
	var surfaces: Variant = data.get("parts")
	if not d is Dictionary or not surfaces is Dictionary:
		return {}
	for key in ["id", "name", "voxel_size", "detail", "colors", "roles", "parts", "unit_id",
			"legs", "can_punch", "ready_arm", "ready_roll", "muzzles", "jets", "weapons", "quality_report", "mat"]:
		if not d.has(key):
			return {}
	if not d["parts"] is Array or d["parts"].is_empty() or d["parts"].size() != surfaces.size():
		return {}
	# The compiler validates and round-trips every blob before export. Check the
	# structural contract too before a bundle reaches the mesh uploader.
	for spec: Variant in d["parts"]:
		if not spec is Dictionary or not spec.has("name") or not spec.get("cells") is Dictionary:
			return {}
		var entry: Variant = surfaces.get(spec["name"])
		if not entry is Dictionary or not entry.get("arrays") is Array or not entry.get("touching") is Dictionary or not entry.get("paint_bounds") is AABB or not entry.has("faces"):
			return {}
		var arrays: Array = entry["arrays"]
		if not arrays.is_empty():
			if arrays.size() != Mesh.ARRAY_MAX or not arrays[Mesh.ARRAY_VERTEX] is PackedVector3Array:
				return {}
			var count: int = arrays[Mesh.ARRAY_VERTEX].size()
			if count % 3 != 0 or not arrays[Mesh.ARRAY_NORMAL] is PackedVector3Array or not arrays[Mesh.ARRAY_COLOR] is PackedColorArray or not arrays[Mesh.ARRAY_TEX_UV2] is PackedVector2Array:
				return {}
			if arrays[Mesh.ARRAY_NORMAL].size() != count or arrays[Mesh.ARRAY_COLOR].size() != count or arrays[Mesh.ARRAY_TEX_UV2].size() != count:
				return {}
	var m := VxModel.new()
	m.id = d["id"]
	m.name = d["name"]
	m.voxel_size = d["voxel_size"]
	m.detail = d["detail"]
	m.colors = d["colors"]
	m.roles.assign(d["roles"])
	m.parts.assign(d["parts"])
	m.unit_id = d["unit_id"]
	m.legs = d["legs"]
	m.can_punch = d["can_punch"]
	m.ready_arm = d["ready_arm"]
	m.ready_roll = d["ready_roll"]
	m.muzzles = d["muzzles"]
	m.jets = d["jets"]
	m.weapons.assign(d["weapons"])
	m.quality_report = d["quality_report"]
	m._mat = d["mat"]
	# damage_orders intentionally starts empty, exactly as in a fresh recipe.
	return {"model": m, "parts": surfaces}
