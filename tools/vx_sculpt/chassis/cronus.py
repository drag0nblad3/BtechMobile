"""Cronus CNS-3M, sculpted from the TRO 3067 line art.

Read off the art (~40 cells tall, front view):
  a chest (24-34) that narrows to a belted waist with a round buckle, a
  pointed pelvis plate with a striped disc; the cockpit a curved dark visor
  in the top middle of the chest; behind it a winged fin plate with the
  SRM 4 in a 2x2 block in its middle; two medium laser barrels stacked on
  round mounts on the right chest, one small barrel on the left shoulder;
  the right forearm a fat large laser housing with a wide bore and a fist
  under it, the left arm slim with a hand; long legs with ribbed knees and
  wide treaded feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "cronus_cns3m"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/cronus/Cronus_TRO3067.jpg"]
SIGNATURE = ("curved visor cockpit under a winged fin plate with a 2x2 SRM block, stacked twin lasers on the "
             "right chest, a fat large laser right forearm, slim left arm with a hand, wide treaded feet")
FEATURES = [
    "chest narrowing to a belted waist with a round buckle",
    "pointed pelvis plate with a striped disc",
    "cockpit a curved dark visor in the top middle of the chest",
    "winged fin plate behind it with the SRM 4 in a 2x2 block",
    "two medium laser barrels stacked on round mounts on the right chest",
    "one small laser barrel on the left shoulder",
    "right forearm a fat large laser housing with a wide bore and a fist under it",
    "left arm slim with a hand",
    "long legs with ribbed knees and wide treaded feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ct_srm", "lt_gun", "rt_gun", "ra_guns"]

LX = -5.5


def body():
    ct = [yloft("armor", [(15, 0, 1.4, 3, 2.6, 0.5), (18, 0, 2.8, 3.2, 3, 0.9), (21, 0, 3, 3.2, 3.2, 1.0)]),
          box([-4, 21, -4], [3, 22, 3], "frame"),                                                 # belt
          yloft("armor", [(22, 0, 2.6, 3.4, 3, 1.0), (28, 0, 3.2, 4.4, 3.6, 1.6), (34, 0, 3, 4, 3.4, 1.4)]),
          xdrum(-6, 6, 19, 0, 1.6, "joint"),
          loft("z", [(-5, disc(0, 21.5, 1.2)), (-4, disc(0, 21.5, 1.2))], "plate")]               # buckle
    ct.append(loft("z", [(-4, ring(0, 18, 1.1)), (-3, ring(0, 18, 1.1))], "recess"))            # pelvis disc
    hd = [yloft("armor", [(30, 0, 2.4, 5, 1, 0.8), (34, 0, 2.6, 4.8, 1, 0.9), (35, 0, 2, 4, 1, 0.6)]),
          box([-2, 32, -5], [1, 33, -5], "glow"), box([-1, 31, -5], [0, 31, -5], "frame")]
    fin = [box([-3, 35, -2], [2, 37, 1], "armor")]
    for k in range(4):
        fin.append(box([-4 - k, 36 + (k > 1), -1], [-4 - k, 37, 0], "armor"))
        fin.append(box([3 + k, 36 + (k > 1), -1], [3 + k, 37, 0], "armor"))                       # wings
    srm = [box([-2, 35, -3], [1, 37, -2], "frame")]
    for x in (-2, 1):
        for y in (35, 37):
            srm.append(erase([x, y, -3], [x, y, -3]))
    lt = [yloft("armor", [(23, -4, 1.8, 3.2, 3, 0.8), (33, -4.6, 2.2, 3.6, 3.2, 0.9)])]
    rt = mirrored(part("lt", "LT", lt, parent="ct", pivot=(-4.5, 29, 0)))
    lg, lm = tube(-6, 33, -2, -6, 0.7)                                                            # LT medium laser
    lg.insert(0, loft("z", [(-3, disc(-6, 33, 1.2)), (-2, disc(-6, 33, 1.2))], "frame"))
    rg = []
    for y in (28, 32):
        rg.append(loft("z", [(-6, disc(4, y, 1.8)), (-4, disc(4, y, 1.8))], "frame"))             # round mounts
        rg += tube(4, y, -6, -9, 1.0)[0]
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 33, -3)),
            part("ct_fin", "CT", fin, parent="ct", pivot=(0, 36, 0)),
            part("ct_srm", "CT", srm, parent="ct_fin", pivot=(0, 36, -3)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 29, 0)), rt,
            part("lt_gun", "LT", lg, parent="lt", pivot=(-6, 33, -3)),
            part("rt_gun", "RT", rg, parent="rt", pivot=(4, 30, -5))], \
        {"LT": lm, "RT": [4.5, 32.5, -9.0], "CT": [-0.5, 36.5, -3.0]}


def leg():
    thigh = [yloft("armor", [(13, LX, 2.4, 2.8, 2.8, 0.8), (20, LX, 2.6, 3.2, 3, 0.9)])]
    shin = [yloft("armor", [(3, LX, 2.2, 2.8, 2.8, 0.7), (9, LX, 2.6, 3.4, 3, 0.9), (13, LX, 2.4, 3, 2.8, 0.8)]),
            box([-8, 4, -3], [-3, 4, 2], "joint")]
    for y in (12, 13):
        shin.append(box([-7, y, -4], [-4, y, -4], "recess"))                                    # ribbed knee
    foot = [yloft("armor", [(0, LX, 3.2, 5, 3.2, 1.0), (3, LX, 2.6, 3.6, 2.8, 0.8)])]
    for x in (-8, -2):
        foot.append(box([x, 0, -4], [x, 0, 2], "recess"))                                        # treads
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    # left arm: slim with a hand
    la = [part("la", "LA", [xdrum(-9, -7, 32, 0, 1.8, "joint")], parent="lt", pivot=(-8, 32, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("armor", [(25, -9.5, 1.4, 1.6, 1.6, 0.4), (32, -9.5, 1.6, 1.8, 1.8, 0.5)])],
               parent="la", pivot=(-9.5, 31, 0)),
          part("la_fore", "LA", [yloft("armor", [(19, -10, 1.4, 1.6, 1.6, 0.4), (25, -10, 1.6, 1.8, 1.8, 0.5)]),
                                 box([-11, 16, -1], [-9, 18, 0], "joint")], parent="la_upper", pivot=(-10, 25, 0))]
    # right arm: large laser forearm with a fist under it
    fore = [zloft("armor", [(-6, 10.5, 24, 2.8, 3, 1.1), (2, 10.5, 24, 2.8, 3, 1.1)])]
    for x in (9, 10, 11):
        fore.append(box([x, 19, -6], [x, 21, -3], "joint"))                                       # fist
    g, m = tube(10, 25, -6, -8, 1.9)                                                              # large laser
    g.insert(1, loft("z", [(-7, ring(10, 25, 2.6)), (-6, ring(10, 25, 2.6))], "frame"))
    ra = [part("ra", "RA", [xdrum(7, 9, 32, 0, 1.8, "joint")], parent="rt", pivot=(8, 32, 0), joint="shoulder"),
          part("ra_upper", "RA", [yloft("armor", [(25, 9.5, 1.5, 1.7, 1.7, 0.4), (32, 9.5, 1.6, 1.8, 1.8, 0.5)])],
               parent="ra", pivot=(9.5, 31, 0)),
          part("ra_fore", "RA", fore, parent="ra_upper", pivot=(10, 25, 0)),
          part("ra_guns", "RA", g, parent="ra_fore", pivot=(10, 25, -7))]
    return la + ra, m


def parts(sheet):
    bd, mz = body()
    ar, m = arms()
    mz["RA"] = m
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], mz
