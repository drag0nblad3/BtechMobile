"""Albatross ALB-4Ur, sculpted from the 3055 Upgrade line art and the MUL
drawing.

Read off the art (~48 cells tall):
  a broad torso (26-42) with a long armoured keel down its front from the
  cockpit to the pelvis, the cockpit windows at the top of the keel; a big
  LRM 15 box on top of the right shoulder; a long light PPC barrel over the
  left shoulder; the right arm a squat round pod with the pulse laser lens
  and two small barrels under it; the left arm a long LB-X barrel with a
  ribbed elbow; a grille block on the pelvis front; heavy thighs, shins
  that taper to the ankle, and big hoof feet with toes.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "albatross_alb4ur"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/albatross/3055u_Albatross.jpg",
              "/mnt/project-files/voxel/references/albatross/AlbatrossMUL.png"]
SIGNATURE = "broad assault with a long keel down its chest, an LRM box on its right shoulder and a PPC barrel over its left"
FEATURES = [
    "broad torso with a long armoured keel down the front, cockpit windows at its top",
    "big LRM 15 box on top of the right shoulder",
    "long light PPC barrel over the left shoulder",
    "right arm: squat round pod with the pulse laser lens, two small barrels under it",
    "left arm: long LB-X barrel with a ribbed elbow",
    "grille block on the pelvis front",
    "heavy thighs, shins tapering to the ankle, big hoof feet with toes",
]
PROPORTIONS = {"legs": 0.46}
ASSEMBLIES = ["hd", "rt_rack", "lt_gun", "la_guns", "ra_guns", "ct_grille"]

LX = -5.5


def body():
    ct = [yloft("armor", [(21, 0, 3.5, 3.5, 3, 1.0), (26, 0, 4.5, 4, 3.5, 1.2)]),          # pelvis
          yloft("armor", [(26, 0, 3.5, 3.5, 3.5, 1.0), (31, 0, 4, 4.5, 4, 1.2), (39, 0, 4, 4.5, 4.5, 1.2),
                          (40, 0, 3.5, 3.8, 4, 1.0)]),
          xdrum(-7, 7, 23, 0, 2, "joint")]
    keel = [(26, 0, 1.2, 4.5, 0, 0.5), (33, 0, 2, 6.5, 0, 0.8), (38, 0, 2.8, 7, 0, 1.0), (41, 0, 2.6, 6, 0, 1.0)]
    hd = [yloft("armor", keel[2:]), box([-2, 39, -7], [1, 39, -7], "glow"), box([-2, 40, -6], [1, 40, -6], "recess")]
    ct.append(yloft("armor", keel[:2] + [(37, 0, 2.6, 6.9, 0, 1.0)]))
    grille = [box([-2, 21, -5], [1, 25, -4], "armor")]
    for x in (-2, 0):
        grille.append(box([x, 22, -5], [x, 24, -5], "recess"))
    side = [(29, 5.5, 2, 3.6, 3.2, 0.8), (39, 6, 2.4, 4, 3.6, 0.9), (40, 5.8, 2.2, 3.4, 3.2, 0.7)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    rt = [yloft("armor", [(y, cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    rack, rm = tube_box(4, 41, -4, 3, 3, 5, "armor")
    rack.append(box([5, 40, -3], [9, 40, 0], "frame"))
    gun, gm = tube(-6, 42, 2, -14, 1.1)
    gun += [box([-8, 40, -1], [-4, 42, 4], "armor"),
            loft("z", [(-4, ring(-6, 42, 1.6)), (-2, ring(-6, 42, 1.6))], "frame")]
    return [part("ct", "CT", ct, pivot=(0, 32, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 39, -4)),
            part("ct_grille", "CT", grille, parent="ct", pivot=(0, 23, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-7, 34, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(7, 34, 0)),
            part("rt_rack", "RT", rack, parent="rt", pivot=(7, 42, -2)),
            part("lt_gun", "LT", gun, parent="lt", pivot=(-6, 41, 0))], {"RT": rm, "LT": gm}


def leg():
    thigh = [yloft("armor", [(13, LX, 2.8, 3.4, 3.2, 1.0), (22, LX, 3.2, 4, 3.5, 1.2)])]
    shin = [yloft("armor", [(4, LX, 2.2, 2.6, 2.6, 0.7), (9, LX, 2.8, 3.6, 3.2, 0.9), (13, LX, 3.4, 4.4, 3.6, 1.2)]),
            box([-7, 11, -5], [-5, 14, -5], "plate")]
    foot = [yloft("armor", [(0, LX, 3.6, 6.5, 4, 1.2), (2, LX, 3.4, 5.8, 3.8, 1.2), (4, LX, 2.6, 3.6, 3, 0.8)]),
            erase([-6, 0, -7], [-6, 1, -5]), erase([-4, 0, -7], [-4, 0, -5]), erase([-8, 0, -7], [-8, 0, -5])]
    return [part("ll", "LL", thigh, pivot=(LX, 22, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 4, 0), joint="ankle")]


def arms():
    la = [ball(-9.5, 37, 0, 2.6, "joint")]
    lup = [loft("y", [(30, disc(-10.5, 0, 2)), (36, disc(-10.5, 0, 2.2))], "armor")]
    lfore = [zloft("armor", [(-5, -10.5, 29, 2.6, 2.6, 0.9), (2, -10.5, 29, 2.4, 2.4, 0.9)])]
    for z in (-1, 1):
        lfore.append(box([-13, 28, z], [-13, 30, z], "recess"))           # ribbed elbow
    lg, lm = tube(-11, 29, -4, -17, 1.6)
    lg.insert(1, loft("z", [(-17, ring(-11, 29, 2.1)), (-14, ring(-11, 29, 2.1))], "gun"))
    ra = [ball(9.5, 37, 0, 2.6, "joint")]
    rup = [loft("y", [(31, disc(10.5, 0, 2)), (36, disc(10.5, 0, 2.2))], "armor")]
    pod = [loft("z", [(-7, ring(10.5, 30, 3.6)), (3, ring(10.5, 30, 3.6))], "armor")]
    rg, rm = tube(11, 30, -7, -9, 1.6)
    for x in (10, 13):
        g, _ = tube(x, 26, -4, -8, 0.8)
        rg += g + [box([x, 26, -4], [x, 27, -3], "armor")]
    return [part("la", "LA", la, parent="lt", pivot=(-9.5, 37, 0), joint="shoulder"),
            part("la_upper", "LA", lup, parent="la", pivot=(-10.5, 37, 0)),
            part("la_fore", "LA", lfore, parent="la_upper", pivot=(-10.5, 30, 0)),
            part("la_guns", "LA", lg, parent="la_fore", pivot=(-12, 29, -4)),
            part("ra", "RA", ra, parent="rt", pivot=(9.5, 37, 0), joint="shoulder"),
            part("ra_upper", "RA", rup, parent="ra", pivot=(10.5, 37, 0)),
            part("ra_fore", "RA", pod, parent="ra_upper", pivot=(10.5, 31, 0)),
            part("ra_guns", "RA", rg, parent="ra_fore", pivot=(12, 30, -6))], {"LA": lm, "RA": rm}


def parts(sheet):
    bd, mz = body()
    ar, am = arms()
    mz.update(am)
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], mz
