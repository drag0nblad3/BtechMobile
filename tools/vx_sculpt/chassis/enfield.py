"""Enfield END-6Q, sculpted from the TRO 3050 line art.

Read off the art (~40 cells tall):
  a tall rounded chest (24-34) with the cockpit a big dark bubble canopy
  on its top front and a whip antenna behind; two small laser ports below
  the canopy; rounded shoulder housings; a ribbed waist ring over a round
  hip ball with two round mesh grilles in its front; the right forearm a
  fat round LB 10-X barrel held level with a wide bore; the left forearm a
  fat rounded housing for the large pulse laser with a port in its end;
  thick rounded legs with big knee plates and heavy toed feet.
"""
from sculpt import ball, box, disc, erase, lift, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "enfield_end6q"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/enfield/Enfield.jpg",
              "/mnt/project-files/voxel/references/enfield/CCG_Crusade_Enfield.jpg"]
SIGNATURE = ("tall rounded chest with a big dark bubble canopy, round hip ball with mesh grilles, a fat level "
             "LB-X barrel right forearm and a fat rounded laser housing left, thick rounded legs")
FEATURES = [
    "tall rounded chest, cockpit a big dark bubble canopy on its top front, whip antenna behind",
    "two small laser ports below the canopy",
    "rounded shoulder housings",
    "ribbed waist ring over a round hip ball with two round mesh grilles",
    "right forearm a fat round LB 10-X barrel held level with a wide bore",
    "left forearm a fat rounded large pulse laser housing with a port in its end",
    "thick rounded legs, big knee plates, heavy toed feet",
]
PROPORTIONS = {"legs": 0.45}
ASSEMBLIES = ["hd", "ct_guns", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [loft("y", [(15, disc(0, 0, 2.6)), (17, disc(0, 0, 3.6)), (20, disc(0, 0, 3.6)), (22, disc(0, 0, 2.8))],
               "armor"),                                                                           # hip ball
          yloft("frame", [(22, 0, 3, 3.2, 3.2, 1.0), (24, 0, 3, 3.2, 3.2, 1.0)]),
          yloft("armor", [(24, 0, 3.2, 3.6, 3.6, 1.4), (31, 0, 3.6, 4, 3.8, 1.6), (34, 0, 2.8, 3, 3.4, 1.2)]),
          xdrum(-5, 5, 18, 0, 1.6, "joint")]
    for x in (-2, 1):
        ct.append(loft("z", [(-4, ring(x + 0.5, 18.5, 1.1)), (-3, ring(x + 0.5, 18.5, 1.1))], "recess"))  # grilles
    hd = [loft("y", [(29, disc(0, -2.5, 2.6)), (32, disc(0, -2.5, 3.2)), (35, disc(0, -2, 2.8)),
                     (37, disc(0, -1.5, 1.6))], "glow"),
          box([1, 36, 1], [1, 40, 1], "frame")]                                                       # antenna
    g = []
    for x in (-2, 1):
        g += tube(x + 0.5, 27, -3, -5, 0.8)[0]
    g.insert(0, box([-3, 26, -4], [2, 28, -3], "frame"))
    lt = [yloft("armor", [(24, -4, 1.6, 3.2, 3.2, 0.6), (33, -4.4, 2, 3.4, 3.4, 0.8)])]
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 32, -1.5)),
            part("ct_guns", "CT", g, parent="ct", pivot=(0, 27, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-4, 29, 0))], [-1.0, 27.5, -5.0]


def leg():
    thigh = [yloft("armor", [(12, LX, 2.6, 3, 3, 1.0), (18, LX, 2.8, 3.4, 3.2, 1.2)])]
    shin = [yloft("armor", [(3, LX, 2.4, 3, 2.8, 0.9), (12, LX, 2.8, 3.4, 3, 1.1)]),
            loft("z", [(-4, disc(-4.5, 11, 2.2)), (-3, disc(-4.5, 11, 2.4))], "plate")]               # knee plate
    foot = [yloft("armor", [(0, LX, 3, 5.6, 3.4, 1.1), (2, LX, 2.4, 3.6, 2.8, 0.8)]),
            erase([-5, 0, -6], [-5, 1, -3])]
    return [part("ll", "LL", thigh, pivot=(LX, 18, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    # left: fat rounded large pulse laser housing
    lfore = [zloft("armor", [(-6, -9.5, 23, 2.2, 2.4, 1.0), (-4, -9.5, 23, 2.6, 2.8, 1.2), (3, -9.5, 23, 2.6, 2.8, 1.2)])]
    lg, lm = tube(-10, 23, -5, -8, 1.2)                                                             # large pulse laser
    lg += [box([-11, 20, -6], [-9, 21, -4], "frame"), erase([-10, 20, -6], [-10, 20, -6])]      # medium laser
    la = [part("la", "LA", [ball(-8, 32, 0, 2.6, "armor")], parent="lt", pivot=(-7.5, 32, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("frame", [(24, -9, 1.4, 1.6, 1.6, 0.4), (31, -8.5, 1.5, 1.7, 1.7, 0.4)])],
               parent="la", pivot=(-9, 29, 0)),
          part("la_fore", "LA", lfore, parent="la_upper", pivot=(-9.5, 24, 0)),
          part("la_guns", "LA", lg, parent="la_fore", pivot=(-9.5, 23, -5))]
    # right: fat LB 10-X barrel forearm
    rfore = [loft("z", [(-3, disc(9.5, 24.5, 2.6)), (3, disc(9.5, 24.5, 2.8))], "armor")]
    rg, rm = tube(9.5, 24.5, -2, -12, 2.0)                                                          # LB 10-X
    rg.insert(1, loft("z", [(-12, ring(9.5, 24.5, 2.5)), (-10, ring(9.5, 24.5, 2.5))], "frame"))
    rg.append(erase([9, 24, -12], [10, 25, -11]))                                                   # wide bore
    ra = [part("ra", "RA", [ball(7, 32, 0, 2.6, "armor")], parent="rt", pivot=(6.5, 32, 0), joint="shoulder"),
          part("ra_upper", "RA", [yloft("frame", [(24, 8.5, 1.4, 1.6, 1.6, 0.4), (31, 7.5, 1.5, 1.7, 1.7, 0.4)])],
               parent="ra", pivot=(8.5, 29, 0)),
          part("ra_fore", "RA", rfore, parent="ra_upper", pivot=(9.5, 24.5, 0)),
          part("ra_guns", "RA", rg, parent="ra_fore", pivot=(9.5, 24.5, -5))]
    return la + ra, lm, rm


def parts(sheet):
    bd, cm = body()
    bd.append(mirrored(bd[3]))
    ar, lm, rm = arms()
    mz = {"CT": cm, "LA": lm, "RA": rm}
    lift(bd + ar, 2, mz)
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], mz
