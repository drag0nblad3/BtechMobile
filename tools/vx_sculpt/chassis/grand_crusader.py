"""Grand Crusader GRN-D-01, sculpted from the 3055 Upgrade line art and the
ComStar card painting.

Read off the art (~870 px ~ 50 cells, 17 px per cell):
  a big round barrel torso (28-44) with a slanted canopy on the upper front,
  offset to the right, and a vent grille beside it; dome pauldrons over the
  arms; a boxy waist with a crotch plate (20-28); short legs with round knee
  knobs (14-17) over wide bell shins and broad toed feet. Two tall LRM 20
  boxes rise from the upper back like smokestacks. Both forearms are held
  forward, each a housing with a long large-pulse-laser barrel and a small
  medium pulse laser under it.
"""
import math

from sculpt import ball, box, disc, erase, loft, mirrored, part, tube, tube_box, yloft  # noqa: F401

UNIT = "grand_crusader_grnd01"
VOXEL_SIZE = 0.052
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/grand_crusader/Grand_Crusader_3055U.jpg",
              "/mnt/project-files/voxel/references/grand_crusader/Grand_Crusader_01_ComStar.jpg"]
SIGNATURE = ("barrel-bodied heavy on short bell legs: slanted canopy on the round torso, dome pauldrons, "
             "two LRM 20 stacks rising from the back, long laser barrels on both forearms")
FEATURES = [
    "big round barrel torso, wider than the hips",
    "slanted canopy on the upper front, offset to the right, vent grille beside it",
    "dome pauldrons over both shoulders",
    "two tall LRM 20 boxes rising from the upper back",
    "boxy waist with a crotch plate",
    "short legs: round knee knobs, wide bell shins, broad toed feet",
    "forearms held forward: long large pulse laser barrel, medium pulse laser under it",
]
PROPORTIONS = {"legs": 0.42}
VARIANTS = ["grand_crusader_grnd02", "grand_crusader_grnd02b"]
ASSEMBLIES = ["hd", "lt_rack", "rt_rack", "la_dome", "ra_dome", "la_guns", "ra_guns",
              "ll_knob", "rl_knob"]

LX = -5.5


def barrel(mat="armor"):
    """Superellipse barrel: steep sides, rounded top and bottom."""
    cy, ry, rx, rz = 36.0, 8.5, 7.0, 6.5
    secs = []
    for y in range(28, 45):
        t = min(1.0, abs(y + 0.5 - cy) / ry)
        k = (1 - t ** 2.2) ** (1 / 2.2) * (0.85 if y < cy - 4 else 1.0)  # bowl under the belly
        if k * rx >= 2:
            secs.append((y, disc(0, -0.5, rx * k, rz * k)))
    return loft("y", secs, mat)


def torso():
    ct = [barrel(), yloft("armor", [(20, 0, 4.5, 4, 4, 1.2), (27, 0, 5, 4.5, 4.5, 1.4)]),   # waist
          box([-2, 20, -5], [1, 26, -5], "plate"),                     # crotch plate
          box([-3, 33, -7], [-2, 38, -7], "recess")]                   # vent grille
    for y in range(34, 38, 2):
        ct.append(erase([-3, y, -7], [-2, y, -7]))
    hd = [yloft("armor", [(37, 1.5, 2.5, 7.5, 0, 0.8), (40, 1.5, 2.5, 7.5, 0, 0.8), (42, 1.5, 2, 6, 0, 0.6)]),
          box([0, 38, -8], [3, 40, -8], "recess"), box([0, 41, -7], [3, 41, -7], "recess"),
          box([1, 39, -8], [2, 39, -8], "glow")]
    return [part("ct", "CT", ct, pivot=(0, 34, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(1, 39, -6))]


def left_side():
    lt = [barrel(), erase([-4, 20, -10], [10, 50, 10])]                # left third of the barrel
    rack, m = tube_box(-7, 42, 1, 2, 2, 5)                             # LRM 20 stack, tubes forward
    rack += [box([-7, 47, 1], [-3, 47, 5], "plate"), box([-6, 40, 3], [-4, 41, 5], "frame")]
    thigh = [yloft("joint", [(17, LX, 2.5, 3, 3, 1.0), (23, LX, 2.5, 3, 3, 1.0)])]
    knob = [ball(LX, 15.5, -4.0, 2.2, "plate")]
    shin = [loft("y", [(3, disc(LX, -0.3, 5.2, 5.8)), (6, disc(LX, -0.3, 4.8, 5.2)), (13, disc(LX, -0.5, 3.3, 3.8)),
                       (16, disc(LX, -0.5, 2.8, 3.2))], "armor"),
            box([-7, 4, -6], [-5, 6, -6], "recess")]                   # ankle vent
    foot = [yloft("armor", [(0, LX, 4.6, 8, 5, 1.4), (2, LX, 4.4, 7, 5, 1.2)]),
            erase([-7, 0, -8], [-7, 2, -6]), erase([-4, 0, -8], [-4, 2, -6])]  # three toes
    return [part("lt", "LT", lt, parent="ct", pivot=(-5, 36, 0)),
            part("lt_rack", "LT", rack, parent="lt", pivot=(-5, 44, 3)),
            part("ll", "LL", thigh, pivot=(LX, 22, 0), joint="hip"),
            part("ll_knob", "LL", knob, parent="ll_shin", pivot=(LX, 15, -2)),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 16, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 3, 0), joint="ankle")], m


def left_arm(sheet):
    sh = [yloft("joint", [(33, -8.5, 1.5, 2, 2, 0.6), (39, -8.5, 1.5, 2, 2, 0.6)]),   # shoulder yoke
          yloft("armor", [(28, -10.5, 2.2, 2.5, 2.5, 0.9), (35, -10.5, 2.5, 2.8, 2.8, 1.0)])]  # upper arm
    dome = [ball(-11, 39, 0, 4.4)]
    fore = [yloft("armor", [(25, -10.5, 2.6, 8, 3, 1.0), (30, -10.5, 2.8, 8, 3, 1.1)])]
    g1, m = tube(-10.5, 28.5, -8, -17, 1.5)
    if any(w["kind"] == "missile" for w in sheet["arms"]["LA"]):        # GRN-D-02: LRM 5 under the barrel
        g2, _ = tube_box(-13, 23, -10, 2, 1, 3)
    else:
        g2, _ = tube(-10.5, 25.5, -8, -11, 0.9)
    guns = g1 + g2 + [box([-12, 27, -10], [-9, 30, -9], "gun"),
                      loft("z", [(-13, disc(-10.5, 28.5, 2.0)), (-12, disc(-10.5, 28.5, 2.0))], "frame")]
    return ([part("la", "LA", sh, parent="lt", pivot=(-8.5, 37, 0), joint="shoulder"),
             part("la_dome", "LA", dome, parent="la", pivot=(-10.5, 39, 0)),
             part("la_fore", "LA", fore, parent="la", pivot=(-10.5, 29, 0)),
             part("la_guns", "LA", guns, parent="la_fore", pivot=(-10.5, 28, -9))], m)


def parts(sheet):
    body = torso()
    left, rack_m = left_side()
    right = [mirrored(p) for p in left]
    la, la_m = left_arm(sheet)
    ra = [mirrored(p) for p in la]
    flip = lambda m: [-m[0], m[1], m[2]]  # noqa: E731
    order = body + left[:2] + right[:2] + la + ra + [left[2], left[4], left[3], left[5]] + [right[2], right[4], right[3], right[5]]
    return order, {"LT": rack_m, "RT": flip(rack_m), "LA": la_m, "RA": flip(la_m)}
