"""Hermit Crab HMC-13, sculpted from the Shimon Hula 2020 line art.

Read off the art (~33 cells tall):
  a hunched body (20-30) under a big rounded shell carapace, two long
  rounded housings along its top with a round hatch near each front corner,
  grilled vents down its sides; a dark cockpit window slit low in the
  front, a sensor chin pod under it; short arms hanging from under the
  front, each a gun box over a barrel with a scoop claw below; tall
  reverse-jointed legs set wide at the sides with round hip joints and big
  toed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hermit_crab_hmc13"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hermit_crab/Hermit_Crab_RGilClan_v10.png"]
SIGNATURE = ("hunched body under a big rounded shell with two long top housings, low cockpit window slit and chin "
             "pod, short gun-box arms with scoop claws under the front, tall wide-set reverse-jointed legs")
FEATURES = [
    "hunched body under a big rounded shell carapace",
    "two long rounded housings along the top, a round hatch near each front corner",
    "grilled vents down the sides",
    "dark cockpit window slit low in the front, a sensor chin pod under it",
    "short arms under the front: gun box over a barrel, scoop claw below",
    "tall reverse-jointed legs set wide at the sides, round hip joints",
    "big toed feet",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "la_guns", "ra_guns"]

LX = -9


def body():
    ct = [yloft("armor", [(20, 0, 3.6, 5, 3.6, 1.0), (23, 0, 5, 6.6, 4.4, 1.6), (27, 0, 5.4, 6.6, 4.6, 1.8),
                          (29, 0, 5, 5.6, 4.2, 1.6)]),                                                # shell
          xdrum(-6, 6, 19, 0, 1.6, "joint"),
          zloft("armor", [(-6, -0.5, 20, 1.4, 1.6, 0.5), (-2, -0.5, 20, 1.6, 1.8, 0.6)])]          # chin pod
    for x in (-2, 0):
        ct.append(box([x, 19, -6], [x, 20, -6], "recess"))                   # sensor ports
    hd = [box([-3, 23, -7], [2, 25, -5], "armor"), box([-2, 24, -7], [1, 24, -7], "glow")]      # window slit
    lt = [yloft("armor", [(21, -7, 2.4, 4.4, 3.6, 1.0), (28, -7, 2.6, 4.8, 4, 1.2)]),
          zloft("armor", [(-6, -4.5, 28.5, 1.4, 1.2, 0.5), (-4, -4.5, 29, 2.2, 1.6, 0.9), (4, -4.5, 29, 2.2, 1.6, 0.9),
                          (6, -4.5, 28.5, 1.6, 1.2, 0.5)]),                                         # top housing
          box([-6, 30, -4], [-4, 30, -3], "plate")]                                                # round hatch
    for y in (23, 25, 27):
        lt.append(box([-10, y, -2], [-10, y, 2], "recess"))                    # side vents
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 24, -6)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 26, 0))]


def leg():
    thigh = [yloft("armor", [(12, LX, 2.2, 2.8, 2.6, 0.8), (19, LX, 2.6, 3.2, 3, 0.9)]),
             xdrum(-12, -11, 18, 0, 1.6, "joint")]                                                 # round hip disc
    shin = [yloft("armor", [(7, LX, 1.8, 2.6, 2.2, 0.6), (12, LX, 2.2, 3, 2.6, 0.8)])]
    tarsus = [yloft("frame", [(3, LX, 1.2, 1.4, 1.4, 0.3), (7, LX, 1.4, 1.6, 1.6, 0.4)])]
    foot = [yloft("armor", [(0, LX, 2.6, 5.5, 3.4, 0.6), (2, LX, 2.2, 3.6, 2.6, 0.5), (3, LX, 1.6, 2, 1.8, 0.4)]),
            erase([-10, 0, -6], [-9, 1, -4])]                                                      # toes
    return [part("ll", "LL", thigh, pivot=(LX, 18, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 7, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [yloft("joint", [(17, -3.5, 1.2, 1.4, 1.4, 0.3), (23, -3.5, 1.4, 1.6, 1.6, 0.4)])]
    upper = [yloft("frame", [(14, -3.5, 1, 1.2, 1.2, 0.2), (18, -3.5, 1.2, 1.4, 1.4, 0.3)])]
    fore = [box([-5, 13, -9], [-2, 15, -2], "armor"), box([-5, 10, -9], [-2, 10, -3], "plate"),
            box([-5, 11, -9], [-2, 11, -9], "plate")]                                             # gun box, scoop
    g, m = tube(-3.5, 12, -4, -10, 1.12)                                       # ER medium laser
    return [part("la", "LA", sh, parent="lt", pivot=(-3.5, 20, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-3.5, 18, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-3.5, 14, -3)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-3.5, 12, -6))], m


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[2]))
    la, m = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LA": m, "RA": [-m[0], m[1], m[2]]})
