"""Brigand LDT-1, sculpted from the Tortugan Phalanx colour art.

Read off the art (~38 cells tall):
  a big hunched, rounded torso (20-36) with a round port in the middle of
  the chest; the cockpit an angled block on the top front with a dark
  window; heavy rounded shoulders with slanted vents; a pulse laser barrel
  either side of the chest; thick forearms with a laser emitter along the
  outer side and fists; thick legs with knee caps, big calves with a jump
  jet nozzle at the back, long feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "brigand_ldt1"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/brigand/Brigand_HTPTortuga.jpg"]
SIGNATURE = ("big hunched rounded torso with an angled cockpit block on top, pulse laser barrels either side of "
             "the chest, heavy vented shoulders, thick legs with jump jet calves")
FEATURES = [
    "big hunched, rounded torso with a round port in the middle of the chest",
    "cockpit an angled block on the top front with a dark window",
    "heavy rounded shoulders with slanted vents",
    "pulse laser barrel either side of the chest",
    "thick forearms with a laser emitter along the outer side, fists",
    "thick legs with knee caps, big calves with a jump jet nozzle at the back",
    "long feet",
]
PROPORTIONS = {"legs": 0.47}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(15, 0, 1.5, 2.5, 2.5, 0.5), (18, 0, 2.8, 3.2, 3.2, 0.9), (21, 0, 3, 3.6, 3.4, 1.0)]),
          yloft("armor", [(20, 0, 2.4, 3.6, 3.2, 1.0), (25, 0, 3.4, 4.8, 4.3, 1.5), (31, 0, 3.6, 5, 4.5, 1.6),
                          (34, 0, 2.8, 3.8, 3.5, 1.2)]),
          xdrum(-6, 6, 18, 0, 1.6, "joint"),
          loft("z", [(-6, ring(0, 27, 1.2)), (-5, ring(0, 27, 1.2))], "frame")]             # chest port
    hd = [yloft("armor", [(31, 0, 2.6, 6, 1, 1.0), (35, 0, 2.6, 5.5, 1, 1.0), (36, 0, 2, 4.5, 1, 0.6)]),
          box([-3, 32, -7], [1, 35, -7], "recess"), box([-2, 33, -7], [0, 34, -7], "glow")]
    side = [(25, 5.8, 2.2, 3.6, 3.4, 1.0), (28, 6.5, 3.2, 4.8, 4.2, 1.6), (33, 6.5, 3.2, 4.8, 4.2, 1.6), (36, 6, 2.4, 3.4, 3.2, 1.0)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    for k in range(3):
        lt.append(box([-9 + k, 29 + k, -5], [-8 + k, 29 + k, -5], "recess"))            # slanted vents
    g, m = tube(-3, 26, -3, -9, 1.1)                                       # pulse laser
    g.insert(1, loft("z", [(-7, ring(-3, 26, 1.5)), (-6, ring(-3, 26, 1.5))], "frame"))
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 33, -3)),
            part("lt", "LT", lt, parent="ct", pivot=(-6, 28, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-3, 26, -5))], m


def leg():
    thigh = [yloft("armor", [(11, LX, 2.5, 3, 3, 0.9), (18, LX, 2.7, 3.3, 3.2, 1.0)])]
    shin = [yloft("armor", [(3, LX, 2.6, 3.2, 3, 0.9), (7, LX, 2.9, 3.6, 4, 1.2), (11, LX, 2.7, 3.6, 3.4, 1.1)]),
            box([-6, 9, -4], [-4, 11, -4], "plate"),                                      # knee cap
            loft("z", [(4, ring(-4.5, 6, 1.1)), (5, ring(-4.5, 6, 1.1))], "frame")]       # jump jet nozzle
    shin.append(erase([-5, 6, 5], [-5, 6, 5]))
    foot = [yloft("armor", [(0, LX, 3, 6, 3.5, 1.0), (2, LX, 2.6, 4.5, 3, 0.8)])]
    return [part("ll", "LL", thigh, pivot=(LX, 18, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-11.5, -9, 32, 0, 2.2, "joint")]
    upper = [yloft("armor", [(23, -12, 1.7, 2, 2, 0.6), (32, -12, 1.9, 2.2, 2.2, 0.6)])]
    fore = [zloft("armor", [(-7, -12, 22, 2.1, 2.4, 0.8), (1, -12, 22, 2.3, 2.6, 0.9)])]
    for x in (-13, -12, -11):
        fore.append(box([x, 20, -10], [x, 23, -8], "joint"))                 # fist
    g, m = tube(-14, 23, -3, -9, 1.1)                                        # ER medium laser emitter
    g.insert(1, loft("z", [(-9, ring(-14, 23, 1.5)), (-7, ring(-14, 23, 1.5))], "frame"))
    return [part("la", "LA", sh, parent="lt", pivot=(-10, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-12, 31, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-12, 23, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-14, 23, -4))], m


def parts(sheet):
    bd, tm = body()
    bd += [mirrored(p) for p in bd[2:]]
    la, am = arm()
    ll = leg()
    flip = lambda v: [-v[0], v[1], v[2]]  # noqa: E731
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": flip(tm), "LA": am, "RA": flip(am)})
