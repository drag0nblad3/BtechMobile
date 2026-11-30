"""Garm GRM-01A, sculpted from the 3060 line art.

Read off the art (~42 cells tall):
  a tall narrow chest (25-36) with a column of missile ports down its left
  front (the LRM 10); two big round drums on the shoulders, the right one
  open at the front in the big bore of the LB 5-X, the left one a closed
  launcher drum; a slim waist; long thin segmented arms with clawed hands;
  long legs with tall plated shins and long pointed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "garm_grm01a"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/garm/Garm.jpg"]
SIGNATURE = ("tall narrow chest with a column of missile ports, big round shoulder drums (one an open "
             "autocannon bore), long thin arms with hands, long plated shins on pointed feet")
FEATURES = [
    "tall narrow chest",
    "column of LRM ports down the left front of the chest",
    "big round drum on each shoulder; the right one is the LB 5-X with a big front bore",
    "slim waist",
    "long thin segmented arms with clawed hands",
    "long legs with tall plated shins and long pointed feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun"]

LX = -3


def body():
    ct = [yloft("armor", [(19, 0, 2.2, 2.4, 2.4, 0.7), (22, 0, 2.4, 2.6, 2.6, 0.8)]),                  # pelvis
          yloft("frame", [(22, 0, 1.6, 2, 2, 0.5), (25, 0, 1.8, 2.2, 2.2, 0.5)]),                  # waist
          yloft("armor", [(25, 0, 2.6, 3.4, 3, 1.0), (31, 0, 3, 4, 3.4, 1.2), (36, 0, 2.8, 3.6, 3.2, 1.0)]),
          xdrum(-4, 4, 21, 0, 1.4, "joint")]
    hd = [yloft("armor", [(33, 0, 1.4, 4.6, 0, 0.4), (36, 0, 1.6, 4.4, 0, 0.5), (37, 0, 1.2, 3.8, 0, 0.3)]),
          box([-1, 35, -5], [0, 35, -5], "glow")]
    lt = [yloft("armor", [(26, -3.8, 1.4, 3, 2.8, 0.6), (35, -3.8, 1.6, 3.4, 3, 0.7)])]
    lg = [box([-5, 26, -5], [-2, 33, -3], "plate")]
    for y in (27, 29, 31):
        for x in (-4, -3):
            lg.append(erase([x, y, -5], [x, y, -5]))                         # LRM ports
    lm = [-3.5, 29.5, -5.0]
    drum = [loft("z", [(-5, ring(-7.5, 34, 3)), (-4, ring(-7.5, 34, 3.6)), (3, ring(-7.5, 34, 3.6)),
                       (4, ring(-7.5, 34, 3))], "armor"),
            erase([-8, 33, -5], [-6, 35, -5])]                                                 # shoulder drum
    rg, rm = tube(6.5, 34, -3, -6, 2.4)                                       # LB 5-X bore
    rg.append(erase([5, 33, -6], [7, 35, -5]))
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 35, -2)),
            part("lt", "LT", lt + drum, parent="ct", pivot=(-4, 30, 0)),
            part("lt_gun", "LT", lg, parent="lt", pivot=(-3.5, 29.5, -4)),
            part("rt_gun", "RT", rg, parent="rt", pivot=(6.5, 34, -4))], {"LT": lm, "RT": rm}


def leg():
    thigh = [yloft("armor", [(13, LX, 1.4, 1.8, 1.8, 0.4), (20, LX, 1.7, 2.1, 2.1, 0.5)])]
    shin = [yloft("armor", [(3, LX, 1.4, 1.8, 2, 0.4), (9, LX, 1.8, 2.4, 2.4, 0.6), (13, LX, 1.6, 2.2, 2, 0.5)]),
            box([-4, 10, -3], [-2, 14, -3], "plate")]                                             # shin plate
    foot = [yloft("armor", [(0, LX, 1.8, 6.5, 2.6, 0.5), (2, LX, 1.3, 3.6, 2, 0.4)])]
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-11.5, -10, 30, 0, 1.6, "joint")]
    upper = [yloft("frame", [(24, -11, 0.9, 1.1, 1.1, 0.2), (30, -11, 1, 1.2, 1.2, 0.2)])]
    fore = [yloft("armor", [(17, -11, 1.1, 1.4, 1.3, 0.3), (24, -11, 1.3, 1.6, 1.4, 0.4)])]
    for x in (-12, -11):
        fore.append(box([x, 14, -2], [x, 16, -1], "joint"))                  # claws
    return [part("la", "LA", sh, parent="lt", pivot=(-10.5, 30, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11, 24, 0))]


def parts(sheet):
    bd, mz = body()
    bd.insert(3, mirrored(bd[2]))
    la = arm()
    ll = leg()
    return bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll], mz
