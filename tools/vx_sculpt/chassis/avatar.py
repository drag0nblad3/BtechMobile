"""Avatar AV1-O, sculpted from the Ranger Lance plastic miniature and the
TRO 3058 painting.

Read off the mini (~40 cells tall):
  a compact torso (24-36): the cockpit is a raised hood down the middle
  with a ridge on top and a stub antenna behind; a square LRM 10 face on
  each side torso; twin laser muzzles under the cockpit; small bent arms,
  the right an LB-X barrel, the left two pulse laser barrels; a wide flat
  pelvis belt; angled thighs into big egg-shaped calves; splayed three-toed
  feet with a heel spur.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "avatar"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/avatar/House_Kurita_Ranger_Lance_-_Avatar.jpg",
              "/mnt/project-files/voxel/references/avatar/Avatar_TRO3058.png"]
SIGNATURE = "compact torso with a raised cockpit hood between two LRM faces, egg-shaped calves on splayed toed feet"
FEATURES = [
    "compact torso, the cockpit a raised hood down the middle with a ridge and stub antenna",
    "square LRM 10 face on each side torso",
    "twin laser muzzles under the cockpit",
    "small bent arms: LB-X barrel right, two pulse laser barrels left",
    "wide flat pelvis belt",
    "angled thighs into big egg-shaped calves",
    "splayed three-toed feet with a heel spur",
]
PROPORTIONS = {"legs": 0.44}
ASSEMBLIES = ["hd", "ct_guns", "lt_rack", "rt_rack", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(20, 0, 5, 3.5, 3, 1.2), (23, 0, 5.5, 3.8, 3.2, 1.2)]),          # pelvis belt
          yloft("armor", [(23, 0, 3, 3.5, 3, 1.0), (25, 0, 3.5, 4, 3.5, 1.0), (34, 0, 3.5, 4.2, 4, 1.0)]),
          xdrum(-6.5, 6.5, 21.5, 0, 1.6, "joint")]
    for x in (-4, 3):
        ct.append(box([x, 21, -4], [x, 22, -4], "recess"))
    hd = [yloft("armor", [(26, 0, 1.8, 7, 2, 0.6), (35, 0, 2, 7.5, 2, 0.7), (38, 0, 1.4, 5.5, 2, 0.5)]),
          box([-1, 37, -5], [0, 38, 0], "plate"), box([-1, 33, -8], [0, 34, -8], "glow"), box([0, 38, 1], [0, 42, 1], "frame")]  # ridge, window, antenna
    guns, m = [], None
    for x in (-1, 2):
        g, mm = tube(x, 26, -2, -6, 1.1)
        guns += g
        m = m or mm
    side = [(25, 5.5, 2.4, 4, 3.5, 0.9), (34, 6, 2.6, 4.2, 3.8, 1.0), (35, 5.6, 2.2, 3.4, 3.2, 0.7)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    rt = [yloft("armor", [(y, cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    lrack, lm = tube_box(-9, 28, -6, 3, 3, 3, "frame")
    rrack, rm = tube_box(2, 28, -6, 3, 3, 3, "frame")
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 33, -3)),
            part("ct_guns", "CT", guns, parent="ct", pivot=(0, 26, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-6, 30, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(6, 30, 0)),
            part("lt_rack", "LT", lrack, parent="lt", pivot=(-6, 31, -4)),
            part("rt_rack", "RT", rrack, parent="rt", pivot=(5, 31, -4))], {"CT": m, "LT": lm, "RT": rm}


def leg():
    thigh = [yloft("armor", [(13, LX, 1.8, 2.6, 2.4, 0.6), (20, LX, 2.2, 2.8, 2.6, 0.7)])]
    calf = [loft("y", [(3, disc(LX, 0.5, 2.2)), (5, disc(LX, 0.5, 3.2)), (9, disc(LX, 0.5, 3.4)),
                       (12, disc(LX, 0.5, 2.6)), (13, disc(LX, 0.5, 1.8))], "armor")]
    foot = [box([-5, 0, -7], [-4, 1, -2], "armor"), box([-8, 0, -6], [-7, 1, -2], "armor"),
            box([-2, 0, -6], [-2, 1, -2], "armor"), box([-7, 0, -3], [-2, 2, 2], "armor"),
            box([-5, 0, 3], [-4, 1, 5], "armor")]                                # toes and heel spur
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", calf, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm(side, w):
    x = 10 * side
    n, N = ("l", "L") if side < 0 else ("r", "R")
    sh = [ball(8.5 * side, 32, 0, 2.2, "joint")]
    upper = [yloft("armor", [(26, x, 1.6, 1.8, 1.8, 0.5), (32, x, 1.8, 2, 2, 0.6)])]
    fore = [zloft("armor", [(-5, x, 25, 1.8, 2, 0.6), (1, x, 25, 1.8, 2, 0.6)])]
    if side > 0:
        g, m = tube(x, 25, -4, -10, 1.1)
        g.insert(1, loft("z", [(-10, ring(x, 25, 1.6)), (-9, ring(x, 25, 1.6))], "gun"))
    else:
        g, m = [], None
        for dx in (-1, 1):
            t, mm = tube(x + dx, 25, -4, -8, 1.1)
            g += t
            m = m or mm
    return [part(n + "a", N + "A", sh, parent=n + "t", pivot=(8.5 * side, 32, 0), joint="shoulder"),
            part(n + "a_upper", N + "A", upper, parent=n + "a", pivot=(x, 31, 0)),
            part(n + "a_fore", N + "A", fore, parent=n + "a_upper", pivot=(x, 26, 0)),
            part(n + "a_guns", N + "A", g, parent=n + "a_fore", pivot=(x, 25, -4))], m


def parts(sheet):
    bd, mz = body()
    la, mz["LA"] = arm(-1, sheet["arms"]["LA"][0])
    ra, mz["RA"] = arm(1, sheet["arms"]["RA"][0])
    ll = leg()
    return bd + la + ra + ll + [mirrored(p) for p in ll], mz
