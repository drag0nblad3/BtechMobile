"""Eris ERS-2H, sculpted from the Gil Clan line art.

Read off the art (~40 cells tall):
  a wide boxy torso (25-32) split by a raised cockpit ridge up its middle,
  a round sensor eye on top of the ridge and two short blades behind it;
  a side box either side with a slot of three tubes in its front (the
  Streak SRM 6 on the left) and a round hatch on its top; tall upright
  shoulder pauldrons; the right forearm a long Heavy PPC barrel with a
  ringed muzzle, the left a blocky forearm with the two ER medium lasers
  and a hand; long slim legs, flat plated thighs, slim shins and long
  pointed feet with a heel spur.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "eris_ers2h"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/eris/Eris_RGilClan_v18.png"]
SIGNATURE = ("wide boxy torso split by a raised cockpit ridge with a sensor eye, three-tube slots in the side "
             "boxes, tall upright pauldrons, a long Heavy PPC right forearm, long slim legs on pointed feet")
FEATURES = [
    "wide boxy torso split by a raised cockpit ridge up its middle",
    "round sensor eye on top of the ridge, two short blades behind",
    "side box either side with a slot of three tubes in front, Streak SRM 6 on the left",
    "round hatch on top of each side box",
    "tall upright shoulder pauldrons",
    "right forearm a long Heavy PPC barrel with a ringed muzzle",
    "left forearm blocky with the two ER medium lasers and a hand",
    "long slim legs: flat plated thighs, slim shins, long pointed feet with a heel spur",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "lt_gun", "la_guns", "ra_guns"]

LX = -3.5


def body():
    ct = [yloft("armor", [(18, 0, 2.2, 2.6, 2.4, 0.7), (22, 0, 2.4, 2.8, 2.6, 0.8)]),                 # pelvis
          yloft("armor", [(22, 0, 2, 2.6, 2.4, 0.6), (25, 0, 2.6, 3, 2.8, 0.8), (32, 0, 2.6, 3, 2.8, 0.8)]),
          xdrum(-4.5, 4.5, 20, 0, 1.4, "joint")]
    hd = [yloft("armor", [(24, 0, 1.2, 4.6, 2, 0.4), (30, 0, 1.6, 5.6, 2, 0.5), (34, 0, 1.4, 4.6, 2, 0.4), (35, 0, 1, 3.4, 1.6, 0.3)]),
          box([-1, 30, -6], [0, 31, -6], "glow"),
          loft("z", [(-4, disc(-0.5, 36, 1)), (0, disc(-0.5, 36, 1))], "frame"),                    # sensor eye
          box([-2, 34, 1], [-2, 37, 2], "plate"), box([1, 34, 1], [1, 37, 2], "plate")]             # blades
    hd.append(erase([-1, 36, -4], [-1, 36, -4]))
    lt = [box([-7, 25, -4], [-2, 31, 3], "armor"),
          loft("y", [(31, disc(-4.5, 0, 1.6)), (32, disc(-4.5, 0, 1.6))], "frame")]                # top hatch
    lg = [box([-7, 27, -5], [-3, 28, -5], "frame")]
    for x in (-6, -5, -4):
        lg.append(erase([x, 27, -5], [x, 27, -5]))                                                  # tube slot
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 31, -2)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 28, 0)),
            part("lt_gun", "LT", lg, parent="lt", pivot=(-5, 27.5, -5))], [-4.5, 27.5, -5.0]


def leg():
    thigh = [yloft("armor", [(13, LX, 1.8, 2.8, 2, 0.4), (20, LX, 2, 3, 2.2, 0.5)])]
    shin = [yloft("armor", [(3, LX, 1.2, 1.6, 1.6, 0.3), (13, LX, 1.4, 1.8, 1.8, 0.4)]),
            xdrum(-5, -2, 13, 0, 1.2, "joint")]
    foot = [yloft("armor", [(0, LX, 1.8, 6, 2.2, 0.5), (2, LX, 1.2, 3, 1.4, 0.3)]),
            box([-4, 0, 3], [-3, 0, 4], "joint")]                                                   # heel spur
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    def pauldron(x0, x1):
        return [box([x0, 28, -2], [x1, 35, 2], "armor"), xdrum(min(x0, x1) - 0, max(x0, x1), 29, 0, 1.4, "joint")]
    lfore = [box([-10, 20, -5], [-7, 23, 1], "armor")]
    lfore += [box([x, 18, -4], [x, 19, -3], "joint") for x in (-10, -9, -8)]                        # hand
    lg = [box([-10, 21, -6], [-7, 22, -6], "frame"), erase([-9, 21, -6], [-9, 21, -6]),
          erase([-7, 21, -6], [-7, 21, -6])]                                                        # ER medium lasers
    la = [part("la", "LA", pauldron(-9, -7), parent="lt", pivot=(-8, 30, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("frame", [(23, -8.5, 1, 1.2, 1.2, 0.3), (28, -8.5, 1.1, 1.3, 1.3, 0.3)])],
               parent="la", pivot=(-8.5, 27, 0)),
          part("la_fore", "LA", lfore, parent="la_upper", pivot=(-8.5, 22, -2)),
          part("la_guns", "LA", lg, parent="la_fore", pivot=(-8.5, 21.5, -6))]
    rfore = [zloft("armor", [(-5, 8, 21.5, 1.6, 1.8, 0.5), (1, 8, 21.5, 1.6, 1.8, 0.5)])]
    g, m = tube(8, 21, -3, -13, 1.2)                                                                # Heavy PPC
    for z in (-11, -6):
        g.insert(1, loft("z", [(z - 1, ring(8, 21, 1.7)), (z, ring(8, 21, 1.7))], "frame"))
    ra = [part("ra", "RA", pauldron(6, 8), parent="rt", pivot=(7, 30, 0), joint="shoulder"),
          part("ra_upper", "RA", [yloft("frame", [(23, 8, 1, 1.2, 1.2, 0.3), (28, 7.5, 1.1, 1.3, 1.3, 0.3)])],
               parent="ra", pivot=(8, 27, 0)),
          part("ra_fore", "RA", rfore, parent="ra_upper", pivot=(8, 22, 0)),
          part("ra_guns", "RA", g, parent="ra_fore", pivot=(8, 21, -6))]
    return la + ra, [-8.5, 21.5, -6.0], m


def parts(sheet):
    bd, tm = body()
    bd.append(mirrored(bd[2]))
    ar, lm, rm = arms()
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], {"LT": tm, "LA": lm, "RA": rm}
