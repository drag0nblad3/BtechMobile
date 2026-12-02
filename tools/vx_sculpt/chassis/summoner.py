"""Summoner (Thor) Prime, sculpted from the Clan Command Star plastic
miniature and the Thor Prime painting.

Read off the mini (feet to drum top ~1340 px ~ 46 cells, 29 px per cell):
  a tall torso (24-40) wide at the shoulders and narrowing to the waist,
  a triangular cockpit window high on its front plate and a grille under
  it; a round LRM drum lying on the left shoulder (40-46) with its tube
  face forward; a small sensor box on the right shoulder; a ribbed pelvis
  (19-24) on hip drums; both arms hang from round shoulders and bend at the
  elbow, the right forearm a hexagonal ER PPC housing, the left an LB-X
  barrel, both held forward at the waist; legs with big knee guards and
  heavy calves on long boxy feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, xdrum, yloft, zloft  # noqa: F401

UNIT = "summoner"
VOXEL_SIZE = 0.056
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/summoner/Clan_Command_Star_-_Summoner.jpg",
              "/mnt/project-files/voxel/references/summoner/Thor_Prime.jpg"]
SIGNATURE = "tall tapering torso with a round LRM drum on the left shoulder; PPC and LB-X forearms held forward"
FEATURES = [
    "tall torso wide at the shoulders, narrowing to the waist",
    "triangular cockpit window high on the front plate, grille under it",
    "round LRM drum lying on the left shoulder, tube face forward",
    "small sensor box on the right shoulder",
    "ribbed pelvis on hip drums",
    "arms bent at the elbow: hexagonal ER PPC right forearm, LB-X barrel left, held forward at the waist",
    "big knee guards, heavy calves, long boxy feet",
]
PROPORTIONS = {"legs": 0.46}
ASSEMBLIES = ["hd", "lt_rack", "la_guns", "ra_guns"]

LX = -6
TORSO = [(24, 4, 4, 4, 1.2), (28, 6, 5.5, 5, 1.4), (36, 7.5, 6, 5.5, 1.6), (40, 7, 5, 5, 1.4)]


def body(sheet):
    ct = [yloft("armor", [(y, 0, hw, f, r, c) for y, hw, f, r, c in TORSO]),
          yloft("armor", [(18, 0, 3.5, 3.5, 3, 1.0), (22, 0, 4.5, 4, 3.5, 1.2), (24, 0, 3.5, 3.5, 3, 1.0)]),   # pelvis
          xdrum(-7, 7, 21, 0, 2.0, "joint")]                                       # hip drums
    for y in (19, 21):
        ct.append(box([-2, y, -4], [1, y, -4], "recess"))                         # pelvis ribs
    for y in (28, 30):
        ct.append(box([-3, y, -6], [2, y, -6], "recess"))                         # grille
    hd = [zloft("armor", [(-7, 0, 35, 2.8, 2.6, 0.9), (-5, 0, 35, 2.8, 2.6, 0.9)]),
          box([-1, 36, -8], [0, 36, -8], "glow"), box([-2, 35, -8], [1, 35, -8], "glow"),
          box([-2, 34, -8], [1, 34, -8], "recess")]
    side = [(y, (hw + 3.5) / 2, (hw - 3.5) / 2, f, r, min(c, (hw - 3.5) / 2)) for y, hw, f, r, c in TORSO[1:]]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    rt = [yloft("armor", [(y, cx, hw, f, r, c) for y, cx, hw, f, r, c in side]),
          box([2, 41, -3], [5, 42, 1], "armor"), box([3, 42, -4], [4, 42, -4], "glow")]   # sensor box
    rack = [loft("z", [(-8, ring(-5, 44, 3)), (3, ring(-5, 44, 3))], "armor"),
            loft("z", [(-8, ring(-5, 44, 3.4)), (-7, ring(-5, 44, 3.4))], "frame"),
            box([-7, 40, -3], [-4, 41, 2], "frame")]                                 # drum mount
    for x, y in ((-7, 42), (-5, 42), (-7, 44), (-5, 44), (-6, 46), (-4, 43), (-6, 43)):
        rack.append(erase([x, y, -8], [x, y, -8]))
    return [part("ct", "CT", ct, pivot=(0, 30, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 35, -6)),
            part("lt", "LT", lt, parent="ct", pivot=(-6, 32, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(6, 32, 0)),
            part("lt_rack", "LT", rack, parent="lt", pivot=(-5, 42, 0))], [-6.5, 42.5, -8.0]


def leg():
    thigh = [yloft("armor", [(13, LX, 2.4, 3, 3, 0.8), (21, LX, 2.0, 2.6, 2.6, 0.7)])]
    shin = [yloft("armor", [(3, LX, 2.2, 2.8, 3, 0.7), (8, LX, 2.8, 3.2, 4.2, 1.0), (13, LX, 2.6, 3, 3.5, 0.9)]),
            yloft("plate", [(11, LX, 2.4, 4.2, 0, 0.8), (15, LX, 2.4, 4.2, 0, 0.8)])]   # knee guard
    foot = [yloft("armor", [(0, LX, 3, 6.5, 3.5, 1.0), (2, LX, 2.8, 5.5, 3.2, 0.9), (3, LX, 2.2, 3.5, 2.6, 0.7)]),
            erase([-5, 0, -7], [-5, 1, -5])]                                          # toe split
    return [part("ll", "LL", thigh, pivot=(LX, 21, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 3, 0), joint="ankle")]


def arm(side, w):
    """One arm at x side*10; ER PPC gets the hex housing, autocannons a plain barrel."""
    x = 10 * side
    sh = [ball(x, 37, 0, 2.4, "joint")]
    upper = [loft("y", [(28, disc(x, 0, 1.6)), (35, disc(x, 0, 1.9))], "armor")]
    if "PPC" in w["name"]:
        fore = [zloft("armor", [(-9, x, 26.5, 2.6, 2.6, 1.3), (1, x, 26.5, 2.6, 2.6, 1.3)])]
        g, m = tube(x, 27, -7, -13, 1.1)
        g.insert(1, loft("z", [(-13, ring(x, 27, 1.7)), (-12, ring(x, 27, 1.7))], "gun"))   # before the bore
    else:
        fore = [zloft("armor", [(-6, x, 26.5, 2.1, 2.3, 0.8), (1, x, 26.5, 2.1, 2.3, 0.8)])]
        g, m = tube(x, 26, -4, -13, 1.1)
        g += [loft("z", [(-9, ring(x, 26, 1.6)), (-8, ring(x, 26, 1.6))], "frame")]
    n, N = ("l", "L") if side < 0 else ("r", "R")
    return [part(n + "a", N + "A", sh, parent=n + "t", pivot=(x, 37, 0), joint="shoulder"),
            part(n + "a_upper", N + "A", upper, parent=n + "a", pivot=(x, 35, 0)),
            part(n + "a_fore", N + "A", fore, parent=n + "a_upper", pivot=(x, 28, 0)),
            part(n + "a_guns", N + "A", g, parent=n + "a_fore", pivot=(x, 26.5, -7))], m


def parts(sheet):
    bd, lt_m = body(sheet)
    la, la_m = arm(-1, sheet["arms"]["LA"][0])
    ra, ra_m = arm(1, sheet["arms"]["RA"][0])
    ll = leg()
    return bd + la + ra + ll + [mirrored(p) for p in ll], {"LT": lt_m, "LA": la_m, "RA": ra_m}
