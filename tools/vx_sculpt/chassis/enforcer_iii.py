"""Enforcer III ENF-6H, sculpted from the TRO 3058 and Muse line art.

Read off the art (~40 cells tall):
  a head that is a tall helmet with a dark visor split by bars and a crest
  up its top; big boxy shoulder blocks either side of it over a chest (24-
  32) with an ER medium laser ball turret in its middle front; the right
  forearm carries the Ultra AC/20, a fat barrel with a wide bore held
  level; the left arm a slim forearm with a hand; long legs, angular
  thighs, round knees, wedge shins and wide three-toed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "enforcer_iii_enf6h"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/enforcer_iii/EnforcerIII.jpg",
              "/mnt/project-files/voxel/references/enforcer_iii/Enforcer_III_Muse.jpg"]
SIGNATURE = ("tall crested helmet with a barred visor between big boxy shoulder blocks, a ball laser turret mid "
             "chest, a fat Ultra AC/20 barrel along the right forearm, slim left arm with a hand, three-toed feet")
FEATURES = [
    "tall helmet head with a dark visor split by bars and a crest on top",
    "big boxy shoulder blocks either side of the head",
    "ER medium laser ball turret in the middle front of the chest",
    "right forearm carries the Ultra AC/20: a fat barrel with a wide bore held level",
    "left arm a slim forearm with a hand",
    "long legs: angular thighs, round knees, wedge shins, wide three-toed feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ct_gun", "lt_gun", "rt_gun", "ra_guns"]

LX = -4


def body():
    ct = [yloft("armor", [(17, 0, 2.6, 2.8, 2.8, 0.8), (21, 0, 2.8, 3, 3, 0.9)]),                    # pelvis
          yloft("armor", [(21, 0, 2.4, 3, 2.8, 0.8), (24, 0, 3, 3.4, 3.2, 1.0), (32, 0, 3.2, 3.6, 3.4, 1.0)]),
          xdrum(-5, 5, 19, 0, 1.6, "joint")]
    hd = [yloft("armor", [(31, 0, 2, 3.2, 2.4, 0.7), (36, 0, 2.4, 3.4, 2.6, 0.9), (38, 0, 1.8, 2.8, 2.2, 0.7)]),
          box([-1, 38, -3], [0, 39, 1], "plate"),                                                     # crest
          box([-2, 34, -4], [1, 36, -4], "glow")]
    for x in (-1, 0):
        hd.append(box([x, 34, -4], [x, 36, -4], "frame"))                                            # visor bars
    tur = [loft("z", [(-4, disc(0, 27, 1.6)), (-3, disc(0, 27, 1.8))], "joint")]
    tg, tm = tube(0, 27, -4, -6, 0.8)
    lt = [yloft("armor", [(23, -3.8, 1.6, 3, 2.8, 0.5), (29, -4.2, 2, 3.2, 3, 0.6)]),
          box([-8, 29, -3], [-4, 33, 2], "armor")]                                                   # shoulder block
    lg = [box([-4, 30, -5], [-3, 31, -4], "frame"), erase([-4, 30, -5], [-4, 30, -5])]              # ER ML
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 34, 0)),
            part("ct_gun", "CT", tur + tg, parent="ct", pivot=(0, 27, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 29, 0)),
            part("lt_gun", "LT", lg, parent="lt", pivot=(-3.5, 30.5, -4))], \
        {"CT": tm, "LT": [-3.5, 30.5, -5.0], "RT": [3.5, 30.5, -5.0]}


def leg():
    thigh = [yloft("armor", [(13, LX, 2.2, 2.8, 2.6, 0.6), (19, LX, 2.4, 3, 2.8, 0.7)])]
    shin = [yloft("armor", [(3, LX, 1.8, 2.4, 2.2, 0.5), (11, LX, 2.2, 3, 2.6, 0.6), (13, LX, 2, 2.6, 2.4, 0.5)]),
            xdrum(-6.5, -5, 13, 0, 1.6, "joint")]                                                    # knee
    foot = [yloft("armor", [(0, LX, 3, 6, 3, 0.8), (2, LX, 2, 3.6, 2.2, 0.5)]),
            erase([-5, 0, -7], [-5, 1, -3]), erase([-3, 0, -7], [-3, 1, -3])]                        # three toes
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    la = [part("la", "LA", [xdrum(-10, -8, 31, 0, 1.6, "joint")], parent="lt", pivot=(-9, 31, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("frame", [(25, -10, 1.2, 1.4, 1.4, 0.3), (31, -10, 1.3, 1.5, 1.5, 0.3)])],
               parent="la", pivot=(-10, 30, 0)),
          part("la_fore", "LA", [zloft("armor", [(-5, -10, 23.5, 1.4, 1.6, 0.4), (1, -10, 23.5, 1.4, 1.6, 0.4)])]
               + [box([x, 22, -7], [x, 24, -6], "joint") for x in (-11, -10, -9)],
               parent="la_upper", pivot=(-10, 24, 0))]
    rfore = [zloft("armor", [(-4, 9.5, 23.5, 2, 2.2, 0.6), (2, 9.5, 23.5, 2, 2.2, 0.6)])]
    g, m = tube(10, 23, -2, -11, 1.9)                                                               # Ultra AC/20
    g.insert(1, loft("z", [(-11, ring(10, 23, 2.4)), (-9, ring(10, 23, 2.4))], "frame"))
    g.append(erase([9, 22, -11], [10, 23, -10]))                                                    # wide bore
    ra = [part("ra", "RA", [xdrum(7, 9, 31, 0, 1.6, "joint")], parent="rt", pivot=(8, 31, 0), joint="shoulder"),
          part("ra_upper", "RA", [yloft("frame", [(25, 9.5, 1.2, 1.4, 1.4, 0.3), (31, 9, 1.3, 1.5, 1.5, 0.3)])],
               parent="ra", pivot=(9.5, 30, 0)),
          part("ra_fore", "RA", rfore, parent="ra_upper", pivot=(9.5, 24, 0)),
          part("ra_guns", "RA", g, parent="ra_fore", pivot=(10, 23, -5))]
    return la + ra, m


def parts(sheet):
    bd, mz = body()
    bd += [mirrored(p) for p in bd[3:]]
    ar, m = arms()
    mz["RA"] = m
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], mz
