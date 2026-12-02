"""Cobra CBR-02, sculpted from the Recognition Guide line art and the
painted miniature.

Read off the art (~38 cells tall, front view):
  a compact chest (24-32) with a round port in its middle, a plated pelvis
  shield with a round disc below it; the cockpit a tall knight's helm on
  top, a crest up its middle, a slit visor and a dotted breather; a
  louvred pack standing up behind the helm; big rounded shoulder domes;
  the forearms are fat round LRM 15 drums, a ring of tubes in each face,
  a medium laser on top; legs in a wide stance, heavy shins with a round
  port on the outer side, two-toed wedge feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "cobra_cbr02"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/cobra/Cobra.jpg",
              "/mnt/project-files/voxel/references/cobra/Cobra_henricksen_bwc_sbwab.jpg"]
SIGNATURE = ("knight's-helm cockpit with a louvred pack behind, big shoulder domes, fat round LRM drum "
             "forearms with ringed tube faces, wide-stance legs on two-toed wedge feet")
FEATURES = [
    "compact chest with a round port in the middle",
    "plated pelvis shield with a round disc",
    "cockpit a tall knight's helm: crest, slit visor, dotted breather",
    "louvred pack standing up behind the helm",
    "big rounded shoulder domes",
    "forearms are fat round LRM 15 drums with a ring of tubes in each face, medium laser on top",
    "wide-stance legs, heavy shins with a round port on the outer side, two-toed wedge feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ct_pack", "la_housing", "ra_housing", "la_guns", "ra_guns"]

LX = -7


def body():
    ct = [yloft("armor", [(16, 0, 2.6, 3, 3, 0.9), (20, 0, 3.2, 3.4, 3.4, 1.1)]),                  # pelvis
          yloft("armor", [(20, 0, 2.4, 3.8, 3.4, 1.0), (25, 0, 3.8, 4.8, 4, 1.8), (30, 0, 4.4, 4.6, 4, 2.0),
                          (32, 0, 3.6, 3.8, 3.4, 1.4)]),
          xdrum(-6, 6, 18, 0, 1.8, "joint"),
          box([-2, 17, -4], [1, 22, -4], "plate"),                                                # pelvis shield
          loft("z", [(-6, ring(0, 27.5, 1.2)), (-5, ring(0, 27.5, 1.2))], "frame")]              # chest port
    ct.append(loft("z", [(-5, disc(0, 19, 1.2)), (-4, disc(0, 19, 1.2))], "frame"))              # pelvis disc
    hd = [yloft("armor", [(30, 0, 1.4, 5.4, 1, 0.5), (33, 0, 1.8, 5.4, 1, 0.6), (36, 0, 1.8, 5, 1, 0.6), (38, 0, 1.2, 4, 1, 0.4)]),
          box([-1, 37, -5], [0, 40, -1], "plate"),                                                  # crest
          box([-2, 35, -6], [1, 35, -6], "glow")]
    for x, y in [(-2, 32), (0, 32), (-1, 33), (1, 33), (-1, 31)]:
        hd.append(erase([x, y, -6], [x, y, -6]))                                                 # breather
    pack = [box([-4, 31, 0], [3, 37, 3], "armor")]
    for y in (32, 34, 36):
        pack.append(box([-5, y, 0], [-5, y, 2], "recess"))
        pack.append(box([4, y, 0], [4, y, 2], "recess"))                                          # louvres
    lt = [yloft("armor", [(23, -4.5, 2, 3.4, 3.2, 1.0), (28, -5, 2.4, 4, 3.6, 1.2), (31, -4.8, 2, 3.4, 3.2, 1.0)])]
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 33, -2)),
            part("ct_pack", "CT", pack, parent="ct", pivot=(0, 34, 1.5))]


def leg():
    thigh = [yloft("armor", [(12, LX, 2.6, 3, 3, 0.9), (16, -5.8, 2.8, 3.3, 3.2, 1.0), (19, -4.5, 2.8, 3.3, 3.2, 1.0)])]
    shin = [yloft("armor", [(3, LX - 0.5, 2.8, 3.6, 3.2, 1.0), (8, LX - 0.5, 3.2, 3.8, 3.6, 1.2),
                            (12, LX, 2.8, 3.4, 3.2, 1.0)]),
            box([-10, 3, -3], [-5, 3, 2], "joint"),                                                # ankle band
            xdrum(-11, -10, 8, 0, 1.4, "frame")]                                                # side port
    foot = [yloft("armor", [(0, -7.5, 3, 6.5, 3, 1.0), (2, -7.5, 2.4, 4, 2.6, 0.7)]),
            erase([-8, 0, -10], [-8, 1, -3])]                                                      # two toes
    return [part("ll", "LL", thigh, pivot=(-4.5, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(-7.5, 2, 0), joint="ankle")]


def arm():
    sh = [ball(-9.5, 31, -0.5, 3.6, "armor")]                                                           # shoulder dome
    upper = [yloft("frame", [(25, -12, 1.4, 1.6, 1.6, 0.4), (30, -11.5, 1.6, 1.8, 1.8, 0.4)])]
    wrist = [yloft("frame", [(24, -12, 1.4, 1.4, 1.4, 0.3), (26, -11.8, 1.4, 1.4, 1.4, 0.3)])]
    drum = [loft("z", [(-6, disc(-13, 24, 2.6)), (-5, disc(-13, 24, 3.2)), (2, disc(-13, 24, 3.2)),
                       (3, disc(-13, 24, 2.4))], "armor")]
    g = [loft("z", [(-7, disc(-13, 24, 2.8)), (-6, disc(-13, 24, 2.8))], "frame")]
    for dx, dy in [(-2, 0), (2, 0), (0, 2), (0, -2), (-1, 1), (1, 1), (-1, -1), (1, -1), (0, 0)]:
        g.append(erase([-13 + dx, 24 + dy, -7], [-13 + dx, 24 + dy, -7]))                        # LRM tubes
    las, m = tube(-13, 28, -3, -7, 0.8)                                                          # medium laser
    g += las
    return [part("la", "LA", sh, parent="lt", pivot=(-8.5, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11.5, 29, 0)),
            part("la_fore", "LA", wrist, parent="la_upper", pivot=(-12, 25, 0)),
            part("la_housing", "LA", drum, parent="la_fore", pivot=(-13, 24, 0)),
            part("la_guns", "LA", g, parent="la_housing", pivot=(-13, 24, -6))], [-12.5, 24.5, -7.0]


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[1]))
    la, m = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LA": m, "RA": [-m[0], m[1], m[2]]})
