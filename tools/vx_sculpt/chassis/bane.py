"""Bane 5 (Kraken), sculpted from the Clan Direct Fire Star miniature and the
3055 Upgrade line art.

Read off the mini (~38 cells tall):
  a wide, flat, forward-leaning torso (22-33): two big rounded shells for
  side torsos with the cockpit hump raised between them; a small LRM 10 box
  on top of each side shell, the ER large laser under the right front; the
  arms are long pods at shoulder height ending in fat six-barrel rotary
  clusters; a narrow pelvis; thick legs with round knee discs on the
  outside, big shins and two-toed feet with a heel.
"""
from sculpt import ball, box, lift, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "bane_5"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/bane/Clan_Direct_Fire_Star_-_Kraken.jpg",
              "/mnt/project-files/voxel/references/bane/3055U_Bane.jpg"]
SIGNATURE = ("wide flat torso of two rounded shells round a raised cockpit hump, long shoulder pods ending in "
             "six-barrel rotary clusters, thick legs with knee discs")
FEATURES = [
    "wide, flat, forward-leaning torso: two big rounded side shells",
    "cockpit hump raised between the shells",
    "small LRM 10 box on top of each side shell",
    "ER large laser under the right front",
    "arms are long pods at shoulder height ending in fat six-barrel rotary clusters",
    "thick legs with round knee discs on the outside",
    "big shins on two-toed feet with a heel",
]
PROPORTIONS = {"legs": 0.52}
ASSEMBLIES = ["hd", "lt_rack", "rt_rack", "rt_gun", "la_guns", "ra_guns", "ll_disc", "rl_disc"]

LX = -6.5


def body():
    ct = [yloft("armor", [(18, 0, 2.5, 3, 3, 0.8), (22, 0, 3, 3.5, 3.5, 1.0)]),               # pelvis
          yloft("armor", [(22, 0, 3, 4, 4, 1.0), (31, 0, 3, 5, 4.5, 1.0), (32, 0, 2.5, 4, 4, 0.8)]),
          xdrum(-7, 7, 20, 0, 1.8, "joint")]
    hd = [yloft("armor", [(27, 0, 2, 6.5, 2, 0.7), (33, 0, 2, 6, 2, 0.7), (35, 0, 1.4, 4.5, 2, 0.5)]),
          box([-1, 31, -7], [0, 32, -7], "glow"), box([-2, 29, -7], [1, 29, -7], "recess")]
    shell = [(22, 7, 3.4, 4.5, 4.5, 1.2), (25, 7.5, 4.4, 6, 5, 1.8), (31, 7.5, 4.4, 6, 5, 1.8), (33, 7, 3.6, 4.5, 4.5, 1.2)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in shell])]
    rt = [yloft("armor", [(y, cx, hw, f, r, c) for y, cx, hw, f, r, c in shell])]
    for x in (-10, 9):
        (lt if x < 0 else rt).append(box([x, 27, -7], [x + 1, 30, -7], "recess"))   # shell vents
    lrack, lm = tube_box(-11, 33, -4, 2, 1, 3, "frame")
    rrack, rm = tube_box(6, 33, -4, 2, 1, 3, "frame")
    gun, gm = tube(6, 24, -4, -9, 1.1)                                   # ER large laser
    gun.insert(1, box([5, 23, -7], [7, 25, -5], "gun"))
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 31, -3)),
            part("lt", "LT", lt, parent="ct", pivot=(-7, 28, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(7, 28, 0)),
            part("lt_rack", "LT", lrack, parent="lt", pivot=(-7, 34, -2)),
            part("rt_rack", "RT", rrack, parent="rt", pivot=(7, 34, -2)),
            part("rt_gun", "RT", gun, parent="rt", pivot=(6, 24, -5))], {"LT": lm, "RT": gm}


def leg():
    thigh = [yloft("armor", [(11, LX, 2.6, 3.2, 3, 0.9), (18, LX, 3, 3.5, 3.2, 1.0)])]
    disc_ = [xdrum(-11, -9.5, 11, -0.5, 2.4, "joint")]
    shin = [yloft("armor", [(3, LX, 2.6, 3.4, 3, 0.9), (8, LX, 3, 4, 3.4, 1.0), (11, LX, 2.8, 3.8, 3.2, 1.0)]),
            box([-8, 7, -5], [-6, 10, -5], "plate")]
    foot = [yloft("armor", [(0, LX, 2.8, 3.5, 3.5, 0.9), (3, LX, 2.4, 2.8, 2.8, 0.7)]),
            box([-10, 0, -8], [-8, 1, -3], "armor"), box([-6, 0, -8], [-4, 1, -3], "armor"),
            box([-8, 0, 3], [-6, 1, 6], "armor")]                            # toes, heel
    return [part("ll", "LL", thigh, pivot=(LX, 18, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_disc", "LL", disc_, parent="ll_shin", pivot=(-10, 11, 0)),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-13, -10.5, 30, 0, 2.2, "joint")]
    pod = [zloft("armor", [(-2, -14.5, 29.5, 2.6, 2.8, 0.9), (7, -14.5, 29.5, 2.6, 2.8, 0.9), (8, -14.5, 29.5, 1.8, 2, 0.6)]),
           box([-18, 28, -1], [-18, 31, 4], "recess")]                    # pod vents
    g, m = tube(-14, 30, -2, -9, 2.4)                                     # rotary cluster
    g.insert(1, loft("z", [(-5, ring(-14, 30, 2.9)), (-3, ring(-14, 30, 2.9))], "frame"))
    for dx, dy in ((-2, -1), (-2, 0), (1, -1), (1, 0), (-1, -2), (-1, 1)):
        g.append(erase([-14 + dx, 30 + dy, -9], [-14 + dx, 30 + dy, -9]))
    return [part("la", "LA", sh, parent="lt", pivot=(-11.5, 30, 0), joint="shoulder"),
            part("la_fore", "LA", pod, parent="la", pivot=(-14.5, 29.5, 2)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-14, 30, -4))], m


def parts(sheet):
    bd, mz = body()
    la, m = arm()
    mz.update({"LA": m, "RA": [-m[0], m[1], m[2]]})
    ra = [mirrored(p) for p in la]
    lift(bd + la + ra, -2, mz)                                           # body sits low on the legs
    ll = leg()
    return bd + la + ra + ll + [mirrored(p) for p in ll], mz
