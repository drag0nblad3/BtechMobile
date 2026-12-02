"""Black Lanner Prime, sculpted from the Clan Support Star miniature and the
TRO line art.

Read off the mini (~40 cells tall):
  a squat torso (22-32) under a flat top plate, the cockpit a long pointed
  nose jutting forward and down from the front; a tall launcher box standing
  on each side torso, tubes on its front (LRM 10 left, SRM 6 right); the
  arms are gun pods level with the torso, one long ER large laser barrel
  right, two ER medium laser barrels side by side left; reverse-jointed
  legs with long shins, a slim hock and clawed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "black_lanner"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/black_lanner/Clan_Support_Star_-_Black_Lanner.jpg",
              "/mnt/project-files/voxel/references/black_lanner/Blacklanner.jpg"]
SIGNATURE = ("squat torso with a long pointed cockpit nose between two tall launcher boxes, gun-pod arms, "
             "reverse-jointed legs")
FEATURES = [
    "squat torso under a flat top plate",
    "cockpit a long pointed nose jutting forward and down",
    "tall launcher box on each side torso: LRM 10 left, SRM 6 right",
    "gun-pod arms level with the torso: one ER large laser right, two ER medium lasers left",
    "reverse-jointed legs: long shins, slim hock, clawed feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "lt_rack", "rt_rack", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(18, 0, 2.8, 3, 3, 0.8), (22, 0, 3.2, 3.5, 3.5, 1.0)]),                # pelvis
          yloft("armor", [(22, 0, 3, 4, 4, 1.0), (30, 0, 3.5, 5, 4.5, 1.2), (31, 0, 3, 4.5, 4, 1.0)]),
          xdrum(-6, 6, 20, 0, 1.6, "joint"), box([-5, 32, -3], [4, 32, 4], "plate")]           # top plate
    hd = [zloft("armor", [(-12, 0, 24, 1, 1, 0.3), (-8, 0, 26, 2.6, 2.6, 0.8), (-3, 0, 27.5, 3.4, 3.6, 1.2)]),
          box([-1, 28, -8], [0, 28, -6], "glow")]
    side = [(22, 5.5, 2.4, 3.5, 3.5, 0.8), (30, 6, 2.8, 4.5, 4, 1.0), (31, 5.6, 2.4, 4, 3.5, 0.7)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side]), erase([-9, 29, -5], [-5, 31, -5])]
    rt = [yloft("armor", [(y, cx, hw, f, r, c) for y, cx, hw, f, r, c in side]), erase([4, 29, -5], [8, 31, -5])]
    lrack, lm = tube_box(-9, 29, -5, 2, 3, 7, "armor")
    rrack, rm = tube_box(4, 29, -5, 2, 3, 7, "armor")
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 26, -6)),
            part("lt", "LT", lt, parent="ct", pivot=(-6, 27, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(6, 27, 0)),
            part("lt_rack", "LT", lrack, parent="lt", pivot=(-6.5, 32, -1)),
            part("rt_rack", "RT", rrack, parent="rt", pivot=(6.5, 32, -1))], {"LT": lm, "RT": rm}


def leg():
    thigh = [yloft("armor", [(14, LX, 2, 2.6, 2.6, 0.7), (20, LX, 2.4, 3, 3, 0.8)])]
    shin = [yloft("armor", [(8, LX, 1.8, 2.4, 2.8, 0.6), (14, LX, 2.2, 2.8, 3, 0.7)]),
            box([-5, 10, -4], [-4, 13, -4], "plate")]
    tarsus = [yloft("frame", [(3, LX, 1.3, 1.4, 1.4, 0.4), (8, LX, 1.5, 1.6, 1.6, 0.5)])]
    foot = [yloft("armor", [(0, LX, 2.8, 5.5, 3, 0.8), (2, LX, 2.2, 3.5, 2.4, 0.6), (3, LX, 1.6, 2.2, 2, 0.4)]),
            erase([-6, 0, -6], [-6, 1, -4]), erase([-4, 0, -6], [-4, 1, -4]),
            box([-5, 0, 3], [-4, 0, 5], "joint")]                                              # claws, spur
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 14, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 8, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    out, mz = [], {}
    for side in (-1, 1):
        n, N = ("l", "L") if side < 0 else ("r", "R")
        x = 10.5 * side
        sh = [xdrum(min(8 * side, 9.5 * side), max(8 * side, 9.5 * side), 28, 0, 1.8, "joint")]
        pod = [zloft("armor", [(-7, x, 27, 2.2, 2.6, 0.8), (5, x, 27, 2.2, 2.6, 0.8)])]
        if side > 0:                                                       # ER large laser
            g, m = tube(11, 27, -5, -15, 1.1)
            g.insert(1, loft("z", [(-10, ring(11, 27, 1.7)), (-8, ring(11, 27, 1.7))], "frame"))
        else:                                                              # twin ER medium lasers
            g, m = [], None
            for cx in (-12, -9):
                t, mm = tube(cx, 27, -5, -12, 1.1)
                g += t
                m = m or mm
        out += [part(n + "a", N + "A", sh, parent=n + "t", pivot=(8.7 * side, 28, 0), joint="shoulder"),
                part(n + "a_fore", N + "A", pod, parent=n + "a", pivot=(x, 27, 0)),
                part(n + "a_guns", N + "A", g, parent=n + "a_fore", pivot=(x, 27, -6))]
        mz[N + "A"] = m
    return out, mz


def parts(sheet):
    bd, mz = body()
    ar, am = arms()
    mz.update(am)
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], mz
