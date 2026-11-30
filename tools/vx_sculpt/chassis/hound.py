"""Hound HD-2F, sculpted from the 3085 line art.

Read off the art (~38 cells tall):
  a hunched forward torso (22-33) with the cockpit block at its front top,
  a dark barred window across it; the LB 10-X barrel running forward along
  the top of the left torso; a round sensor port in the right chest; big
  sloped shoulder plates; the right forearm a pair of light PPC barrels
  side by side, the left forearm carrying a square SRM 4 box; fists under
  both; thick straight legs with angled knee armour and toed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hound_hd2f"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hound/HD2F_Hound.png"]
SIGNATURE = ("hunched torso with a barred-window cockpit block, LB 10-X barrel along the top of the left torso, "
             "sloped shoulder plates, twin light PPC right forearm, SRM box left forearm, thick straight legs")
FEATURES = [
    "hunched forward torso",
    "cockpit block at the front top with a dark barred window",
    "LB 10-X barrel running forward along the top of the left torso",
    "round sensor port in the right chest",
    "big sloped shoulder plates",
    "right forearm a pair of light PPC barrels side by side",
    "left forearm carrying a square SRM 4 box",
    "thick straight legs with angled knee armour and toed feet",
]
PROPORTIONS = {"legs": 0.48}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -4


def body():
    ct = [yloft("armor", [(17, 0, 2.4, 2.8, 2.8, 0.7), (21, 0, 2.8, 3.2, 3.2, 0.8)]),                # pelvis
          yloft("armor", [(21, 0, 2.8, 3.4, 3, 0.9), (26, 0, 3.6, 4.8, 3.6, 1.2), (32, 0, 3.2, 4.2, 3.4, 1.0)]),
          xdrum(-5, 5, 19, 0, 1.6, "joint")]
    hd = [box([-2, 29, -6], [2, 33, -2], "armor"), box([-1, 31, -7], [1, 32, -7], "glow")]      # cockpit block
    for x in (-1, 1):
        hd.append(box([x, 31, -7], [x, 32, -7], "frame"))                    # window bars
    lt = [yloft("armor", [(23, -5.6, 2.4, 3.8, 3.2, 0.9), (32, -5.8, 2.6, 4, 3.4, 1.0)])]
    g, m = tube(-5.5, 34, 3, -13, 1.4)                                       # LB 10-X
    g.insert(0, box([-8, 32, -3], [-4, 35, 4], "armor"))                    # breech housing
    g.insert(1, loft("z", [(-8, ring(-5.5, 34, 1.9)), (-6, ring(-5.5, 34, 1.9))], "frame"))
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 31, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 28, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-6, 33, 0))], m


def sensor():
    g = [box([3, 26, -6], [5, 28, -4], "plate"), erase([4, 27, -6], [4, 27, -6])]   # medium laser port
    return part("rt_gun", "RT", g, parent="rt", pivot=(4, 27, -5)), [4.5, 27.5, -6.0]


def leg():
    thigh = [yloft("armor", [(12, LX, 2.2, 2.8, 2.6, 0.7), (19, LX, 2.6, 3.2, 3, 0.9)])]
    shin = [yloft("armor", [(3, LX, 2.4, 3, 2.8, 0.7), (12, LX, 2.6, 3.4, 3, 0.8)])]
    for k in range(4):
        shin.append(box([-6, 9 + k, -4 - (3 - k) // 2], [-3, 9 + k, -3], "plate"))            # angled knee
    foot = [yloft("armor", [(0, LX, 2.8, 5.2, 3.2, 0.6), (3, LX, 2.2, 3.4, 2.6, 0.5)]),
            erase([-5, 0, -6], [-4, 1, -5])]                                                      # toes
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-10, -8, 29, 0, 1.8, "joint"),
          yloft("armor", [(28, -10.5, 2.2, 3.2, 2.8, 0.9), (33, -10, 1.8, 2.8, 2.6, 1.0)])]              # sloped plate
    upper = [yloft("frame", [(23, -10.5, 1.4, 1.6, 1.6, 0.3), (29, -10.5, 1.6, 1.8, 1.8, 0.4)])]
    fore = [zloft("armor", [(-6, -10.5, 22, 2, 2.2, 0.6), (3, -10.5, 22, 2.2, 2.4, 0.7)]),
            box([-11, 18, -6], [-9, 20, -4], "joint")]                                            # fist
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 29, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-10.5, 28, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-10.5, 23, 0))]


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    rg, rm = sensor()
    la = arm()
    ra = [mirrored(p) for p in la]
    sg, lm = tube_box(-14, 21, -7, 1, 1, 6)                                  # SRM 4 box
    la.append(part("la_guns", "LA", sg, parent="la_fore", pivot=(-12.5, 22, -3)))
    pg = [box([9, 23, -6], [13, 25, 3], "armor")]
    for x in (10, 12):
        t, pm = tube(x, 24, -4, -12, 1.12)                                    # light PPCs
        pg += t
    ra.append(part("ra_guns", "RA", pg, parent="ra_fore", pivot=(11, 24, -3)))
    ll = leg()
    return (bd + [rg] + la + ra + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": rm, "LA": lm, "RA": pm})
