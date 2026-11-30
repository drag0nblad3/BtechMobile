"""Eagle EGL-1M, sculpted from the TRO 3058 line art.

Read off the art (~40 cells tall):
  a compact round torso (24-34) with a domed top, the cockpit a dark visor
  band across its upper front, two thin antennae
  on top; a ribbed waist ring over a boxy pelvis; ribbed round shoulder
  drums either side; the right forearm a long ribbed ER large laser barrel
  held level from a round elbow, the left arm a boxy forearm with a small
  laser pod beside a jointed hand; long legs with round hip and knee
  discs, boxy thighs, slim hocks and long tread-plated feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "eagle_egl1m"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/eagle/Eagle.jpg"]
SIGNATURE = ("compact domed torso with a visor band and antennae, ribbed shoulder drums, a long ribbed ER "
             "large laser right forearm, boxy left forearm with a hand, long legs on tread-plated feet")
FEATURES = [
    "compact round torso with a domed top",
    "cockpit a dark visor band across the upper front",
    "two thin antennae on top",
    "ribbed waist ring over a boxy pelvis",
    "ribbed round shoulder drums",
    "right forearm a long ribbed ER large laser barrel held level",
    "left arm a boxy forearm with a small laser pod beside a jointed hand",
    "reverse-jointed legs: round hip and knee discs, boxy thighs, slim hocks, tread-plated feet",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "la_guns", "ra_guns"]

LX = -4


def body():
    ct = [yloft("armor", [(18, 0, 2.8, 3, 3, 0.8), (22, 0, 3, 3.2, 3.2, 0.9)]),                       # pelvis
          yloft("frame", [(22, 0, 3, 3.4, 3.4, 1.0), (24, 0, 3, 3.4, 3.4, 1.0)]),                     # waist ring
          loft("y", [(24, disc(0, 0, 3.8)), (31, disc(0, 0, 4)), (33, disc(0, 0, 3.4)), (35, disc(0, 0, 2))],
               "armor"),
          xdrum(-5, 5, 20, 0, 1.6, "joint")]
    for x in (-3, -1, 1):
        ct.append(box([x, 22, -4], [x, 24, -4], "recess"))
    ct += [box([0, 35, 0], [0, 39, 0], "frame"), box([1, 35, 0], [1, 38, 0], "frame")]               # antennae
    hd = [loft("y", [(29, disc(0, -1.2, 3.6)), (32, disc(0, -1.2, 3.6)), (34, disc(0, -1.2, 2.4))], "armor"),
          box([-3, 31, -5], [2, 31, -4], "glow")]                                                     # visor band
    lt = [yloft("armor", [(25, -4, 1.4, 3, 3, 0.5), (32, -4.2, 1.6, 3.2, 3.2, 0.6)])]
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 32, -2)),
            part("lt", "LT", lt, parent="ct", pivot=(-4, 29, 0))]


def leg():
    hip = xdrum(-7, -5, 19, 0, 2, "joint")
    thigh = [yloft("armor", [(13, LX, 2, 2.8, 2.4, 0.5), (19, LX, 2.2, 3, 2.6, 0.6)]), hip]
    shin = [yloft("armor", [(7, LX, 1.6, 2.2, 2.8, 0.5), (13, LX, 2, 2.4, 2.8, 0.5)]),
            xdrum(-6.5, -5, 13, 0, 1.6, "joint")]                                                     # knee disc
    tarsus = [yloft("frame", [(3, LX, 1.3, 1.5, 1.5, 0.4), (7, LX, 1.5, 1.7, 1.7, 0.4)])]
    foot = [yloft("armor", [(0, LX, 2.6, 6, 3, 0.6), (2, LX, 2, 3.6, 2.4, 0.5)])]
    for z in (-5, -3, -1, 1):
        foot.append(box([-6, 0, z], [-2, 0, z], "recess"))                                          # tread plate
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 7, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    def shoulder(x0, x1):
        sh = [xdrum(x0, x1, 31, 0, 2.6, "joint")]
        for x in range(x0 + 1, x1, 2):
            sh.append(box([x, 28, -2], [x, 28, 2], "recess"))
        return sh
    # left: boxy forearm, small laser pod and hand
    lfore = [yloft("armor", [(21, -9, 1.6, 1.8, 1.8, 0.4), (25, -9, 1.6, 1.8, 1.8, 0.4)])]
    for x in (-10, -9, -8):
        lfore.append(box([x, 18, -1], [x, 20, 0], "joint"))                                         # hand
    lg, lm = tube(-11, 21, -1, -3, 0.8)                                                             # ER small laser
    lg.insert(0, box([-12, 20, -1], [-11, 22, 1], "frame"))
    la = [part("la", "LA", shoulder(-10, -6), parent="lt", pivot=(-8, 31, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("frame", [(25, -9, 1.2, 1.4, 1.4, 0.3), (29, -9, 1.2, 1.4, 1.4, 0.3)]),
                                  xdrum(-10.5, -7.5, 25, 0, 1.6, "joint")], parent="la", pivot=(-9, 28, 0)),
          part("la_fore", "LA", lfore, parent="la_upper", pivot=(-9, 24, 0)),
          part("la_guns", "LA", lg, parent="la_fore", pivot=(-11, 21, -1))]
    # right: long ribbed ER large laser barrel from the elbow
    rfore = [xdrum(6.5, 9.5, 24, 0, 1.8, "joint"), zloft("armor", [(-2, 8, 24, 1.6, 1.6, 0.4), (2, 8, 24, 1.6, 1.6, 0.4)])]
    rg, rm = tube(8, 24, -1, -12, 1.2)                                                              # ER large laser
    for z in (-4, -7, -10):
        rg.insert(1, loft("z", [(z - 1, ring(8, 24, 1.5)), (z, ring(8, 24, 1.5))], "frame"))
    ra = [part("ra", "RA", shoulder(5, 9), parent="rt", pivot=(7, 31, 0), joint="shoulder"),
          part("ra_upper", "RA", [yloft("frame", [(25, 8, 1.2, 1.4, 1.4, 0.3), (29, 8, 1.2, 1.4, 1.4, 0.3)])],
               parent="ra", pivot=(8, 28, 0)),
          part("ra_fore", "RA", rfore, parent="ra_upper", pivot=(8, 24, 0)),
          part("ra_guns", "RA", rg, parent="ra_fore", pivot=(8, 24, -4))]
    return la + ra, lm, rm


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[2]))
    ar, lm, rm = arms()
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], {"LA": lm, "RA": rm}
