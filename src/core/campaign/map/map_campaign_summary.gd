class_name MapCampaignSummary
extends RefCounted
## The closing tally of a map campaign: battles, kills and what it cost.


static func text(mc: MapCampaign) -> String:
	var score := [0, 0, 0]  # won, lost, drawn
	for r in mc.reports:
		score[int(r["winner"]) if int(r["winner"]) >= 0 else 2] += 1
	var kills := 0
	var dead: Array[String] = []
	var ace: CampaignPilot = null
	for p in mc.player.pilots:
		kills += p.kills
		if p.dead:
			dead.append(p.name)
		if p.kills > 0 and (ace == null or p.kills > ace.kills):
			ace = p
	var lost := mc.player.mechs.filter(func(m: CampaignMech) -> bool: return m.written_off).size()
	var out := "Battles: %d won, %d lost, %d drawn. Enemy 'Mechs brought down: %d. 'Mechs lost for good: %d." % [
			score[0], score[1], score[2], kills, lost]
	if ace != null:
		out += "\nTop MechWarrior: %s, %d kill%s." % [ace.name, ace.kills, "" if ace.kills == 1 else "s"]
	if not dead.is_empty():
		out += "\nKilled in action: %s." % ", ".join(dead)
	return out
