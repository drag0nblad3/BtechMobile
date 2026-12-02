"""Apollo APL-1R, sculpted from the 3055 Upgrade line art and the 3055
colour plate.

Read off the art (~40 cells tall):
  a squat wide torso (24-37); the cockpit sits sunk between two tall LRM 15
  boxes, a grille over its window; each box is a raised block on a side
  torso with a honeycomb face; two small pulse laser ports side by side
  under the cockpit; big blocky shoulders and thick forearms with hands, no
  arm weapons; a wide pelvis skirt over a segmented belt; very wide-set
  short heavy legs on big block feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "apollo_apl1r"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/apollo/3055u_Apollo.jpg",
              "/mnt/project-files/voxel/references/apollo/3055_Colour_Apollo.jpg"]
SIGNATURE = "squat wide heavy with its grilled cockpit sunk between two tall LRM boxes; empty-handed blocky arms"
FEATURES = [
    "squat wide torso",
    "cockpit sunk between two tall LRM 15 boxes, a grille over its window",
    "LRM boxes are raised blocks on the side torsos with honeycomb faces",
    "two small pulse laser ports side by side under the cockpit",
    "big blocky shoulders, thick forearms with hands, no arm weapons",
    "wide pelvis skirt over a segmented belt",
    "very wide-set short heavy legs on big block feet",
]
PROPORTIONS = {"legs": 0.44}
ASSEMBLIES = ["hd", "lt_rack", "rt_rack", "ct_guns"]

LX = -6


def body():
    ct = [yloft("armor", [(18, 0, 4, 4, 3.5, 1.2), (22, 0, 6, 5, 4, 1.6)]),                  # skirt
          yloft("armor", [(22, 0, 4, 4, 3.5, 1.2), (24, 0, 4.5, 4.5, 4, 1.2), (33, 0, 4, 5, 4.5, 1.2)]),
          xdrum(-8, 8, 19, 0, 2, "joint")]
    for x in (-5, -3, -1, 1, 3):
        ct.append(box([x, 21, -6], [x, 21, -5], "recess"))                  # belt segments
    hd = [yloft("armor", [(32, 0, 2.2, 4.5, 3, 0.7), (37, 0, 2.2, 4.5, 3, 0.7)]),
          box([-2, 34, -5], [1, 36, -5], "glow")]
    for x in (-2, 0):
        hd.append(box([x, 34, -5], [x, 36, -5], "recess"))                  # grille bars
    hd.append(box([-2, 35, -5], [1, 35, -5], "recess"))
    guns = []
    m = None
    for x in (-2, 2):
        g, mm = tube(x, 29, -2, -7, 1.1)
        guns += g
        m = m or mm
    side = [(24, 5.5, 2.2, 4, 3.5, 0.9), (33, 6, 2.6, 4.5, 4, 1.0)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    rt = [yloft("armor", [(y, cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    lrack, lm = tube_box(-8, 32, -6, 2, 3, 9, "armor")
    rrack, rm = tube_box(3, 32, -6, 2, 3, 9, "armor")
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 34, -2)),
            part("ct_guns", "CT", guns, parent="ct", pivot=(0, 29, -5)),
            part("lt", "LT", lt, parent="ct", pivot=(-6, 29, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(6, 29, 0)),
            part("lt_rack", "LT", lrack, parent="lt", pivot=(-6, 35, -2)),
            part("rt_rack", "RT", rrack, parent="rt", pivot=(5, 35, -2))], {"CT": m, "LT": lm, "RT": rm}


def leg():
    thigh = [yloft("armor", [(10, LX, 2.8, 3.4, 3.2, 1.0), (18, LX, 3, 3.6, 3.4, 1.0)])]
    shin = [yloft("armor", [(3, LX, 2.8, 3.4, 3.2, 1.0), (10, LX, 3.2, 4, 3.4, 1.1)]),
            box([-8, 6, -5], [-5, 9, -5], "plate")]
    foot = [yloft("armor", [(0, LX, 3.6, 6, 4.5, 1.2), (3, LX, 3.2, 5, 4, 1.0)])]
    return [part("ll", "LL", thigh, pivot=(LX, 18, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 10, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 3, 0), joint="ankle")]


def arm():
    sh = [yloft("armor", [(29, -11, 2.8, 3.4, 3.4, 1.0), (35, -11, 2.8, 3.4, 3.4, 1.0), (36, -10.5, 2.2, 2.8, 2.8, 0.8)]),
          xdrum(-9, -8, 33, 0, 1.8, "joint")]
    upper = [yloft("frame", [(25, -11, 1.4, 1.6, 1.6, 0.5), (29, -11, 1.4, 1.6, 1.6, 0.5)])]
    fore = [zloft("armor", [(-7, -11, 23.5, 2.6, 2.8, 0.9), (1, -11, 23.5, 2.6, 2.8, 0.9)])]
    for x in (-13, -12, -11, -10):
        fore.append(box([x, 21, -9], [x, 24, -8], "joint"))                 # fingers
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 33, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11, 29, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11, 25, 0))]


def parts(sheet):
    bd, mz = body()
    la = arm()
    ll = leg()
    return bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll], mz
