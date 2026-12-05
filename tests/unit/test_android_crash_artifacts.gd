extends TestCase
## Offline checks for correlation, retention and data-only reproduction.


func test_exit_identity_rejects_stale_or_unrelated_processes() -> void:
	var identity := {"pid": 42, "started_ms": 100}
	check(AndroidExitReport.matches(42, 150, identity, 200))
	check(not AndroidExitReport.matches(41, 150, identity, 200))
	check(not AndroidExitReport.matches(42, 99, identity, 200))
	check(not AndroidExitReport.matches(42, 201, identity, 200))
	check(not AndroidExitReport.matches(42, 150, {}, 200))


func test_interrupted_artifacts_survive_clean_restart() -> void:
	var path := "user://test_crash_artifacts_%d" % Time.get_ticks_usec()
	var j := DiagnosticJournal.new(path)
	j.start()
	j._write("current.repro", "test-repro")
	j.close(false)
	j.start("engine tail", {"summary": "native crash", "trace": "raw-trace"})
	check_eq(j.read("last-interrupted.repro"), "test-repro")
	check_eq(j.read("last-interrupted.trace"), "raw-trace")
	check(j.read("last-interrupted.txt").contains("native crash"))
	check_eq(j.read("current.repro"), "")
	j.close()
	j.start()
	check_eq(j.read("last-interrupted.repro"), "test-repro")
	check_eq(j.read("last-interrupted.trace"), "raw-trace")
	check_eq(j.read("previous.repro"), "")
	j.close()
	j.start()
	j.close(false)
	j.start()
	check_eq(j.read("last-interrupted.repro"), "")
	check_eq(j.read("last-interrupted.trace"), "")
	j.close()
	for file in DirAccess.get_files_at(path):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(path.path_join(file)))
	DirAccess.remove_absolute(ProjectSettings.globalize_path(path))


func test_reproduction_decode_bounds() -> void:
	var raw := JSON.stringify({"format": "BtechMobile-repro-v1", "seed": "-6618394599549869749"}).to_utf8_buffer()
	var payload := "BTECH-REPRO-V1:%d:%s" % [raw.size(), Marshalls.raw_to_base64(raw.compress(FileAccess.COMPRESSION_ZSTD))]
	check_eq(CrashReproduction.decode(payload).get("seed"), "-6618394599549869749")
	check(CrashReproduction.decode("BTECH-REPRO-V1:999999999:AAAA").is_empty())
	check(CrashReproduction.decode("not a package").is_empty())
