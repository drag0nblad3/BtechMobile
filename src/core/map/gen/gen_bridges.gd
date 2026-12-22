class_name GenBridges
extends RefCounted
## Turns each patch of water that roads cross into one bridge. The deck sits
## level with the highest road bank, but never more than 2 levels above the
## lowest one (so both ends can be walked onto) and never below the water.


static func apply(g: GenGrid, t: MapTheme) -> void:
	for span: Array in g.patches(g.bridged.keys()):
		var surface := g.level[span[0]]
		var banks: Array[int] = []
		for i: int in span:
			surface = maxi(surface, g.level[i])
			for n in g.neighbors(i):
				if g.token[n] == GenGrid.PAVED:
					banks.append(g.level[n])
		var deck := surface
		if not banks.is_empty():
			deck = maxi(surface, mini(banks.max(), banks.min() + GenElevation.MAX_STEP))
		span.sort()
		g.bridges.append({"hexes": span, "type": t.bridge_type, "level": deck})
