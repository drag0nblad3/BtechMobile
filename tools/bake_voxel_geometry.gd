extends SceneTree
## Compile precisely the ordinary battle tier, not the opt-in 150k display
## tier. Starter formations and the smoke scenario first; -- all adds every
## distinct playable Mech path. -- smoke compiles one actual model for CI.

func _initialize() -> void:
	_run.call_deferred()


func _run() -> void:
	var args := OS.get_cmdline_user_args()
	var mode := "all" if args.has("all") else ("smoke" if args.has("smoke") else "starter")
	var revision := DiagnosticMetrics.build_revision()
	if revision.begins_with("unknown"):
		_fail("build revision not stamped")
		return
	var db := UnitDb.load_dir()
	var ids: Array[String] = []
	for form: Dictionary in StarterFormations.all():
		for id: String in form.get("units", []):
			if not ids.has(id):
				ids.append(id)
	var scenario: Variant = JsonFile.read("res://data/scenarios/test_skirmish.json")
	for item: Dictionary in scenario["units"]:
		if not ids.has(String(item["def"])):
			ids.append(String(item["def"]))
	if mode == "smoke":
		ids = ["atlas_as7d"]
	elif mode == "all":
		for id: String in db.by_id:
			if not ids.has(id):
				ids.append(id)
	var paths: Array[String] = []
	for id: String in ids:
		var d := db.get_def(id)
		if d == null or d.is_support():
			continue
		var path := UnitVoxels.model_path(d)
		if VxRecipeStore.exists(path) and not paths.has(path):
			paths.append(path)
	if paths.is_empty():
		_fail("no playable voxel recipes found")
		return
	if DirAccess.make_dir_recursive_absolute(VxBakedGeometry.ROOT) != OK:
		_fail("cannot create output directory")
		return
	# Remove stale blobs before producing this build's selected catalog.
	for filename: String in DirAccess.get_files_at(VxBakedGeometry.ROOT):
		if filename.ends_with(".vxb") or filename.ends_with(".tmp"):
			DirAccess.remove_absolute(VxBakedGeometry.ROOT.path_join(filename))
	var total_bytes := 0
	var skipped := 0
	var baked := 0
	var started := Time.get_ticks_msec()
	for path: String in paths:
		var result := _bake(path, revision)
		if result < 0:
			# Some authored models may lack a valid full rig or exceed the
			# envelope. Preserve the existing runtime behavior for those paths.
			skipped += 1
			continue
		total_bytes += result
		baked += 1
	if baked == 0 or (mode == "smoke" and skipped != 0):
		_fail("no usable compiled geometry")
		return
	print("VOXEL_BAKE_COMPLETE|mode=%s|models=%d|skipped=%d|bytes=%d|elapsed_ms=%d" % [
		mode, baked, skipped, total_bytes, Time.get_ticks_msec() - started])
	quit(0)


func _bake(path: String, revision: String) -> int:
	var started := Time.get_ticks_msec()
	var prepared := VxPreparedGeometry.prepare(path)
	var model: VxModel = prepared["model"]
	if not model.errors.is_empty():
		print("VOXEL_BAKE_SKIP|%s|invalid recipe" % path)
		return -1
	var target := VxBakedGeometry.file_path(path)
	if not VxBakedGeometry.write_file(target, path, revision, prepared):
		print("VOXEL_BAKE_SKIP|%s|could not encode within bounds" % path)
		return -1
	var decoded := VxBakedGeometry.read_file(target, path, revision)
	if decoded.is_empty() or not _same_geometry(prepared, decoded, path, revision):
		DirAccess.remove_absolute(target)
		printerr("VOXEL_BAKE_MISMATCH|", path)
		return -1
	var file := FileAccess.open(target, FileAccess.READ)
	var size := file.get_length()
	file.close()
	print("VOXEL_BAKE|%s|cells=%d|bytes=%d|ms=%d" % [
		path, model.cell_count(), size, Time.get_ticks_msec() - started])
	return size


func _same_geometry(a: Dictionary, b: Dictionary, path: String, revision: String) -> bool:
	# Test full metadata and surface arrays, not only triangle/voxel counts.
	if VxBakedGeometry.pack(path, revision, a) != VxBakedGeometry.pack(path, revision, b):
		return false
	var am: VxModel = a["model"]
	var bm: VxModel = b["model"]
	for i in am.parts.size():
		if am.parts[i]["cells"].keys() != bm.parts[i]["cells"].keys():
			return false  # deterministic damage sequence must keep insertion order
	return true


func _fail(message: String) -> void:
	printerr("VOXEL_BAKE_FAILED: ", message)
	quit(1)
