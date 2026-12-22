class_name BuildingFire
extends RefCounted
## Shooting a building hex instead of a 'Mech (book p. 135), or woods with
## a flamer to set them alight (WoodsFire). Buildings
## can't dodge (-4), shots from the next hex always hit, and cluster
## weapons hit with every missile. Damage goes to `BuildingDamage`.
## TODO(rules): no secondary-target cost; a 'Mech inside is not hurt by
## these shots until the building comes down.


## [{index, weapon, to_hit}] for every weapon against the building at `c`.
static func options(state: GameState, attacker: Unit, c: Vector2i) -> Array[Dictionary]:
	var out: Array[Dictionary] = []
	for i in attacker.weapons.size():
		out.append({"index": i, "weapon": attacker.weapons[i],
				"to_hit": to_hit(state, attacker, attacker.weapons[i], c)})
	return out


static func to_hit(state: GameState, attacker: Unit, w: MountedWeapon, c: Vector2i) -> ToHit:
	var th := ToHit.new()
	var tile := state.map.get_tile(c)
	var woods := tile != null and Bridges.structure(tile) == null
	if woods and WoodsFire.problem(tile, w) != "":
		th.impossible = WoodsFire.problem(tile, w)
		return th
	if tile == null:
		th.impossible = "No building there"
		return th
	if w.def.ams or w.def.artillery or w.def.beacon or not attacker.can_fire(w) or w.mode == PpcCapacitor.CHARGE:
		th.impossible = "%s can't fire at a building" % w.def.name
		return th
	if attacker.flat_out:
		th.impossible = SpeedDemon.NO_ATTACK
		return th
	if attacker.carry_arm >= 0 and w.loc == attacker.carry_arm:
		th.impossible = "%s is in the arm carrying the objective" % w.def.name
		return th
	if WaterCombat.submerged(state.map, attacker, w.loc):
		th.impossible = "Shots can't cross the water line"
		return th
	if ProneFire.blocked(attacker, w) != "":
		th.impossible = ProneFire.blocked(attacker, w)
		return th
	var arc_id := FiringArc.fire_arc(attacker.coord, FiringArc.weapon_facing(attacker, w.loc), c)
	if not FiringArc.weapon_covers(w.loc, ArmFlip.rear(attacker, w), arc_id, attacker.def.quad):
		th.impossible = "The building is in your %s arc; %s can't point there" % [FiringArc.NAMES[arc_id], w.label()]
		return th
	var los := LineOfSight.check_hex(state.map, attacker, c, _top(tile, woods))
	if los["blocked"]:
		th.impossible = "No line of sight (%s)" % los["reason"]
		return th
	var dist := Hex.distance(attacker.coord, c)
	var p := Atm.profile(w)  # ATM and MML munitions change the numbers
	var br := p.bracket(dist)
	if br == WeaponDef.Bracket.OUT:
		th.impossible = "Out of range (%d hexes, max %d)" % [dist, p.long_range]
		return th
	th.add("Gunnery", attacker.pilot.gunnery, "Your MechWarrior's gunnery skill is the base number.")
	ToHitCalc.add_attacker_movement(th, attacker)
	LowVisibility.add(th, state, attacker)
	if br == WeaponDef.Bracket.MEDIUM:
		th.add("medium range", 2, "%d hexes is medium range for %s." % [dist, w.def.name])
	elif br == WeaponDef.Bracket.LONG:
		th.add("long range", 4, "%d hexes is long range for %s." % [dist, w.def.name])
	if p.min_range > 0 and dist <= p.min_range:
		th.add("minimum range", p.min_range - dist + 1, "Inside %s's minimum range." % w.def.name)
	var own := w.def.to_hit_at(br) + WeaponModes.to_hit_mod(w)
	if own != 0:
		th.add(w.def.name, own, "%s is %s accurate than a standard weapon: %+d to hit." % [
				w.def.name, "more" if own < 0 else "less", own])
	NarcPods.add_haywire(th, state, attacker)
	ToHitCalc.add_attacker_conditions(th, attacker, los)
	if Location.is_arm_of(attacker.def, w.loc):
		ToHitCalc.add_arm_actuators(th, attacker, w.loc)
	TargetingComputer.add(th, attacker, w)
	if woods:
		WoodsFire.add_mods(th)
		return th
	th.add("building", -4, "A building can't move or dodge: -4.")
	if dist <= 1:
		th.auto_hit = "Building next to you"
	return th


## Fires one declared shot at a building.
static func resolve(state: GameState, dice: Dice, emit: Callable, attacker: Unit,
		w: MountedWeapon, c: Vector2i, th: ToHit) -> void:
	var tile := state.map.get_tile(c)
	var data := {"attacker_id": attacker.id, "target_id": -1, "target_hex": c, "weapon": w.def.name,
			"weapon_id": w.def.id, "roll": 0, "need": th.target(), "hit": false, "mods": th.mods, "missiles": 0,
			"target_noun": WoodsFire.noun(tile)}
	var shots := WeaponFire.take_shots(attacker, w)
	if shots == 0:
		data["no_ammo"] = true
		emit.call(GameEvent.WEAPON_FIRED, data)
		return
	w.fired = true
	attacker.heat_generated += w.def.heat * shots
	var extra := PpcCapacitor.discharge(attacker, w)
	data["roll"] = dice.roll_2d6()
	if RotaryAc.check_jam(w, shots, data["roll"]):
		data["jammed"] = true
	data["hit"] = data["roll"] >= th.target() and tile != null
	if data["hit"] and Bridges.structure(tile) == null:  # woods: only the heat counts
		emit.call(GameEvent.WEAPON_FIRED, data)
		Fire.add_heat(state, c, w.def.heat_points)
		return
	var p := Atm.profile(w)
	var dmg := p.damage_at(Hex.distance(attacker.coord, c)) * shots + extra  # every shot or pellet finds a building
	if data["hit"] and p.is_cluster():
		data["missiles"] = p.missiles  # every missile finds a building
		dmg = p.missiles * p.damage
	emit.call(GameEvent.WEAPON_FIRED, data)
	if not data["hit"]:
		return
	emit.call(GameEvent.BUILDING, {"kind": "shot", "coord": c, "name": Bridges.label(Bridges.structure(tile)),
			"damage": dmg, "unit_id": attacker.id})
	BuildingDamage.add(state, attacker.id, c, dmg)
	if w.def.heat_damage:
		Fire.add_heat(state, c, w.def.heat_points)


## Level of the top of what is being shot: woods, a building or a bridge deck.
static func _top(tile: MapTile, woods: bool) -> int:
	if woods:
		return tile.level + 1
	return tile.level + tile.building.height if tile.building != null else tile.bridge.level + 1
