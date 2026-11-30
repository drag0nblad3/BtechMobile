"""Alfar AL-A1, sculpted from the Hupa 2011 line art.

Read off the art (~36 cells tall):
  a round egg-shaped torso (21-34) with a barred cockpit window down the
  middle of its front and a fin on the top; SRM 6 tubes in the left chest;
  big round dish pads standing on both shoulders; the right arm carries a
  long PPC cylinder along its forearm, the left two small laser ports, both
  with hands; thighs into bell-shaped lower legs that flare over clawed
  feet.
"""
import math

from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "alfar_ala1"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/alfar/Alfar.jpg"]
SIGNATURE = "round egg torso between two big dish shoulder pads, bell-shaped lower legs, PPC along the right forearm"
FEATURES = [
    "round egg-shaped torso, barred cockpit window down the middle of the front",
    "fin on top of the torso",
    "SRM 6 tubes in the left chest",
    "big round dish pads standing on both shoulders",
    "right forearm carries a long PPC cylinder, left forearm two small laser ports; hands",
    "bell-shaped lower legs flaring over clawed feet",
]
PROPORTIONS = {"legs": 0.52}
ASSEMBLIES = ["hd", "ct_fin", "lt_rack", "la_pad", "ra_pad", "la_guns", "ra_guns"]

LX = -4
EGG = [(21, 3.5), (23, 5.2), (26, 6), (30, 5.8), (32, 5), (34, 3.4), (35, 2)]


def egg(r, lo=-99.0, hi=99.0, n=24):
    return [(min(hi, max(lo, r * math.sin(2 * math.pi * i / n))), -0.95 * r * math.cos(2 * math.pi * i / n))
            for i in range(n)]


def body():
    ct = [loft("y", [(y, egg(r)) for y, r in EGG], "armor"),
          yloft("frame", [(18, 0, 2.5, 2.5, 2.5, 0.8), (21, 0, 3, 3, 3, 0.9)]),
          xdrum(-5, 5, 19, 0, 1.5, "joint")]
    hd = [yloft("armor", [(25, 0, 1.8, 6.6, 0, 0.6), (32, 0, 1.8, 6.3, 0, 0.6)]),
          box([-1, 26, -7], [0, 32, -7], "recess")]
    for y in (27, 29, 31):
        hd.append(box([-1, y, -7], [0, y, -7], "glow"))                    # barred window
    fin = [box([-2, 34 + k, 1 + k], [-2, 34 + k, 3 + k], "plate") for k in range(4)]
    lt = [loft("y", [(y, egg(r, hi=-3.5)) for y, r in EGG[1:5]], "armor"), erase([-7, 27, -7], [-3, 31, -6])]
    rt = [loft("y", [(y, egg(r, lo=3.5)) for y, r in EGG[1:5]], "armor")]
    rack, m = tube_box(-7, 27, -6, 2, 2, 3, "armor")
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 29, -5)),
            part("ct_fin", "CT", fin, parent="ct", pivot=(-2, 35, 2)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 27, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(5, 27, 0)),
            part("lt_rack", "LT", rack, parent="lt", pivot=(-5, 29, -4))], {"LT": m}


def leg():
    thigh = [yloft("armor", [(11, LX, 1.8, 2.4, 2.4, 0.6), (19, LX, 2.2, 2.8, 2.6, 0.8)])]
    shin = [yloft("armor", [(2, LX, 3.4, 4.2, 3.6, 1.2), (5, LX, 3, 3.6, 3.2, 1.0), (11, LX, 2, 2.6, 2.4, 0.7)])]
    foot = [yloft("armor", [(0, LX, 2.6, 5.5, 3, 0.8), (2, LX, 2.2, 3.5, 2.6, 0.6)]),
            erase([-4, 0, -6], [-4, 0, -4])]                                # claw split
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm(side, sheet):
    x = 9 * side
    n, N = ("l", "L") if side < 0 else ("r", "R")
    sh = [ball(7.5 * side, 30, 0, 2, "joint")]
    pad = [xdrum(min(x - 0.5 * side, x + 1.0 * side), max(x - 0.5 * side, x + 1.0 * side), 32, 0, 4.6, "plate"),
           xdrum(min(x, x + 1.5 * side), max(x, x + 1.5 * side), 32, 0, 1.6, "joint")]
    upper = [loft("y", [(24, disc(x, 0, 1.4)), (30, disc(x, 0, 1.6))], "armor")]
    fore = [zloft("armor", [(-5, x, 22.5, 1.6, 1.8, 0.5), (1, x, 22.5, 1.6, 1.8, 0.5)])]
    if sheet["hands"][N + "A"]:
        for dx in (-1, 0):
            fore.append(box([int(x) + dx, 20, -7], [int(x) + dx, 22, -5], "joint"))
    if side > 0:                                                            # PPC under the forearm
        g, m = tube(x + 0.5, 20, 1, -11, 1.5)
        g.append(box([int(x) - 1, 20, -3], [int(x) + 1, 21, 0], "frame"))
    else:                                                                   # two laser ports on top
        g, m = [], None
        for dx in (-1, 1):
            t, mm = tube(x + dx, 25, -1, -6, 1.1)
            g += t
            m = m or mm
    return [part(n + "a", N + "A", sh, parent=n + "t", pivot=(7.5 * side, 30, 0), joint="shoulder"),
            part(n + "a_pad", N + "A", pad, parent=n + "a", pivot=(x, 32, 0)),
            part(n + "a_upper", N + "A", upper, parent=n + "a", pivot=(x, 30, 0)),
            part(n + "a_fore", N + "A", fore, parent=n + "a_upper", pivot=(x, 24, 0)),
            part(n + "a_guns", N + "A", g, parent=n + "a_fore", pivot=(x, 22, -2))], m


def parts(sheet):
    bd, mz = body()
    la, mz["LA"] = arm(-1, sheet)
    ra, mz["RA"] = arm(1, sheet)
    ll = leg()
    return bd + la + ra + ll + [mirrored(p) for p in ll], mz
