extends TestCase
## Rendering is covered by the live UI smoke; these are pure contract checks.


func test_weapon_tracer_families() -> void:
	check_eq(ShotFx.style("er_large_laser"), "laser")
	check_eq(ShotFx.style("medium_pulse_laser"), "laser")
	check_eq(ShotFx.style("er_ppc"), "ppc")
	check_eq(ShotFx.style("lrm_15"), "missile")
	check_eq(ShotFx.style("srm_6"), "missile")
	check_eq(ShotFx.style("gauss_rifle"), "ballistic")
	check_eq(ShotFx.style("flamer"), "flame")
	check(ShotFx.MAX_ACTIVE <= 32, "short-lived effects are bounded")
	check(ShotFx.PROJECTILE_TIME < 0.5, "projectiles are visual feedback")


func test_miss_variation_is_stable() -> void:
	var a := ShotFx.miss_offset(3, 11, "lrm_10")
	var b := ShotFx.miss_offset(3, 11, "lrm_10")
	var c := ShotFx.miss_offset(4, 11, "lrm_10")
	check_eq(a, b, "same event produces same miss offset")
	check(a != c, "different attacks have different visual offsets")
	check(a.length() > 0.35 and a.length() < 1.1, "miss stays near target")


func test_blast_profiles_are_lightweight() -> void:
	check(VxBlast.KINDS.has("miss"), "miss has a compact dust puff")
	check(VxBlast.KINDS.has("fall"), "fall has ground dust")
	check(int(VxBlast.KINDS["miss"]["smoke"]) + int(VxBlast.KINDS["miss"]["debris"]) < 20,
		"miss effects remain small on mobile")


func test_drawn_rounds_match_the_weapon_family() -> void:
	check_eq(ShotFx.rounds("lrm_15"), 5)
	check_eq(ShotFx.rounds("srm_6"), 2)
	check_eq(ShotFx.rounds("ac_10"), 3)
	check_eq(ShotFx.rounds("gauss_rifle"), 1)
	check_eq(ShotFx.rounds("arrow_iv"), 1)


## The Mobile renderer ignores GeometryInstance3D.transparency, so any effect
## that fades must do it through its material or its size.
func test_effects_do_not_rely_on_instance_transparency() -> void:
	for path: String in ["res://src/view/battle/shot_fx.gd", "res://src/view/units/jump_jet_fx.gd"]:
		var code := FileAccess.get_file_as_string(path)
		check(not code.contains(").transparency") and not code.contains("\"transparency\""), path)


func test_big_blasts_add_light_and_ring() -> void:
	var holder := Node3D.new()
	var big := VxBlast.spawn(holder, Vector3.ZERO, "mech", 7)
	check(big.has_node("Glare") and big.has_node("Shock"), "a kill lights up the hex")
	var small := VxBlast.spawn(holder, Vector3.ZERO, "impact", 7)
	check_eq(small.get_child_count(), 0, "ordinary hits stay one draw call")
	holder.free()
