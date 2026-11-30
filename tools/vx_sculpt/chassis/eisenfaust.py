"""Eisenfaust EFT-4J, sculpted from the 3060 and 3085 line art.

Read off the art (~36 cells tall):
  a big bulbous round torso (21-33), the cockpit a dark slit with a toothed
  grille under it in the middle front; the AC/10 a long boxy rail laid over
  the top right of the torso, its bore at the front; the left forearm a
  heavy gun housing held level with the large laser barrel and the small
  laser under it; the right arm ends in a huge armoured fist; the two
  medium lasers under the chin; thick legs with spiked shins and heavy
  wedge feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "eisenfaust_eft4j"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/eisenfaust/Eisenfaust.jpg",
              "/mnt/project-files/voxel/references/eisenfaust/EFT-2_Eisenfaust.jpg"]
SIGNATURE = ("big bulbous torso with a slit cockpit and toothed grille, a long AC/10 rail laid over the top, a "
             "heavy level gun forearm on the left, a huge fist on the right, spiked thick legs")
FEATURES = [
    "big bulbous round torso",
    "cockpit a dark slit with a toothed grille under it in the middle front",
    "AC/10 a long boxy rail laid over the top right of the torso",
    "left forearm a heavy level gun housing: large laser barrel, small laser under it",
    "right arm ends in a huge armoured fist",
    "two medium lasers under the chin",
    "thick legs with spiked shins and heavy wedge feet",
]
PROPORTIONS = {"legs": 0.45}
ASSEMBLIES = ["hd", "ct_guns", "rt_gun", "la_guns"]

LX = -5


def body():
    ct = [yloft("armor", [(15, 0, 2.6, 3, 3, 0.9), (19, 0, 3, 3.2, 3.2, 1.0)]),                       # pelvis
          loft("y", [(19, disc(0, 0, 3)), (22, disc(0, 0, 4.6)), (29, disc(0, 0, 5)), (32, disc(0, 0, 4)),
                     (34, disc(0, 0, 2.4))], "armor"),
          xdrum(-6, 6, 17, 0, 1.8, "joint")]
    hd = [loft("y", [(25, disc(0, -2.5, 2.6)), (30, disc(0, -2.5, 2.6)), (31, disc(0, -2.5, 2))], "armor"),
          box([-2, 28, -6], [1, 28, -5], "glow")]                                                     # slit
    for x in (-2, 0):
        hd.append(box([x, 26, -6], [x, 26, -5], "frame"))                                            # toothed grille
    g = []
    for x in (-1, 1):
        g += tube(x, 23, -4, -7, 0.8)[0]                                                              # medium lasers
    g.insert(0, box([-2, 22, -5], [1, 24, -3], "frame"))
    lt = [yloft("armor", [(22, -4.5, 1.4, 3.6, 3.6, 0.5), (30, -5, 1.8, 3.8, 3.8, 0.7)])]
    rail = [box([2, 33, -10], [5, 35, 6], "armor"), box([3, 28, -2], [5, 32, 2], "frame")]          # AC/10 rail
    rail.append(erase([3, 34, -10], [4, 34, -10]))
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 28, -4)),
            part("ct_guns", "CT", g, parent="ct", pivot=(0, 23, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 27, 0)),
            part("rt_gun", "RT", rail, parent="rt", pivot=(3.5, 34, 0))], \
        {"CT": [-0.5, 23.5, -7.0], "RT": [3.5, 34.5, -10.0]}


def leg():
    thigh = [yloft("armor", [(11, LX, 2.8, 3.2, 3, 1.0), (16, LX, 3, 3.6, 3.4, 1.2)])]
    shin = [yloft("armor", [(3, LX, 2.6, 3.2, 3, 0.9), (11, LX, 2.8, 3.4, 3.2, 1.0)])]
    for y in (5, 7, 9):
        shin.append(box([-5, y, 3], [-5, y, 4], "frame"))                                             # spikes
    foot = [yloft("armor", [(0, LX, 3.2, 5.5, 3.6, 1.2), (3, LX, 2.6, 3.6, 2.8, 1.0)])]
    return [part("ll", "LL", thigh, pivot=(LX, 16, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    lfore = [zloft("armor", [(-5, -11, 24, 2.4, 2.8, 0.9), (3, -11, 24, 2.6, 3, 1.0)])]
    lg, lm = tube(-11, 25, -4, -12, 1.2)                                                            # large laser
    lg.insert(1, loft("z", [(-6, ring(-11, 25, 1.8)), (-5, ring(-11, 25, 1.8))], "frame"))
    lg += tube(-11, 22, -4, -8, 0.8)[0]                                                              # small laser
    lg.insert(0, box([-12, 21, -5], [-10, 26, -4], "frame"))
    la = [part("la", "LA", [ball(-9, 29, 0, 2.8, "armor")], parent="lt", pivot=(-8.5, 29, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("frame", [(24, -10.5, 1.4, 1.6, 1.6, 0.4), (28, -10, 1.4, 1.6, 1.6, 0.4)])],
               parent="la", pivot=(-10.5, 27, 0)),
          part("la_fore", "LA", lfore, parent="la_upper", pivot=(-11, 24, 0)),
          part("la_guns", "LA", lg, parent="la_fore", pivot=(-11, 23.5, -5))]
    fist = [box([8, 17, -4], [13, 22, 2], "armor")]
    for y in (18, 20):
        fist.append(box([8, y, -5], [13, y, -5], "joint"))                                           # knuckles
    ra = [part("ra", "RA", [ball(8, 29, 0, 2.8, "armor")], parent="rt", pivot=(7.5, 29, 0), joint="shoulder"),
          part("ra_upper", "RA", [yloft("frame", [(23, 10, 1.4, 1.6, 1.6, 0.4), (28, 9, 1.4, 1.6, 1.6, 0.4)])],
               parent="ra", pivot=(9.5, 27, 0)),
          part("ra_fore", "RA", [yloft("armor", [(21, 10.5, 2, 2.4, 2.4, 0.6), (25, 10.5, 2.2, 2.6, 2.6, 0.7)])] + fist,
               parent="ra_upper", pivot=(10.5, 23, 0))]
    return la + ra, lm


def parts(sheet):
    bd, mz = body()
    bd.insert(4, mirrored(bd[3]))
    ar, lm = arms()
    mz["LA"] = lm
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], mz
