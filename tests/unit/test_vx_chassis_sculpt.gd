extends TestCase
## Hand-sculpted chassis (tools/vx_sculpt/chassis/<id>.py): each recipe says
## what its references show and loads joined, with an open bore per weapon
## location.

const SCULPTED := ["war_dog", "naginata", "hellstar", "fire_falcon", "grand_crusader", "o_bakemono", "bombardier", "patriot", "osiris", "komodo", "hunchback", "urbanmech", "king_crab", "summoner", "wolf_trap", "albatross", "alfar", "apollo", "arctic_wolf", "argus", "avatar", "bandersnatch", "bane", "battle_cobra", "battle_hawk", "behemoth", "black_lanner", "blade", "bombard", "brigand", "cerberus", "cestus", "champion", "cobra", "cossack", "cougar", "cronus", "daedalus", "daikyu", "daimyo", "dart", "dragon_fire", "dragoon", "duan_gung", "eagle", "ebon_jaguar", "eisenfaust", "enfield", "enforcer_iii", "eris", "excalibur", "exhumer", "falcon", "falcon_hawk", "falconer", "fireball", "galahad", "gallowglas", "garm", "gladiator", "glass_spider", "grand_dragon", "gravedigger", "griffin_iic", "grim_reaper", "gunsmith", "ha_otoko", "hammerhands", "hatamoto_hi", "hatamoto_kaze", "hatamoto_ku", "hatamoto_mizo", "hellspawn", "hercules", "hermes", "hermes_iii", "hermit_crab", "highlander_iic", "hollander", "hornet", "hound", "huntsman", "hussar", "imp", "initiate"]


func test_hand_sculpts_list_features_and_load_joined() -> void:
	for id: String in SCULPTED:
		var raw: Dictionary = VxRecipeStore.read("res://data/voxels/%s_shape.json" % id)
		check_eq(raw.get("sculpt_revision", ""), "chassis-sculpt-20261130", id + " revision")
		check(raw.get("features", []).size() >= 4, id + " lists what its references show")
		var m := VxModel.load_file("res://data/voxels/%s_shape.json" % id)
		check(m.errors.is_empty(), "%s loads: %s" % [id, m.errors])
		check_eq(int(m.quality_report.get("floating_islands", -1)), 0, id + " no loose pieces")
		for w: Dictionary in raw.get("weapons", []):
			for code: String in w.get("locs", []):
				check(raw.get("muzzles", {}).has(code), "%s muzzle at %s" % [id, code])
