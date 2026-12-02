"""Hammerhands HMH-3D, sculpted from the 3075 line art and the 25th
Anniversary miniature.

Read off the art (~38 cells tall):
  a hunched torso (22-33) under a raised cockpit hood with a dark visor
  slit and an antenna; the SRM 6 box on a short post behind the right side
  of the hood; big block shoulders; each forearm is a fat ribbed AC/10
  barrel with a medium laser tube along its top; thick legs with wedge
  knee plates over big feet with a roll bar round the toes.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hammerhands_hmh3d"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hammerhands/Hammerhands.jpg",
              "/mnt/project-files/voxel/references/hammerhands/25th_Anniversary_Box_Set.jpg"]
SIGNATURE = ("hunched torso under a raised visor hood, an SRM box on a post behind it, big block shoulders, "
             "fat ribbed AC/10 barrel forearms, thick legs with wedge knees over roll-barred feet")
FEATURES = [
    "hunched torso under a raised cockpit hood with a dark visor slit and an antenna",
    "SRM 6 box on a short post behind the right side of the hood",
    "big block shoulders",
    "each forearm a fat ribbed AC/10 barrel with a medium laser tube along its top",
    "thick legs with wedge knee plates",
    "big feet with a roll bar round the toes",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(17, 0, 3, 3.4, 3.4, 1.0), (21, 0, 3.4, 3.8, 3.8, 1.2)]),                  # pelvis
          yloft("armor", [(21, 0, 3.2, 4.4, 3.8, 1.2), (27, 0, 3.6, 5.4, 4.2, 1.6), (33, 0, 3.2, 4.6, 4, 1.4)]),
          xdrum(-6, 6, 19, 0, 1.8, "joint")]
    hd = [yloft("armor", [(29, 0, 2.2, 6, 1, 0.8), (34, 0, 2.4, 5.6, 2, 1.0), (36, 0, 1.8, 4, 2, 0.6)]),
          box([-2, 32, -6], [1, 32, -6], "glow"), box([1, 36, 0], [1, 41, 0], "frame")]           # visor, antenna
    lt = [yloft("armor", [(22, -5.2, 2.2, 4, 3.6, 1.0), (32, -5.4, 2.4, 4.4, 3.8, 1.2)])]
    g, m = tube_box(3, 37, -2, 2, 1, 4)                                       # SRM 6 box
    g.insert(0, box([4, 33, 0], [5, 37, 1], "frame"))                        # post
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 32, -3)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 28, 0)),
            part("rt_gun", "RT", g, parent="rt", pivot=(5, 37, 0))], m


def leg():
    thigh = [yloft("armor", [(13, LX, 2.4, 3, 2.8, 0.8), (19, LX, 2.8, 3.4, 3.2, 1.0)])]
    shin = [yloft("armor", [(3, LX, 2.6, 3.2, 3, 0.9), (9, LX, 2.8, 3.6, 3.2, 1.0), (13, LX, 2.6, 3.2, 3, 0.9)])]
    for k in range(4):
        shin.append(box([-6, 10 + k, -4 - (3 - k) // 2], [-3, 10 + k, -3], "plate"))          # wedge knee
    foot = [yloft("armor", [(0, LX, 3.2, 5.5, 3.6, 1.0), (2, LX, 2.6, 4, 3, 0.7)])]
    for x in (-8, -2):
        foot.append(box([x, 1, -6], [x, 2, -2], "frame"))                    # roll bar sides
    foot.append(box([-8, 2, -6], [-2, 2, -6], "frame"))
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [yloft("armor", [(29, -10.5, 2.4, 3, 3, 0.6), (35, -10.5, 2.4, 3, 3, 0.6)])]             # block shoulder
    upper = [yloft("frame", [(25, -10.5, 1.4, 1.6, 1.6, 0.3), (30, -10.5, 1.6, 1.8, 1.8, 0.4)])]
    fore = [zloft("armor", [(-3, -10.5, 23.5, 2.2, 2.4, 0.7), (3, -10.5, 23.5, 2.4, 2.6, 0.8)])]
    g, m = tube(-10.5, 23.5, -2, -13, 2)                                     # AC/10
    for z in (-11, -8, -5):
        g.insert(1, loft("z", [(z, ring(-10.5, 23.5, 2.5)), (z + 1, ring(-10.5, 23.5, 2.5))], "frame"))
    ml, _ = tube(-10.5, 27, -3, -9, 1.12)                                    # medium laser
    return [part("la", "LA", sh, parent="lt", pivot=(-9.5, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-10.5, 29, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-10.5, 25, 0)),
            part("la_guns", "LA", g + ml, parent="la_fore", pivot=(-10.5, 24, -5))], m


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    la, m = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"RT": tm, "LA": m, "RA": [-m[0], m[1], m[2]]})
