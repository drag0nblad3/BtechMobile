"""Arctic Wolf Prime, sculpted from the 3060 line art and the MWO render.

Read off the art (~40 cells tall):
  a wide stepped torso (24-35) with the small cockpit in the middle front
  under a flat roof plate; a six-tube Streak box on each side torso top;
  each shoulder is a curved hood with another six-tube box set in its
  front; long box forearms with small claws; a plated hip skirt; long
  straight legs with long shins tapering into feet split into two toes.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "arctic_wolf"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/arctic_wolf/Arcticwolf.jpg",
              "/mnt/project-files/voxel/references/arctic_wolf/MWO_Arctic_Wolf.png"]
SIGNATURE = "wide stepped torso bristling with six-tube Streak boxes: two on the torso, two in hooded shoulders; long split-toed legs"
FEATURES = [
    "wide stepped torso, small cockpit in the middle front under a flat roof plate",
    "six-tube Streak box on each side torso top",
    "each shoulder a curved hood with another six-tube box set in its front",
    "long box forearms with small claws",
    "plated hip skirt",
    "reverse-jointed legs: long shins, a slim hock, feet split into two toes",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "lt_rack", "rt_rack", "la_guns", "ra_guns"]

LX = -4


def body():
    ct = [yloft("armor", [(19, 0, 3.5, 3.5, 3, 1.0), (23, 0, 4.5, 4, 3.5, 1.2)]),          # hip skirt
          yloft("armor", [(23, 0, 3, 3.5, 3, 1.0), (26, 0, 3.5, 4.5, 3.5, 1.0), (33, 0, 3.5, 4.5, 3.5, 1.0),
                          (34, 0, 3, 3.5, 3, 0.8)]),
          xdrum(-6, 6, 20, 0, 1.6, "joint")]
    for x in (-4, 3):
        ct.append(box([x, 19, -5], [x, 22, -4], "plate"))                    # skirt plates
    hd = [yloft("armor", [(29, 0, 2, 5.5, 1, 0.6), (33, 0, 2, 5.5, 1, 0.6)]),
          box([-3, 34, -6], [2, 34, 0], "plate"),                            # roof plate
          box([-1, 31, -6], [0, 32, -6], "glow")]
    side = [(25, 5, 2, 3.6, 3.2, 0.8), (33, 5.5, 2.5, 4, 3.5, 0.9), (34, 5.2, 2.2, 3.4, 3, 0.7)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    rt = [yloft("armor", [(y, cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    lrack, lm = tube_box(-9, 34, -3, 3, 2, 4, "armor")
    rrack, rm = tube_box(2, 34, -3, 3, 2, 4, "armor")
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 31, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 29, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(5, 29, 0)),
            part("lt_rack", "LT", lrack, parent="lt", pivot=(-6, 36, -1)),
            part("rt_rack", "RT", rrack, parent="rt", pivot=(5, 36, -1))], {"LT": lm, "RT": rm}


def leg():
    thigh = [yloft("armor", [(14, LX, 2, 2.8, 2.6, 0.7), (20, LX, 2.4, 3, 2.8, 0.8)])]
    shin = [yloft("armor", [(8, LX, 1.8, 2.4, 2.6, 0.6), (14, LX, 2.2, 2.8, 2.8, 0.7)]),
            box([-5, 11, -4], [-4, 15, -4], "plate")]
    tarsus = [yloft("frame", [(3, LX, 1.3, 1.4, 1.4, 0.4), (8, LX, 1.5, 1.6, 1.6, 0.5)])]
    foot = [yloft("armor", [(0, LX, 3, 6, 3, 0.9), (2, LX, 2.4, 4, 2.6, 0.7), (3, LX, 1.8, 2.5, 2.2, 0.5)]),
            erase([-5, 0, -7], [-4, 1, -4])]                                 # split toes
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 14, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 8, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [ball(-8.5, 31, 0, 2, "joint")]
    hood = [yloft("plate", [(30, -10.5, 2.4, 2, 3.2, 0.9), (35, -10.5, 2.4, 2, 3.2, 0.9), (36, -10.5, 2, 1, 2.6, 0.7)])]
    rack, m = tube_box(-13, 30, -4, 2, 2, 3, "armor")
    upper = [loft("y", [(24, disc(-10, 0, 1.4)), (31, disc(-10, 0, 1.6))], "frame")]
    fore = [zloft("armor", [(-7, -10, 22.5, 1.8, 2, 0.6), (2, -10, 22.5, 1.8, 2, 0.6)]),
            box([-11, 20, -9], [-11, 21, -7], "joint"), box([-9, 20, -9], [-9, 21, -7], "joint")]
    return [part("la", "LA", sh, parent="lt", pivot=(-8.5, 31, 0), joint="shoulder"),
            part("la_hood", "LA", hood, parent="la", pivot=(-10.5, 33, 1)),
            part("la_guns", "LA", rack, parent="la_hood", pivot=(-11, 32, -3)),
            part("la_upper", "LA", upper, parent="la", pivot=(-10, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-10, 24, 0))], m


def parts(sheet):
    bd, mz = body()
    la, m = arm()
    mz.update({"LA": m, "RA": [-m[0], m[1], m[2]]})
    ll = leg()
    return bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll], mz
