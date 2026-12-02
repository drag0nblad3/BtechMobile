"""Initiate INI-02, sculpted from the Technical Readout: 3085 line art.

Read off the art (~42 cells tall):
  a tall tapering tower torso (24-41) with the LRM 15 grid in its top front;
  the cockpit a dark square window with a crosshair in the upper chest,
  vent ribs either side; a diamond lower torso with a belt of round ports;
  the SRM 6 box on the right shoulder; huge ribbed shoulder joints; fat
  cylinder forearms held level, the right ending in a three-barrel laser
  pod, the left carrying two laser barrels; very wide-set straight legs
  with knee discs and splayed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "initiate_ini02"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/initiate/Initiate.jpg"]
SIGNATURE = ("tall tapering tower torso with an LRM grid in its top front, crosshair window cockpit, diamond lower "
             "torso with a port belt, huge ribbed shoulders, fat cylinder forearms, very wide-set legs")
FEATURES = [
    "tall tapering tower torso with the LRM 15 grid in its top front",
    "dark square cockpit window with a crosshair in the upper chest, vent ribs either side",
    "diamond lower torso with a belt of round ports",
    "SRM 6 box on the right shoulder",
    "huge ribbed shoulder joints",
    "fat cylinder forearms held level: three-barrel laser pod right, two laser barrels left",
    "very wide-set straight legs with knee discs and splayed feet",
]
PROPORTIONS = {"legs": 0.45}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -7


def body():
    ct = [yloft("armor", [(16, 0, 1.6, 2.4, 2.4, 0.5), (20, 0, 4.4, 4.4, 4, 1.2), (24, 0, 3.2, 3.6, 3.4, 1.0)]),  # diamond
          yloft("armor", [(24, 0, 3.6, 4, 3.6, 1.0), (31, 0, 3.4, 4.2, 3.6, 1.0), (38, 0, 2.6, 3.4, 3, 0.8),
                          (41, 0, 2, 2.6, 2.4, 0.6)]),                                            # tower
          xdrum(-9, 9, 18, 0, 1.8, "joint"),
          erase([-3, 36, -6], [1, 38, -4])]                                  # seat for the LRM grid
    for x in (-4, -2, 1, 3):
        ct.append(box([x, 20, -5], [x, 20, -5], "recess"))                   # port belt
    for y in (28, 30, 32):
        for x in (-3, 2):
            ct.append(box([x, y, -5], [x, y, -5], "recess"))                 # vent ribs
    hd = [box([-2, 30, -5], [1, 33, -2], "armor"), box([-2, 30, -6], [1, 33, -6], "glow"),
          box([-2, 31, -7], [1, 31, -7], "frame"), box([-1, 30, -7], [-1, 33, -7], "frame")]     # crosshair window
    lt = [yloft("armor", [(25, -5, 2.4, 3.6, 3.2, 0.9), (34, -4.6, 1.8, 3, 2.8, 0.8)]),
          box([-3, 35, -3], [-1, 38, 0], "armor")]
    g, m = tube_box(-3, 36, -4, 2, 1, 2)                                     # LRM 15
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 31.5, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 30, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-1, 37, -3.5))], m


def srm():
    g, m = tube_box(4, 35, -4, 1, 1, 4)                                      # SRM 6
    g.insert(0, box([4, 33, -3], [7, 35, 2], "armor"))
    return part("rt_gun", "RT", g, parent="rt", pivot=(5.5, 35, -1)), m


def leg():
    thigh = [yloft("armor", [(12, LX, 2.4, 3, 2.8, 0.8), (19, LX, 2.8, 3.4, 3.2, 0.9)])]
    shin = [yloft("armor", [(3, LX, 2.8, 3.4, 3.2, 0.9), (12, LX, 2.6, 3.2, 3, 0.8)]),
            xdrum(-11, -10, 12, 0, 1.8, "joint")]                                                  # knee disc
    foot = [yloft("armor", [(0, LX, 3.2, 5, 3.2, 0.8), (2, LX, 2.6, 3.6, 2.6, 0.6)])]
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-11, -7, 32, 0, 2.8, "frame")]
    for x in (-10, -8):
        sh.append(xdrum(x, x, 32, 0, 3.1, "armor"))                          # ribs
    upper = [yloft("armor", [(25, -12, 2, 2.2, 2.2, 0.5), (31, -12, 2.2, 2.4, 2.4, 0.6)])]
    fore = [zloft("armor", [(-5, -12, 23.5, 2.4, 2.4, 0.9), (2, -12, 23.5, 2.6, 2.6, 1.0)])]
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-12, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-12, 25, 0))]


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    rg, rm = srm()
    la = arm()
    ra = [mirrored(p) for p in la]
    lg = []
    for x in (-13, -11):
        t, lm = tube(x, 23.5, -3, -9, 1.12)                                  # medium lasers
        lg += t
    lg.insert(0, loft("z", [(-7, ring(-12, 23.5, 2.2)), (-5, ring(-12, 23.5, 2.2))], "frame"))
    la.append(part("la_guns", "LA", lg, parent="la_fore", pivot=(-12, 23.5, -5)))
    pg = [loft("z", [(-8, ring(11, 23.5, 2.8)), (-5, ring(11, 23.5, 2.6))], "armor")]      # laser pod
    for x, y in [(10, 24.5), (12, 24.5), (11, 22.5)]:
        t, rm2 = tube(x, y, -6, -9, 1.0)                                     # ER small lasers
        pg += t
    ra.append(part("ra_guns", "RA", pg, parent="ra_fore", pivot=(11, 23.5, -5)))
    ll = leg()
    return (bd + [rg] + la + ra + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": rm, "LA": lm, "RA": rm2})
