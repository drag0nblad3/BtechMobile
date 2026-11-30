"""Blade BLD-7R, sculpted from the TRO 3085 Supplemental line art and the
BLD-XR art.

Read off the art (~40 cells tall with the feed):
  a boxy torso (21-33) faced with X-braced panels, vents under them; the
  cockpit a raised block on top in the middle with a big hex window; the
  right arm a rotary autocannon, a four-barrel cluster with a perforated
  collar on a round housing, small laser barrels above and below, its ammo
  feed a segmented tube arching from the shoulder over onto the torso back;
  the left arm a plain arm with a big hand; blocky thighs, long ribbed shins
  with angled vents, wide two-toed feet with a heel.
"""
import math

from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "blade_bld7r"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/blade/Blade_TRO3085S.png",
              "/mnt/project-files/voxel/references/blade/BLD-XR_Blade.jpg"]
SIGNATURE = ("boxy X-panelled torso with a raised hex-window cockpit, rotary autocannon right arm fed by a "
             "segmented ammo tube arching over the shoulder, a big left hand")
FEATURES = [
    "boxy torso faced with X-braced panels, vents under them",
    "raised cockpit block on top in the middle with a big hex window",
    "right arm rotary autocannon: four-barrel cluster, perforated collar, laser barrels above and below",
    "segmented ammo feed arching from the right shoulder onto the torso back",
    "plain left arm with a big hand",
    "blocky thighs, long ribbed shins with angled vents",
    "wide two-toed feet with a heel",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ra_feed", "ra_guns"]

LX = -4.5


def x_panel(x0, y0, z):
    """Raised 4x4 panel with a dark X brace across it."""
    return [box([x0, y0, z], [x0 + 3, y0 + 3, z], "plate")] + \
           [box([x0 + i, y0 + i, z], [x0 + i, y0 + i, z], "recess") for i in range(4)] + \
           [box([x0 + 3 - i, y0 + i, z], [x0 + 3 - i, y0 + i, z], "recess") for i in range(4)]


def body():
    ct = [yloft("armor", [(17, 0, 2.5, 3, 3, 0.8), (21, 0, 3, 3.5, 3.5, 1.0)]),                # pelvis
          yloft("armor", [(21, 0, 3, 4, 3.5, 0.8), (32, 0, 3, 4.5, 4, 0.8), (33, 0, 2.6, 4, 3.5, 0.6)]),
          xdrum(-6, 6, 19, 0, 1.6, "joint")]
    ct += x_panel(-2, 23, -5) + [box([-1, 28, -5], [0, 28, -5], "recess")]
    hd = [yloft("armor", [(30, 0, 2.2, 5.5, 2.5, 0.8), (35, 0, 2.2, 5.5, 2.5, 0.8), (36, 0, 1.6, 4.5, 2, 0.5)]),
          box([-2, 32, -6], [1, 35, -6], "recess"), box([-1, 33, -6], [0, 34, -6], "glow")]
    side = [(21, 5.5, 2.5, 3.8, 3.5, 0.6), (32, 5.8, 2.7, 4.5, 4, 0.7), (33, 5.5, 2.4, 4, 3.5, 0.5)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])] + x_panel(-8, 27, -5)
    for y in (23, 25):
        lt.append(box([-8, y, -5], [-5, y, -5], "recess"))                   # vents
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 33, -2)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 27, 0))]


def leg():
    thigh = [yloft("armor", [(13, LX, 2.2, 2.6, 2.6, 0.5), (20, LX, 2.5, 3, 3, 0.6)])]
    shin = [yloft("armor", [(3, LX, 2.4, 3, 2.8, 0.6), (13, LX, 2.6, 3.4, 3, 0.7)])]
    for k in range(4):
        shin.append(box([-7, 5 + 2 * k, -2 + k // 2], [-7, 5 + 2 * k, 1 + k // 2], "recess"))   # angled vents
    shin.append(box([-5, 4, -4], [-4, 11, -4], "frame"))                      # front ribs
    foot = [yloft("armor", [(0, LX, 2.8, 3.5, 3.5, 0.7), (2, LX, 2.4, 2.8, 2.8, 0.5)]),
            box([-7, 0, -7], [-6, 1, -3], "armor"), box([-4, 0, -7], [-3, 1, -3], "armor"),
            box([-6, 0, 3], [-4, 1, 5], "armor")]
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def left_arm():
    sh = [ball(-9, 31, 0, 2, "joint")]
    upper = [yloft("armor", [(25, -10, 1.6, 1.8, 1.8, 0.5), (31, -10, 1.8, 2, 2, 0.6)])]
    fore = [zloft("armor", [(-6, -10, 24, 1.8, 2.2, 0.6), (1, -10, 24, 1.8, 2.2, 0.6)])]
    for x in (-12, -11, -10, -9):
        fore.append(box([x, 21, -9], [x, 24, -7], "joint"))                  # big hand
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-10, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-10, 25, 0))]


def right_arm():
    sh = [ball(9, 31, 0, 2.2, "joint")]
    upper = [yloft("armor", [(25, 11, 1.8, 2, 2, 0.5), (31, 11, 2, 2.2, 2.2, 0.6)])]
    fore = [loft("z", [(-6, ring(11.5, 25.5, 2.7)), (2, ring(11.5, 25.5, 2.7))], "armor")]   # round housing
    g, m = tube(11.5, 25.5, -4, -16, 1.9)                                    # rotary cluster
    g.insert(1, loft("z", [(-12, ring(11.5, 25.5, 2.4)), (-9, ring(11.5, 25.5, 2.4))], "frame"))
    g = g[:2] + [erase([x, y, -16], [x, y, -16]) for x in (10, 12) for y in (24, 26)]
    m = [10.5, 24.5, -16.0]
    for cy in (29, 22):                                                      # ER medium / small laser
        t, _ = tube(11, cy, -5, -10 if cy > 25 else -8, 0.8)
        g += t
    feed = []
    for k in range(9):                                                       # segmented ammo feed
        a = math.pi * k / 8
        cx, cy = 7.5 + 4 * math.cos(a), 33 + 4 * math.sin(a)
        feed.append(box([int(cx) - 1, int(cy), 2], [int(cx), int(cy) + 1, 3], "frame"))
    return [part("ra", "RA", sh, parent="rt", pivot=(9, 31, 0), joint="shoulder"),
            part("ra_feed", "RA", feed, parent="ra", pivot=(7.5, 36, 2.5)),
            part("ra_upper", "RA", upper, parent="ra", pivot=(11, 30, 0)),
            part("ra_fore", "RA", fore, parent="ra_upper", pivot=(11.5, 25.5, 0)),
            part("ra_guns", "RA", g, parent="ra_fore", pivot=(11.5, 25.5, -8))], m


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[2]))
    ra, m = right_arm()
    ll = leg()
    return bd + left_arm() + ra + ll + [mirrored(p) for p in ll], {"RA": m}
