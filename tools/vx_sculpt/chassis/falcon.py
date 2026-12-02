"""Falcon FLC-4N, sculpted from the TRO 3025 and Recognition Guide line
art.

Read off the art (~40 cells tall):
  a small angular helmet head with two horn antennae in a V on top and a
  slit visor; a chest (26-33) with a dark V-shaped front panel framing an
  arched grille; boxy ribbed shoulder blocks; a narrow waist block over a
  wide flat pelvis bar; the right forearm a boxy housing with the medium
  laser barrel out the front and a hand below, the left a fist with the
  small laser beside it; long boxy legs whose shins flare into pointed
  boots over wide feet.
"""
from sculpt import ball, box, disc, erase, lift, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "falcon_flc4n"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/falcon/FLC-4NFALCON.png",
              "/mnt/project-files/voxel/references/falcon/Falcon-4N.jpg"]
SIGNATURE = ("small angular helmet with V horn antennae, chest with a dark V panel and arched grille, boxy "
             "ribbed shoulders, wide flat pelvis bar, long boxy legs flaring into pointed boots")
FEATURES = [
    "small angular helmet head with two horn antennae in a V and a slit visor",
    "chest with a dark V-shaped front panel framing an arched grille",
    "boxy ribbed shoulder blocks",
    "narrow waist block over a wide flat pelvis bar",
    "right forearm a boxy housing with the medium laser out the front and a hand",
    "left arm a fist with the small laser beside it",
    "long boxy legs whose shins flare into pointed boots over wide feet",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "la_guns", "ra_guns"]

LX = -3.5


def body():
    ct = [box([-6, 19, -2], [5, 21, 2], "armor"),                                                   # pelvis bar
          yloft("armor", [(21, 0, 1.8, 2.4, 2.2, 0.5), (25, 0, 2, 2.6, 2.4, 0.6)]),                 # waist block
          yloft("armor", [(25, 0, 2.6, 3, 2.8, 0.8), (31, 0, 3.2, 3.4, 3, 1.0), (33, 0, 2.6, 3, 2.6, 0.8)]),
          xdrum(-5, 5, 19, 0, 1.4, "joint")]
    for k in range(3):
        ct.append(box([-3 + k, 32 - 2 * k, -4], [-3 + k, 33 - 2 * k, -4], "recess"))
        ct.append(box([2 - k, 32 - 2 * k, -4], [2 - k, 33 - 2 * k, -4], "recess"))                 # V panel
    for y in (27, 29):
        ct.append(box([-1, y, -4], [0, y, -4], "frame"))                                             # arched grille
    hd = [yloft("armor", [(33, 0, 1.4, 2.2, 1.8, 0.4), (36, 0, 1.6, 2.4, 2, 0.5), (37, 0, 1.2, 1.8, 1.4, 0.3)]),
          box([-1, 35, -3], [0, 35, -3], "glow"),
          box([-2, 37, 0], [-2, 38, 0], "frame"), box([-3, 39, 0], [-3, 39, 0], "frame"),
          box([1, 37, 0], [1, 38, 0], "frame"), box([2, 39, 0], [2, 39, 0], "frame")]               # V antennae
    lt = [yloft("armor", [(25, -3.5, 1.4, 2.6, 2.4, 0.4), (32, -3.8, 1.6, 2.8, 2.6, 0.5)])]
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 35, 0)),
            part("lt", "LT", lt, parent="ct", pivot=(-4, 29, 0))]


def leg():
    thigh = [yloft("armor", [(13, LX, 1.8, 2.2, 2, 0.4), (22, LX, 2, 2.4, 2.2, 0.5)])]
    shin = [yloft("armor", [(8, LX, 1.6, 2, 2.2, 0.4), (13, LX, 1.8, 2.2, 2.2, 0.4)])]
    tarsus = [yloft("armor", [(2, LX, 2.4, 3, 2.4, 0.6), (5, LX, 2, 2.6, 2.2, 0.5), (8, LX, 1.4, 1.8, 1.8, 0.4)])]  # boot
    foot = [yloft("armor", [(0, LX, 2.6, 5, 2.8, 0.6), (2, LX, 2.2, 3.4, 2.4, 0.5)])]
    for x in (-5, -3):
        foot.append(box([x, 0, -5], [x, 0, -4], "recess"))
    return [part("ll", "LL", thigh, pivot=(LX, 22, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 8, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    def shoulder(x0, x1):
        cx = (x0 + x1 + 1) / 2
        out = [yloft("armor", [(29, cx, (x1 - x0 + 1) / 2, 2.5, 2.5, 0.5), (33, cx, (x1 - x0 + 1) / 2, 2.5, 2.5, 0.5)])]
        for y in (30, 32):
            out.append(box([x0, y, -3], [x1, y, -3], "recess"))
        return out
    lfore = [yloft("armor", [(21, -8.5, 1.4, 1.6, 1.6, 0.4), (25, -8.5, 1.4, 1.6, 1.6, 0.4)])]
    lfore += [box([x, 18, -1], [x, 20, 1], "joint") for x in (-9, -8)]                               # fist
    lg, lm = tube(-10, 20, 0, -3, 0.8)                                                               # small laser
    la = [part("la", "LA", shoulder(-9, -6), parent="lt", pivot=(-7.5, 31, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("frame", [(25, -8, 1, 1.2, 1.2, 0.3), (29, -8, 1.1, 1.3, 1.3, 0.3)])],
               parent="la", pivot=(-8, 28, 0)),
          part("la_fore", "LA", lfore, parent="la_upper", pivot=(-8.5, 24, 0)),
          part("la_guns", "LA", lg, parent="la_fore", pivot=(-10, 20, -1))]
    rfore = [box([6, 21, -5], [9, 24, 1], "armor")]
    rfore += [box([x, 19, -4], [x, 20, -3], "joint") for x in (6, 7, 8)]                            # hand
    rg, rm = tube(8, 23, -4, -8, 0.8)                                                               # medium laser
    ra = [part("ra", "RA", shoulder(5, 8), parent="rt", pivot=(6.5, 31, 0), joint="shoulder"),
          part("ra_upper", "RA", [yloft("frame", [(25, 7.5, 1, 1.2, 1.2, 0.3), (29, 7, 1.1, 1.3, 1.3, 0.3)])],
               parent="ra", pivot=(7.5, 28, 0)),
          part("ra_fore", "RA", rfore, parent="ra_upper", pivot=(7.5, 23, -2)),
          part("ra_guns", "RA", rg, parent="ra_fore", pivot=(8, 23, -5))]
    return la + ra, lm, rm


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[2]))
    ar, lm, rm = arms()
    mz = {"LA": lm, "RA": rm}
    lift(bd + ar, 3, mz)
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], mz
