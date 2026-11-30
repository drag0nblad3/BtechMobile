"""Glass Spider 4, sculpted from the 3055 Upgrade line art and two painted
plates.

Read off the art (~38 cells tall):
  a big flat saucer dish (36-37) carried over a compact torso (24-35); the
  cockpit a ribbed canopy in the middle front, a side panel with a long slot
  either side of it; the arms are long rectangular HAG 20 barrels hung from
  the shoulders and held down and forward; the right side torso carries the
  small laser ports; reverse-jointed legs: thick thighs, heavy lower legs
  with three round holes in their outer plates, slim hocks and wide feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "glass_spider_4"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/glass_spider/Glass_Spider_RGilClan_v13.png",
              "/mnt/project-files/voxel/references/glass_spider/3055U_Glass_Spider.jpg",
              "/mnt/project-files/voxel/references/glass_spider/Glass_Spider_%28Galahad%29.png"]
SIGNATURE = ("big flat saucer dish over a compact torso with a ribbed canopy, long rectangular HAG barrel arms "
             "hung from the shoulders, heavy reverse-jointed legs with round-holed plates")
FEATURES = [
    "big flat saucer dish over the torso",
    "compact torso with a ribbed canopy in the middle front",
    "side panel with a long slot either side of the canopy",
    "arms are long rectangular HAG 20 barrels hung from the shoulders",
    "small laser ports in the right side torso",
    "reverse-jointed legs: thick thighs, heavy lower legs with three round holes, wide feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ct_dish", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(18, 0, 2.6, 3, 3, 0.8), (22, 0, 3, 3.4, 3.4, 1.0)]),                    # pelvis
          yloft("armor", [(22, 0, 2.8, 3.6, 3.4, 1.0), (27, 0, 3.4, 4.6, 4, 1.4), (33, 0, 3.4, 4.6, 4, 1.4),
                          (35, 0, 3, 4, 3.6, 1.2)]),
          xdrum(-6, 6, 20, 0, 1.6, "joint")]
    hd = [yloft("armor", [(27, 0, 1.6, 5.4, 0, 0.5), (34, 0, 1.6, 5.4, 0, 0.5)]),
          box([-1, 29, -6], [0, 33, -6], "glow")]
    for y in (30, 32):
        hd.append(box([-1, y, -6], [0, y, -6], "frame"))                     # canopy ribs
    dish = [loft("y", [(35, disc(0, 0, 2)), (36, disc(0, 0, 9.5)), (37, disc(0, 0, 9))], "plate"),
            loft("y", [(37, disc(0, -1, 2.6)), (38, disc(0, -1, 2))], "frame")]
    lt = [yloft("armor", [(25, -5, 2, 3.8, 3.4, 1.0), (33, -5.4, 2.4, 4.2, 3.6, 1.2)])]
    for y in (29, 30):
        lt.append(box([-7, y, -5], [-3, y, -5], "recess"))                   # side slot
    g = [box([3, 24, -5], [7, 28, -4], "plate")]
    for x, y in [(4, 25), (6, 25), (5, 27)]:
        g.append(erase([x, y, -5], [x, y, -5]))                              # ER small laser ports
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 31, -4)),
            part("ct_dish", "CT", dish, parent="ct", pivot=(0, 36, 0)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 29, 0)),
            part("rt_gun", "RT", g, parent="rt", pivot=(5, 26, -4.5))], [4.5, 25.5, -5.0]


def leg():
    thigh = [yloft("armor", [(14, LX, 2.4, 3, 3, 0.8), (20, LX, 2.8, 3.4, 3.2, 1.0)])]
    shin = [yloft("armor", [(7, LX, 2.6, 3.4, 3.4, 1.0), (14, LX, 2.8, 3.6, 3.4, 1.0)]),
            xdrum(-7.5, -7, 10.5, 0, 2.4, "plate")]                                              # outer plate
    for y, z in [(12, -1), (10, 1), (9, -1)]:
        shin.append(erase([-8, y, z], [-8, y, z]))                           # round holes
    tarsus = [yloft("armor", [(3, LX, 2, 2.4, 2.2, 0.6), (7, LX, 2.2, 2.6, 2.4, 0.7)])]
    foot = [yloft("armor", [(0, LX, 3, 6, 3, 0.9), (2, LX, 2.4, 4, 2.4, 0.6), (3, LX, 1.8, 2.4, 2, 0.4)])]
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 14, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 7, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-10, -8, 31, 0, 2, "joint")]
    upper = [yloft("armor", [(25, -11, 1.6, 1.8, 1.8, 0.4), (32, -11, 1.8, 2, 2, 0.5)])]
    fore = [zloft("armor", [(-4, -11, 23, 2, 2.2, 0.4), (3, -11, 23, 2, 2.2, 0.4)])]
    g = [box([-13, 21, -18], [-10, 24, -3], "armor"), box([-13, 20, -12], [-10, 20, -6], "frame")]
    g.append(erase([-12, 22, -18], [-11, 23, -17]))                          # HAG 20 bore
    for z in (-15, -13, -11):
        g.append(box([-13, 23, z], [-13, 23, z], "recess"))                  # side vents
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11, 24, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11.5, 23, -6))], [-11.5, 22.5, -18.0]


def parts(sheet):
    bd, tm = body()
    bd.insert(4, mirrored(bd[3]))
    la, m = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"RT": tm, "LA": m, "RA": [-m[0], m[1], m[2]]})
