"""Daedalus DAD-3C, sculpted from the 3055 Upgrade line art.

Read off the art (~42 cells tall, front view):
  a tall slim 'Mech: an angular chest (28-35) with the SRM 6 as a block of
  holes on its left front and a round port on its right front; the cockpit
  a pointed bullet helm with a T visor, standing between two tall upright
  posts with holes down their fronts; a ribbed round belly drum under the
  chest, a wedge pelvis; the right forearm a long large pulse laser pod,
  the left arm slim with a hand; long slim legs with round knee pads
  dotted with holes and splayed three-finned feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "daedalus_dad3c"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/daedalus/Daedalus_DAD-3C_RS3055Uu.jpg",
              "/mnt/project-files/voxel/references/daedalus/Daedalus.JPG"]
SIGNATURE = ("tall slim 'Mech: pointed bullet helm between two tall posts, angular chest over a ribbed belly "
             "drum, long pulse laser pod right forearm, long legs with dotted knee pads, finned feet")
FEATURES = [
    "angular chest with an SRM 6 hole block on the left front and a round port on the right",
    "cockpit a pointed bullet helm with a T visor",
    "two tall upright posts beside the helm, holes down their fronts",
    "ribbed round belly drum under the chest, wedge pelvis",
    "right forearm a long large pulse laser pod",
    "left arm slim with a hand",
    "long slim legs with round knee pads dotted with holes",
    "splayed three-finned feet",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -3.5


def body():
    ct = [yloft("armor", [(18, 0, 1.2, 2.4, 2, 0.4), (21, 0, 2.6, 2.8, 2.6, 0.8), (23, 0, 2.8, 3, 2.8, 0.9)]),
          loft("y", [(23, disc(0, -0.5, 2.4)), (25, disc(0, -0.5, 3.4)), (27, disc(0, -0.5, 3.4)),
                     (28, disc(0, -0.5, 2.4))], "armor"),                                         # belly drum
          yloft("armor", [(28, 0, 2.6, 3.4, 3, 1.0), (32, 0, 3.2, 3.8, 3.2, 1.2), (35, 0, 2.6, 3.2, 3, 1.0)]),
          xdrum(-5, 5, 21, 0, 1.4, "joint")]
    for x in (-2, 0, 2):
        ct.append(box([x, 25, -4], [x, 26, -4], "recess"))                                        # drum ribs
    hd = [yloft("armor", [(34, 0, 1.6, 3, 1.6, 0.5), (39, 0, 1.6, 3, 1.6, 0.5), (41, 0, 1.2, 2.2, 1.2, 0.4), (42, 0, 0.8, 1.4, 0.8, 0.2)]),
          box([-2, 38, -3], [1, 38, -3], "glow"), box([-1, 36, -3], [0, 37, -3], "glow")]        # T visor
    lt = [yloft("armor", [(27, -3.5, 1.8, 3.2, 2.8, 0.8), (35, -4, 2.2, 3.6, 3, 0.9)]),
          box([-6, 35, -1], [-5, 43, 1], "armor")]                                                 # post
    for y in (37, 39, 41):
        lt.append(erase([-6, y, -1], [-5, y, -1]))
    rt = mirrored(part("lt", "LT", lt, parent="ct", pivot=(-4, 31, 0)))
    lg = [box([-5, 30, -5], [-2, 33, -4], "frame")]
    for x, y in [(-4, 31), (-2, 31), (-3, 32), (-5, 32), (-4, 33), (-2, 33)]:
        lg.append(erase([x, y, -5], [x, y, -5]))                                                  # SRM 6
    rg = [loft("z", [(-5, ring(3, 31.5, 1.4)), (-4, ring(3, 31.5, 1.4))], "frame")]              # SRM 4 port
    rg += tube(5, 34, -3, -5, 0.6)[0]                                                             # small laser
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 37, 0)),
            part("lt", "LT", lt, parent="ct", pivot=(-4, 31, 0)), rt,
            part("lt_gun", "LT", lg, parent="lt", pivot=(-3.5, 31.5, -4)),
            part("rt_gun", "RT", rg, parent="rt", pivot=(3, 31.5, -4))], \
        {"LT": [-3.5, 31.5, -5.0], "RT": [3.5, 32.0, -5.0]}


def leg():
    thigh = [yloft("armor", [(14, LX, 1.8, 2.2, 2.2, 0.5), (21, LX, 2, 2.4, 2.4, 0.6)])]
    shin = [yloft("armor", [(3, LX, 1.4, 1.8, 1.8, 0.4), (10, LX, 1.8, 2.2, 2.2, 0.5), (14, LX, 1.8, 2.2, 2.2, 0.5)]),
            loft("z", [(-3, disc(-4, 12.5, 1.6)), (-2, disc(-4, 12.5, 1.6))], "plate")]             # knee pad
    for x, y in [(-4, 12), (-5, 13), (-3, 13)]:
        shin.append(erase([x, y, -3], [x, y, -3]))
    foot = [yloft("armor", [(0, LX, 2.6, 5, 2.4, 0.6), (2, LX, 1.4, 2.4, 1.6, 0.4)]),
            erase([-5, 0, -6], [-5, 1, -3]), erase([-3, 0, -6], [-3, 1, -3])]                     # three fins
    return [part("ll", "LL", thigh, pivot=(LX, 21, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 14, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    mg, mgm = tube(-9.5, 23, 1, -3, 0.6)                                                           # machine gun
    la = [part("la", "LA", [xdrum(-8, -6, 34, 0, 1.6, "joint")], parent="lt", pivot=(-7, 34, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("armor", [(27, -8.5, 1.3, 1.5, 1.5, 0.4), (34, -8.5, 1.5, 1.7, 1.7, 0.4)])],
               parent="la", pivot=(-8.5, 33, 0)),
          part("la_fore", "LA", [yloft("armor", [(21, -9, 1.4, 1.6, 1.6, 0.4), (27, -9, 1.6, 1.8, 1.8, 0.5)]),
                                 box([-10, 18, -1], [-8, 20, 0], "joint")], parent="la_upper", pivot=(-9, 27, 0)),
          part("la_guns", "LA", mg, parent="la_fore", pivot=(-9, 22, -2))]
    fore = [zloft("armor", [(-8, 9.5, 25.5, 2.2, 2.4, 0.8), (4, 9.5, 25.5, 2.2, 2.4, 0.8)])]
    g, m = tube(9.5, 26.5, -8, -11, 1.0)                                                          # large pulse laser
    g.insert(1, loft("z", [(-9, ring(9.5, 26.5, 1.5)), (-8, ring(9.5, 26.5, 1.5))], "frame"))
    ra = [part("ra", "RA", [xdrum(6, 8, 34, 0, 1.6, "joint")], parent="rt", pivot=(7, 34, 0), joint="shoulder"),
          part("ra_upper", "RA", [yloft("armor", [(27, 8.5, 1.3, 1.5, 1.5, 0.4), (34, 8.5, 1.5, 1.7, 1.7, 0.4)])],
               parent="ra", pivot=(8.5, 33, 0)),
          part("ra_fore", "RA", fore, parent="ra_upper", pivot=(9.5, 27, 0)),
          part("ra_guns", "RA", g, parent="ra_fore", pivot=(9.5, 26.5, -9))]
    return la + ra, m, mgm


def parts(sheet):
    bd, mz = body()
    ar, m, mgm = arms()
    mz.update({"RA": m, "LA": mgm})
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], mz
