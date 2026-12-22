class_name LancePick
extends RefCounted
## Which ready 'Mechs fight the next contract: up to a lance, in roster
## order, leaving out those the player holds back.

const LANCE := 4


static func chosen(c: Campaign) -> Array[CampaignMech]:
	var out: Array[CampaignMech] = []
	for m in c.ready_mechs():
		if not m.benched and out.size() < LANCE:
			out.append(m)
	return out


## Holds `m` back. The other spare 'Mechs stay out too, so the free place
## is only filled when the player picks someone.
static func hold_back(c: Campaign, m: CampaignMech) -> String:
	var lance := chosen(c)
	if not lance.has(m):
		return "That 'Mech isn't in the lance."
	for spare in c.ready_mechs():
		if not lance.has(spare):
			spare.benched = true
	m.benched = true
	return ""


static func deploy(c: Campaign, m: CampaignMech) -> String:
	if not c.ready_mechs().has(m):
		return "That 'Mech isn't ready to fight."
	if chosen(c).size() >= LANCE:
		return "The lance is full. Hold a 'Mech back first."
	m.benched = false
	return ""


## Battle Value of the chosen lance with its MechWarriors' real skills.
static func bv(c: Campaign, db: UnitDb) -> int:
	var fb := ForceBuilder.new(db, ForceBuilder.BUDGETS.back())
	var lance := chosen(c)
	for m in lance:
		fb.add(0, m.design)
	var n := fb.bv(0)  # networks and homing ammo, at the builder's default skill
	for m in lance:
		var def := db.get_def(m.design)
		var p := c.pilot(m.pilot_id)
		if def != null and p != null:
			n += BvSkill.adjusted(BattleValue.of(def), p.gunnery, p.piloting) - fb.unit_bv(0, def)
	return n
