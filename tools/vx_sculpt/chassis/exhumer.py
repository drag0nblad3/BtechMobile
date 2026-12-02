"""Exhumer EXR-2X, sculpted from the Technical Readout line art and the
MechWarrior: Dark Age figure.

Read off the art (~38 cells tall, front view):
  a broad flat yoke of an upper body (30-34) spread like wings, a row of
  five LRM 5 tubes along each wing; the cockpit a small faceted block in
  the top middle between two curved horn fins; the MRM 10 an octagonal
  block of tubes in the middle of the chest below it; curved horn fins on
  each shoulder; arms with a cuff at the elbow, an ER large laser barrel
  running down each forearm beside a clawed hand; thick angular thighs and
  heavy rounded boots.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "exhumer_exr2x"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/exhumer/Exhumer.jpg",
              "/mnt/project-files/voxel/references/exhumer/MWDA-SOL011-Exhumer-Sweetness.jpg"]
SIGNATURE = ("broad flat winged yoke with a row of LRM tubes on each wing, curved horn fins on the cockpit and "
             "shoulders, an octagonal MRM block mid chest, laser barrels down the forearms beside claws")
FEATURES = [
    "broad flat yoke of an upper body spread like wings",
    "row of five LRM 5 tubes along each wing",
    "cockpit a small faceted block in the top middle between two curved horn fins",
    "MRM 10 an octagonal block of tubes in the middle of the chest",
    "curved horn fins on each shoulder",
    "arms with an elbow cuff, an ER large laser barrel down each forearm beside a clawed hand",
    "thick angular thighs and heavy rounded boots",
]
PROPORTIONS = {"legs": 0.45}
ASSEMBLIES = ["hd", "ct_mrm", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -5


def horn(x, y, z, side):
    """Curved fin rising and leaning out: a sloped two-cell plate."""
    out = []
    for k in range(6):
        x0 = x + (k // 2) * side
        out.append(box([min(x0, x0 + side), y + k, z + k // 3], [max(x0, x0 + side), y + k, z + 3 - k // 4], "plate"))
    return out


def body():
    ct = [yloft("armor", [(16, 0, 2.8, 3.2, 3.2, 1.0), (20, 0, 3.2, 3.4, 3.4, 1.0)]),                 # pelvis
          yloft("armor", [(20, 0, 2.6, 3, 3, 0.8), (24, 0, 4, 3.8, 3.4, 1.4), (31, 0, 4.4, 4, 3.6, 1.4)]),
          xdrum(-6, 6, 18, 0, 1.8, "joint")]
    hd = [yloft("armor", [(31, 0, 1.6, 3, 2, 0.6), (34, 0, 1.6, 2.8, 2, 0.6), (35, 0, 1, 2, 1.4, 0.4)]),
          box([-1, 33, -4], [0, 33, -4], "glow")]
    hd += horn(-3, 33, -1, -1) + horn(2, 33, -1, 1)
    mrm = [loft("z", [(-5, disc(-0.5, 27, 2)), (-4, disc(-0.5, 27, 2))], "frame")]
    for x, y in [(-2, 28), (0, 28), (-1, 27), (-2, 26), (0, 26), (-1, 25), (-1, 29)]:
        mrm.append(erase([x, y, -5], [x, y, -5]))                                                  # MRM tubes
    lt = [yloft("armor", [(28, -7, 4.4, 3.6, 3.2, 1.0), (33, -7, 4.8, 3.8, 3.4, 1.2), (34, -6.5, 4, 3, 2.8, 1.0)])]
    lg = [box([-12, 31, -5], [-2, 33, -4], "frame")]
    for x in (-11, -9, -7, -5, -3):
        lg.append(erase([x, 32, -5], [x, 32, -5]))                                                  # LRM 5 row
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 33, 0)),
            part("ct_mrm", "CT", mrm, parent="ct", pivot=(-0.5, 27, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-7, 31, 0)),
            part("lt_gun", "LT", lg, parent="lt", pivot=(-7, 32, -5))], \
        {"CT": [-0.5, 27.5, -5.0], "LT": [-6.5, 32.5, -5.0], "RT": [6.5, 32.5, -5.0]}


def leg():
    thigh = [yloft("armor", [(11, LX, 2.8, 3.4, 3, 0.8), (17, LX, 3.2, 3.8, 3.4, 1.0)])]
    shin = [yloft("armor", [(3, LX, 2.6, 3.2, 3, 0.9), (11, LX, 2.6, 3.2, 3, 0.9)])]
    foot = [yloft("armor", [(0, LX, 3.4, 5.6, 3.6, 1.4), (3, LX, 2.8, 4, 3, 1.2)])]
    return [part("ll", "LL", thigh, pivot=(LX, 17, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [ball(-13, 31, 0, 3.2, "armor")] + horn(-13, 33, -1, -1)
    upper = [yloft("frame", [(25, -13, 1.8, 2, 2, 0.5), (31, -13, 1.8, 2, 2, 0.5)])]
    fore = [yloft("armor", [(18, -13, 2, 2.2, 2.2, 0.6), (25, -13, 2.4, 2.6, 2.6, 0.8)])]
    for x in (-14, -13, -12):
        fore.append(box([x, 15, -2], [x, 17, -1], "joint"))                                          # claw
    g = [loft("y", [(16, ring(-15.5, -1.5, 1.1)), (24, ring(-15.5, -1.5, 1.1))], "gun"),
         loft("y", [(15, ring(-15.5, -1.5, 1.6)), (16, ring(-15.5, -1.5, 1.6))], "frame"),
         erase([-16, 15, -2], [-16, 15, -2])]                                                          # ER large laser
    return [part("la", "LA", sh, parent="lt", pivot=(-12, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-13, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-13, 24, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-15.5, 20, -1.5))], [-15.5, 15.0, -1.5]


def parts(sheet):
    bd, mz = body()
    bd += [mirrored(p) for p in bd[3:]]
    la, m = arm()
    mz.update({"LA": m, "RA": [-m[0], m[1], m[2]]})
    ll = leg()
    return bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll], mz
