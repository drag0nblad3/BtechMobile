"""Behemoth BHN-6H (the Stone Rhino chassis), sculpted from the Clan Heavy
Star miniature and the 3055 Upgrade line art.

Read off the mini (~40 cells tall):
  a wide, rounded torso (20-32) of layered plates sloping down at the front,
  a square hatch on each side of the chest and vent slots low down; the
  cockpit a rounded nose low in the front middle; a raised housing on top
  carrying two long gun barrels (the torso autocannons) side by side; boxy
  shoulders into long PPC barrels on the forearms; thick legs with round
  knee discs on the outside and clawed feet with a heel.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "behemoth_bhn6h"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/behemoth/Clan_Heavy_Star_-_Behemoth.jpg",
              "/mnt/project-files/voxel/references/behemoth/3055U_Stone_Rhino.jpg"]
SIGNATURE = ("wide rounded plated torso with twin long gun barrels on a raised top housing, a rounded cockpit "
             "nose low in front, long PPC forearms, thick legs with knee discs")
FEATURES = [
    "wide, rounded torso of layered plates sloping down at the front",
    "square hatch on each side of the chest, vent slots low down",
    "rounded cockpit nose low in the front middle",
    "raised housing on top carrying two long gun barrels side by side",
    "boxy shoulders into long PPC barrels on the forearms",
    "thick legs with round knee discs on the outside",
    "clawed feet with a heel",
]
PROPORTIONS = {"legs": 0.44}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns", "ll_disc", "rl_disc"]

LX = -6


def body():
    ct = [yloft("armor", [(16, 0, 3, 3.5, 3.5, 1.0), (20, 0, 3.5, 4, 4, 1.2)]),                # pelvis
          yloft("armor", [(20, 0, 3.5, 4.5, 4.5, 1.2), (28, 0, 3.5, 5.5, 5, 1.4), (32, 0, 3, 4, 4.5, 1.2)]),
          xdrum(-8, 8, 17, 0, 1.8, "joint")]
    hd = [yloft("armor", [(22, 0, 2.6, 7, 0, 1.2), (27, 0, 2.6, 7.5, 0, 1.4), (30, 0, 2, 6, 0, 1.0)]),
          box([-2, 26, -8], [1, 27, -8], "glow")]
    side = [(21, 7, 3.4, 4.5, 4.5, 1.4), (24, 7.5, 3.8, 5.5, 5, 1.6), (30, 7.5, 3.8, 5.5, 5, 1.6), (32, 7, 3.2, 4, 4.5, 1.2)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side]),
          box([-10, 27, -6], [-8, 29, -6], "plate"), box([-9, 28, -6], [-9, 28, -6], "recess"),  # chest hatch
          box([-10, 22, -5], [-6, 22, -5], "recess")]                                          # vent slot
    house = [yloft("armor", [(32, -2.5, 2.5, 2, 6, 0.8), (37, -2.5, 2.5, 2.5, 6, 0.8), (38, -2.5, 2, 1.5, 5, 0.6)])]
    g, m = tube(-2, 36, 0, -14, 1.1)                                                           # autocannon barrel
    g.insert(1, loft("z", [(-3, ring(-2, 36, 1.6)), (-1, ring(-2, 36, 1.6))], "frame"))
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 26, -5)),
            part("lt", "LT", lt, parent="ct", pivot=(-7, 27, 0)),
            part("lt_house", "LT", house, parent="lt", pivot=(-2.5, 35, 2)),
            part("lt_gun", "LT", g, parent="lt_house", pivot=(-2, 36, -2))], m


def leg():
    thigh = [yloft("armor", [(11, LX, 2.6, 3.2, 3, 0.9), (17, LX, 3, 3.5, 3.2, 1.0)])]
    disc_ = [xdrum(-10.5, -9, 11, 0, 2.3, "joint")]
    shin = [yloft("armor", [(3, LX, 2.6, 3.4, 3, 0.9), (8, LX, 2.9, 3.8, 3.3, 1.0), (11, LX, 2.8, 3.6, 3.2, 1.0)]),
            box([-7, 6, -5], [-5, 9, -5], "plate")]
    foot = [yloft("armor", [(0, LX, 2.8, 3.5, 3.5, 0.9), (3, LX, 2.4, 2.8, 2.8, 0.7)]),
            box([-9, 0, -8], [-7, 1, -3], "armor"), box([-5, 0, -8], [-3, 1, -3], "armor"),
            box([-7, 0, 3], [-5, 1, 6], "armor")]                                               # claws, heel
    return [part("ll", "LL", thigh, pivot=(LX, 17, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_disc", "LL", disc_, parent="ll_shin", pivot=(-10, 11, 0)),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [yloft("armor", [(26, -12.5, 2.4, 3, 3, 0.9), (32, -12.5, 2.4, 3, 3, 0.9), (33, -12, 1.8, 2.4, 2.4, 0.6)]),
          xdrum(-11, -10, 29, 0, 1.8, "joint")]
    upper = [yloft("frame", [(21, -12.5, 1.5, 1.7, 1.7, 0.5), (26, -12.5, 1.5, 1.7, 1.7, 0.5)])]
    fore = [zloft("armor", [(-6, -12.5, 20.5, 2.2, 2.4, 0.8), (2, -12.5, 20.5, 2.2, 2.4, 0.8)])]
    g, m = tube(-12, 21, -4, -15, 1.1)                                                         # PPC barrel
    for z in (-9, -13):
        g.insert(1, loft("z", [(z, ring(-12, 21, 1.6)), (z + 1, ring(-12, 21, 1.6))], "frame"))
    return [part("la", "LA", sh, parent="lt", pivot=(-11, 29, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-12.5, 26, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-12.5, 21, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-12, 21, -6))], m


def parts(sheet):
    bd, tm = body()
    bd += [mirrored(p) for p in bd[2:]]
    la, am = arm()
    ll = leg()
    flip = lambda v: [-v[0], v[1], v[2]]  # noqa: E731
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": flip(tm), "LA": am, "RA": flip(am)})
