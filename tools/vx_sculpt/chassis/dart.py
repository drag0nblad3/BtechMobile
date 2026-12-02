"""Dart DRT-3S, sculpted from the TRO 3055 line art and a painted
miniature.

Read off the art (~38 cells tall):
  a small chest (26-33) whose front is the cockpit: a rounded helmet with
  a barred visor, the two small pulse lasers under it; an angular slanted
  wedge plate on each side of the chest and a fin swept back up off the
  top; a ribbed waist ring over a round pelvis; big rounded thighs, long
  shins with pointed knee caps and split claw feet; jointed tube arms with
  boxy forearms and big fists.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "dart_drt3s"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/dart/DRT-Dart.png",
              "/mnt/project-files/voxel/references/dart/Dart_6thLyranGuards_Beldin_cso.jpg"]
SIGNATURE = ("helmet cockpit with a barred visor between two slanted wedge plates, a fin swept back off the top, "
             "big rounded thighs, pointed knee caps, split claw feet, boxy fists")
FEATURES = [
    "small chest whose front is a rounded helmet cockpit with a barred visor",
    "two small pulse lasers under the visor",
    "angular slanted wedge plate on each side of the chest",
    "fin swept back up off the top",
    "ribbed waist ring over a round pelvis",
    "big rounded thighs, long shins with pointed knee caps, split claw feet",
    "jointed tube arms with boxy forearms and big fists",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "ct_fin", "ct_guns"]

LX = -3.5


def body():
    ct = [yloft("armor", [(19, 0, 2.6, 2.6, 2.6, 0.9), (22, 0, 2.8, 2.8, 2.8, 1.0)]),                # pelvis
          yloft("frame", [(22, 0, 2.2, 2.4, 2.4, 0.7), (25, 0, 2.2, 2.4, 2.4, 0.7)]),               # waist ring
          yloft("armor", [(25, 0, 2, 2.6, 2.8, 0.7), (30, 0, 2.2, 2.8, 3, 0.8), (33, 0, 1.8, 2.4, 2.8, 0.6)]),
          xdrum(-5, 5, 20, 0, 1.4, "joint")]
    for y in (23, 24):
        ct.append(box([-2, y, -3], [1, y, -3], "recess"))
    hd = [loft("z", [(-6, disc(-0.5, 31, 1.8)), (-5, disc(-0.5, 31, 2.4)), (-1, disc(-0.5, 31, 2.4))],
               "armor")]
    for x in (-2, -1, 0, 1):
        hd.append(box([x, 30, -6], [x, 33, -6], "glow" if x in (-1, 0) else "frame"))              # barred visor
    hd.append(box([-2, 32, -6], [1, 32, -6], "frame"))
    fin = [box([-1, 32, -1], [0, 34, 2], "armor"), box([-1, 34, 1], [0, 36, 4], "armor"),
           box([-1, 36, 3], [0, 37, 5], "armor")]
    lt = [yloft("armor", [(26, -3, 1, 2.4, 2.4, 0.3), (31, -4, 1.8, 3.6, 3, 0.6), (35, -4.5, 2.2, 4, 3, 0.7), (36, -4.2, 1.6, 3, 2, 0.4)])]
    g = [box([-2, 27, -4], [1, 28, -3], "frame")]
    for x in (-2, 1):
        g.append(erase([x, 27, -4], [x, 27, -4]))                                                   # small pulse lasers
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 30.5, -3)),
            part("ct_fin", "CT", fin, parent="ct", pivot=(-0.5, 34, 2)),
            part("ct_guns", "CT", g, parent="ct", pivot=(0, 27.5, -3)),
            part("lt", "LT", lt, parent="ct", pivot=(-4, 30, 0))]


def leg():
    thigh = [yloft("armor", [(13, LX, 2.2, 2.6, 2.6, 0.9), (17, LX, 2.9, 3.4, 3.2, 1.4), (20, LX, 2.6, 3, 3, 1.1)])]
    shin = [yloft("armor", [(3, LX, 1.6, 2, 2.2, 0.5), (13, LX, 2, 2.4, 2.4, 0.6)]),
            box([-4, 11, -4], [-3, 14, -3], "plate"), box([-4, 13, -5], [-3, 14, -5], "plate")]   # knee cap
    foot = [yloft("armor", [(0, LX, 2.2, 5.5, 2.6, 0.7), (2, LX, 1.6, 3, 2, 0.5)]),
            erase([-4, 0, -6], [-3, 1, -3])]                                                       # split claw
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-8, -6, 31, 0, 1.6, "joint")]
    upper = [yloft("frame", [(25, -8.5, 1, 1.2, 1.2, 0.3), (31, -8.5, 1.2, 1.4, 1.4, 0.3)]),
             xdrum(-9.5, -7.5, 25, 0, 1.2, "joint")]
    fore = [zloft("armor", [(-6, -8.5, 23.5, 1.6, 1.8, 0.5), (1, -8.5, 23.5, 1.6, 1.8, 0.5)])]
    for x in (-10, -9, -8, -7):
        fore.append(box([x, 22, -8], [x, 24, -7], "joint"))                                         # fist
    return [part("la", "LA", sh, parent="lt", pivot=(-7, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-8.5, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-8.5, 24, 0))]


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[4]))
    la = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"CT": [-0.5, 27.5, -4.0]})
