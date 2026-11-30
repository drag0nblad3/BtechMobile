"""Cossack C-SK1, sculpted from the 3075 line art.

Read off the art (~40 cells tall, three-quarter rear view):
  a tall flared cockpit like an upturned flowerpot, narrow at its root and
  wide and domed at the top, a dark visor band round the top front; a
  faceted chest (25-32) with the six SRM tubes in a 2x3 block on its front
  left, a small laser barrel jutting out of each side torso; a ribbed waist
  ring over a big pelvis block; long thin arms with round elbow joints,
  boxy forearms, three-fingered hands, the medium laser under the left
  wrist; long thin reverse-jointed legs with disc joints and long wedge
  feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "cossack_csk1"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/cossack/Cossack.jpg"]
SIGNATURE = ("tall flared flowerpot cockpit with a visor band round the top, faceted chest with a 2x3 SRM block, "
             "small lasers jutting from the sides, long thin arms and reverse-jointed legs on wedge feet")
FEATURES = [
    "tall flared cockpit like an upturned flowerpot, dark visor band round the top",
    "faceted chest with the six SRM tubes in a 2x3 block on the front left",
    "small laser barrel jutting out of each side torso",
    "ribbed waist ring over a big pelvis block",
    "long thin arms, round elbows, boxy forearms, three-fingered hands",
    "medium laser under the left wrist",
    "long thin reverse-jointed legs with disc joints and long wedge feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ct_srm", "lt_gun", "rt_gun", "la_guns"]

LX = -3.5


def body():
    ct = [yloft("armor", [(17, 0, 3, 3.2, 3.2, 1.0), (21, 0, 3.2, 3.4, 3.4, 1.0)]),                 # pelvis
          yloft("frame", [(21, 0, 2.6, 2.8, 2.8, 0.8), (23, 0, 2.6, 2.8, 2.8, 0.8)]),               # waist ring
          yloft("armor", [(23, 0, 3, 3.6, 3, 1.4), (28, 0, 3, 4, 3.4, 1.4), (32, 0, 2.6, 3.2, 3, 1.0)]),
          xdrum(-5, 5, 19, 0, 1.4, "joint")]
    for y in (21, 23):
        ct.append(box([-3, y, -3], [2, y, -3], "recess"))
    hd = [yloft("armor", [(31, 0, 1.3, 1.5, 1.5, 0.3), (33, 0, 1.7, 1.9, 1.9, 0.5), (35, 0, 2.3, 2.5, 2.5, 0.7),
                          (37, 0, 3, 3.2, 3.2, 1.0), (39, 0, 3.8, 4, 4, 1.3), (40, 0, 3.4, 3.6, 3.6, 1.6),
                          (41, 0, 2.2, 2.4, 2.4, 1.0)]),
          box([-3, 39, -5], [2, 39, -5], "glow")]                                                  # visor band
    srm = [box([-5, 25, -5], [-1, 31, -3], "frame")]
    for x in (-4, -2):
        for y in (26, 28, 30):
            srm.append(erase([x, y, -5], [x, y, -5]))                                            # SRM 6 tubes
    lt = [yloft("armor", [(24, -3.5, 1.8, 3.2, 2.8, 0.8), (31, -3.8, 2, 3.4, 3, 0.8)])]
    g = [box([-6, 27, -3], [-5, 29, 0], "frame"), box([-6, 28, -6], [-6, 28, -3], "frame")]     # small laser
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 35, 0)),
            part("ct_srm", "CT", srm, parent="ct", pivot=(-2, 26, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-4, 28, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-6, 28, -3))], [-5.5, 28.5, -6.0]


def leg():
    thigh = [yloft("armor", [(13, LX, 1.8, 2.4, 2.2, 0.6), (19, LX, 2.2, 2.6, 2.4, 0.7)]),
             xdrum(-6, -5, 18, 0, 1.4, "joint")]
    shin = [yloft("armor", [(7, LX, 1.4, 1.8, 2.4, 0.4), (13, LX, 1.8, 2, 2.4, 0.5)]),
            xdrum(-5.5, -4.5, 13, 0, 1.3, "joint")]                                               # knee disc
    tarsus = [yloft("frame", [(3, LX, 1.1, 1.2, 1.2, 0.3), (7, LX, 1.3, 1.4, 1.4, 0.4)]),
              xdrum(-5, -4, 3, 0, 1, "joint")]
    foot = [yloft("armor", [(0, LX, 1.8, 6, 2, 0.5), (2, LX, 1.4, 4, 1.6, 0.4)])]
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 7, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-8, -6, 30, 0, 1.8, "joint")]
    upper = [yloft("armor", [(24, -9, 1.2, 1.4, 1.4, 0.3), (30, -9, 1.4, 1.6, 1.6, 0.4)]),
             xdrum(-10, -8, 24, 0, 1.2, "joint")]                                                 # elbow
    fore = [yloft("armor", [(18, -9, 1.6, 1.8, 1.8, 0.5), (23, -9, 1.8, 2, 2, 0.6)])]
    for x in (-10, -9, -8):
        fore.append(box([x, 15, -1], [x, 17, -1], "joint"))                                       # fingers
    g, m = tube(-9, 18, -1, -3, 0.8)                                                              # medium laser
    return [part("la", "LA", sh, parent="lt", pivot=(-7, 30, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-9, 29, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-9, 23, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-9, 18, -2))], m


def parts(sheet):
    bd, tm = body()
    bd += [mirrored(p) for p in bd[3:]]
    la, am = arm()
    ra = [mirrored(p) for p in la[:3]]
    ll = leg()
    flip = lambda v: [-v[0], v[1], v[2]]  # noqa: E731
    return (bd + la + ra + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": flip(tm), "LA": am, "CT": [-2.5, 28.5, -5.0]})
