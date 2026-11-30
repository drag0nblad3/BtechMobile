"""Cestus CTS-6X, sculpted from the 3058 line art.

Read off the art (~40 cells tall, side view):
  a big rounded egg torso (22-35) hunched forward, the cockpit a dark visor
  band across the front of its nose, a round plate on each side; long arms
  from round shoulder joints into fat forearms held forward, the PPC barrel
  over the large laser barrel along each, fingers under the inner side;
  round discs at hip, knee and ankle, slim shins and long pointed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "cestus_cts6x"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/cestus/Cestus.jpg"]
SIGNATURE = ("big rounded egg torso hunched forward with a dark visor band, fat twin-barrel forearms, "
             "round joint discs, slim shins on long pointed feet")
FEATURES = [
    "big rounded egg torso hunched forward",
    "cockpit a dark visor band across the front of the nose",
    "round plate on each side of the torso",
    "fat forearms held forward: PPC barrel over large laser barrel, fingers under the inner side",
    "round discs at hip, knee and ankle",
    "slim shins on long pointed feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "la_guns", "ra_guns", "ll_disc", "rl_disc"]

LX = -5


def body():
    ct = [yloft("armor", [(18, 0, 2.5, 3, 3, 0.8), (22, 0, 3, 3.5, 3.5, 1.0)]),                  # pelvis
          yloft("armor", [(22, 0, 3, 5, 4, 1.4), (26, 0, 3.8, 8, 5, 2.2), (31, 0, 3.8, 8.5, 5.5, 2.4),
                          (35, 0, 2.8, 6, 4.5, 1.8)]),
          xdrum(-6, 6, 20, 0, 1.6, "joint")]
    hd = [yloft("armor", [(27, 0, 3, 9.5, 0, 1.8), (33, 0, 2.6, 9, 0, 1.6), (34, 0, 2, 7.5, 0, 1.2)]),
          box([-3, 30, -10], [2, 31, -10], "recess"), box([-1, 30, -10], [0, 30, -10], "glow")]
    lt = [yloft("armor", [(23, -6, 2.4, 4.5, 3.8, 1.2), (27, -6.3, 2.8, 7, 4.6, 1.8), (32, -6.3, 2.8, 7.5, 5, 1.8),
                          (35, -5.8, 2.2, 5.5, 4, 1.4)]),
          xdrum(-9.5, -8.5, 29, 0, 2.6, "plate")]                                                # side plate
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 30, -6)),
            part("lt", "LT", lt, parent="ct", pivot=(-6, 29, 0))]


def leg():
    thigh = [yloft("armor", [(13, LX, 2, 2.6, 2.6, 0.7), (20, LX, 2.4, 3, 3, 0.8)])]
    hip = [xdrum(-9, -7.5, 19, 0, 2.6, "joint")]
    shin = [yloft("armor", [(3, LX, 1.6, 2, 2.2, 0.5), (13, LX, 2, 2.6, 2.6, 0.7)]),
            xdrum(-8.5, -7, 13, 0, 2, "joint"), xdrum(-7.5, -6.5, 3, 0, 1.5, "joint")]          # knee, ankle
    foot = [yloft("armor", [(0, LX, 2.2, 8, 4, 0.7), (2, LX, 1.8, 5, 3, 0.5)])]
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_disc", "LL", hip, parent="ll", pivot=(-8, 19, 0)),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-10.5, -8.5, 31, 0, 2.4, "joint")]
    upper = [yloft("armor", [(24, -11.5, 1.6, 1.8, 1.8, 0.5), (31, -11.5, 1.8, 2, 2, 0.6)])]
    fore = [zloft("armor", [(-8, -11.5, 22.5, 2.4, 2.8, 0.9), (2, -11.5, 22.5, 2.6, 3, 1.0)])]
    for x in (-10, -9):
        fore.append(box([x, 18, -8], [x, 20, -6], "joint"))                  # fingers
    g, m = tube(-12, 24, -6, -14, 1.1)                                       # PPC
    g.insert(1, loft("z", [(-11, ring(-12, 24, 1.6)), (-10, ring(-12, 24, 1.6))], "frame"))
    ll, _ = tube(-12, 21, -6, -11, 1.1)                                      # large laser
    g += ll
    return [part("la", "LA", sh, parent="lt", pivot=(-9.5, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11.5, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11.5, 24, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-12, 22.5, -7))], m


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[2]))
    la, m = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LA": m, "RA": [-m[0], m[1], m[2]]})
