"""Daimyo DMO-1K, sculpted from the TRO 3055 painting and the 3055
Upgrade line art.

Read off the art (~34 cells tall):
  a wide flat oval brim like a straw hat (24-27) around a domed cockpit
  pod with a window low in its front; the SRM 6 as a 2x3 hole panel on the
  front right of the brim; under the brim a round ball of a torso over a
  rounded hip skirt; the arms hung from ribbed joints under the brim: the
  left forearm the long smooth ER PPC barrel, the right a blocky forearm
  with two laser ports and a hand; short thick legs, blocky shins and
  two-pronged hoof feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "daimyo_dmo1k"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/daimyo/DMO-Daimyo.png",
              "/mnt/project-files/voxel/references/daimyo/3055u_Daimyo.jpg"]
SIGNATURE = ("wide flat oval brim like a straw hat around a domed cockpit, ball torso over a hip skirt, long ER "
             "PPC barrel left forearm, blocky right forearm with a hand, short legs on hoof feet")
FEATURES = [
    "wide flat oval brim like a straw hat around a domed cockpit pod",
    "cockpit window low in the front of the dome",
    "SRM 6 as a 2x3 hole panel on the front right of the brim",
    "round ball torso under the brim over a rounded hip skirt",
    "ribbed shoulder joints under the brim",
    "left forearm the long smooth ER PPC barrel",
    "right forearm blocky with two laser ports and a hand",
    "short thick legs, blocky shins, two-pronged hoof feet",
]
PROPORTIONS = {"legs": 0.4}
ASSEMBLIES = ["hd", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [loft("y", [(12, disc(0, 0, 2.6)), (14, disc(0, 0, 4)), (17, disc(0, 0, 4.2)), (19, disc(0, 0, 3.4))],
               "armor"),                                                                           # hip skirt
          loft("y", [(19, disc(0, -0.5, 3)), (21, disc(0, -0.5, 3.8)), (24, disc(0, -0.5, 3.8)),
                     (25, disc(0, -0.5, 3.2))], "armor"),                                          # ball torso
          xdrum(-5, 5, 14, 0, 1.6, "joint")]
    for x in (-2, 0, 2):
        ct.append(box([x, 18, -4], [x, 19, -4], "recess"))                                          # skirt ribs
    hd = [loft("y", [(23, disc(0, -0.5, 3)), (24, disc(0, -0.5, 3)), (26, disc(0, -0.5, 4.2)), (29, disc(0, -0.5, 4.2)), (32, disc(0, -0.5, 3.4)),
                     (34, disc(0, -0.5, 1.8))], "armor"),
          box([-2, 28, -5], [1, 30, -5], "glow")]                                                    # window
    lt = [yloft("armor", [(24, 0, 8.5, 6, 5.4, 4.0), (25, 0, 11, 8, 7, 5.6), (26, 0, 11.5, 8.4, 7.4, 5.8),
                          (27, 0, 9, 6.4, 5.8, 4.2)]),
          erase([0, 23, -10], [12, 28, 10]), erase([-3, 23, -4], [-1, 28, 2])]
    rt = mirrored(part("lt", "LT", lt, parent="ct", pivot=(-4.5, 26, 0)))
    g = [box([4, 25, -7], [6, 26, -6], "frame")]
    for x in (4, 5, 6):
        for y in (25, 26):
            g.append(erase([x, y, -7], [x, y, -7]))
    g.append(box([3, 25, -6], [7, 27, -5], "frame"))                                               # SRM 6 panel
    return [part("ct", "CT", ct, pivot=(0, 20, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 30, 0)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 26, 0)), rt,
            part("rt_gun", "RT", g, parent="rt", pivot=(5, 25.5, -6))], [5.5, 26.0, -7.0]


def leg():
    thigh = [yloft("armor", [(9, LX, 2.2, 2.6, 2.6, 0.7), (14, LX, 2.4, 2.8, 2.8, 0.8)])]
    shin = [yloft("armor", [(2, LX, 2.2, 2.8, 2.6, 0.6), (9, LX, 2.6, 3.2, 3, 0.8)])]
    foot = [yloft("armor", [(0, LX, 2.6, 5.5, 3, 1.0), (2, LX, 2, 3.5, 2.4, 0.7)]),
            erase([-5, 0, -7], [-5, 2, -3])]                                                       # hoof prongs
    return [part("ll", "LL", thigh, pivot=(LX, 14, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 9, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    rib = lambda x0, x1: [xdrum(x0, x1, 23, 0, 1.3, "joint")] + [box([x, 22, -2], [x, 24, 2], "recess")
                                                                for x in range(x0 + 1, x1, 2)]
    lg, lm = tube(-9, 18, 2, -10, 1.4)                                                              # ER PPC barrel
    la = [part("la", "LA", rib(-10, -6), parent="lt", pivot=(-8, 23, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("frame", [(18, -9, 1.3, 1.5, 1.5, 0.4), (23, -9, 1.4, 1.6, 1.6, 0.4)])],
               parent="la", pivot=(-9, 22, 0)),
          part("la_fore", "LA", [loft("z", [(-3, disc(-8.5, 18.5, 2)), (3, disc(-8.5, 18.5, 2))], "armor")],
               parent="la_upper", pivot=(-9, 18, 0)),
          part("la_guns", "LA", lg, parent="la_fore", pivot=(-9, 18, -4))]
    fore = [zloft("armor", [(-6, 9, 17.5, 1.8, 2.2, 0.5), (3, 9, 17.5, 1.8, 2.2, 0.5)])]
    for x in (8, 9, 10):
        fore.append(box([x, 14, -6], [x, 15, -4], "joint"))                                         # hand
    rg = [box([10, 18, -7], [11, 19, -6], "frame")]
    for y in (18, 19):
        rg.append(erase([11, y, -7], [11, y, -7]))                                                  # laser ports
    ra = [part("ra", "RA", rib(5, 9), parent="rt", pivot=(7, 23, 0), joint="shoulder"),
          part("ra_upper", "RA", [yloft("frame", [(18, 8.5, 1.3, 1.5, 1.5, 0.4), (23, 8.5, 1.4, 1.6, 1.6, 0.4)])],
               parent="ra", pivot=(8.5, 22, 0)),
          part("ra_fore", "RA", fore, parent="ra_upper", pivot=(9, 18, 0)),
          part("ra_guns", "RA", rg, parent="ra_fore", pivot=(10.5, 18.5, -6))]
    return la + ra, lm, [11.5, 18.5, -7.0]


def parts(sheet):
    bd, tm = body()
    ar, lm, rm = arms()
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], {"RT": tm, "LA": lm, "RA": rm}
