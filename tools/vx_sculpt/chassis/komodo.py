"""Komodo KIM-2, sculpted from the 3055 Upgrade line art, the KIM painting
and both CCG card paintings.

Read off the references (~46 cells tall with the rods):
  a wide, deep, hunched torso (26-37): a long flat deck that slopes down
  into a jutting chest, a recessed bay low in the middle of the front, the
  hooded cockpit window high on the left front, two rods leaning back from
  the rear deck; a big flat drum under the torso; ball shoulders set back on
  the top corners; short upper arms into thick forearms bent forward, fists
  under a cluster of six ports (five lasers and the AMS); wide-set legs with
  long shin blocks and splayed long-toed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, tube, xdrum, yloft, zloft  # noqa: F401

UNIT = "komodo_kim2"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/komodo/3055u_Komodo.jpg",
              "/mnt/project-files/voxel/references/komodo/KIM-Komodo.png",
              "/mnt/project-files/voxel/references/komodo/CCG_Mechwarrior_Komodo.jpg"]
SIGNATURE = ("wide hunched wedge torso over a big flat drum, ball shoulders set back, hooded cockpit high on "
             "the left: thick bent forearms with fists under six-port laser clusters, splayed wide legs")
FEATURES = [
    "wide, deep, hunched torso: a long flat deck sloping down into a jutting chest",
    "recessed bay low in the middle of the front",
    "hooded cockpit window high on the left front",
    "two rods leaning back from the rear deck",
    "big flat drum under the torso",
    "ball shoulders set back on the top corners",
    "thick forearms bent forward, fists under a cluster of six ports",
    "wide-set legs with long shin blocks and splayed long-toed feet",
]
PROPORTIONS = {"legs": 0.49}
VARIANTS = ["komodo_kim2a", "komodo_kim2c", "komodo_kim3c"]
ASSEMBLIES = ["hd", "ct_rods", "la_guns", "ra_guns"]

LX = -6.5
PROFILE = [(26, 5, 5.5), (29, 7.5, 6.5), (33, 7.5, 7.5), (36, 5.5, 8), (37, 3.5, 7.5)]  # (y, front, rear)


def torso():
    ct = [yloft("armor", [(y, 0, 3.5, f, r, 1.0) for y, f, r in PROFILE]),
          loft("y", [(21, disc(0, 0.5, 4.6)), (25, disc(0, 0.5, 5.4))], "frame"),   # flat drum
          xdrum(-7, 7, 22, 0.5, 1.6, "joint"),
          box([-2, 26, -8], [1, 30, -6], "recess")]                    # chest bay
    for y in (27, 29):
        ct.append(box([-2, y, -8], [1, y, -8], "frame"))
    for x in (-4, 3):
        ct.append(box([x, 31, -9], [x, 33, -8], "plate"))              # chest plate edges
    hd = [yloft("armor", [(31, -4.5, 3, 10, 0, 1.2), (35, -4.5, 3, 10, 0, 1.2), (36, -4.5, 2.4, 8, 0, 0.8)]),
          box([-7, 32, -10], [-3, 34, -10], "recess"), box([-6, 33, -10], [-4, 33, -10], "glow"),
          box([-8, 35, -11], [-2, 35, -10], "plate")]                  # window, hood brow
    rods = [box([0, 37, 2], [1, 37, 3], "frame"), box([5, 37, 2], [6, 37, 3], "frame")]
    for k in range(9):
        rods.append(box([1, 38 + k, 2 + k // 2], [1, 38 + k, 3 + k // 2], "frame"))
        if k < 7:
            rods.append(box([5, 38 + k, 2 + k // 2], [5, 38 + k, 3 + k // 2], "frame"))
    return [part("ct", "CT", ct, pivot=(0, 31, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-4.5, 33, -6)),
            part("ct_rods", "CT", rods, parent="ct", pivot=(3, 37, 3))]


def side_and_leg():
    lt = [yloft("armor", [(y, -6.5, 3, f - 0.5, r - 0.5, 0.9) for y, f, r in PROFILE[:-1]] +
                [(37, -6.5, 2.6, 4, 6.5, 0.7)]),
          box([-9, 37, -3], [-5, 37, 2], "plate")]                     # deck plate
    thigh = [yloft("armor", [(13, LX, 2.3, 3, 3, 0.8), (22, LX, 2.6, 3.4, 3.2, 0.9)])]
    shin = [yloft("armor", [(3, LX, 2.6, 3.2, 3, 0.9), (13, LX, 2.8, 4, 3.4, 1.0)]),
            box([-8, 7, -5], [-6, 12, -5], "plate")]                  # shin plate
    foot = [yloft("armor", [(0, LX, 2.8, 4, 3, 0.7), (2, LX, 2.4, 3, 2.6, 0.6)]),
            box([-10, 0, -8], [-9, 1, -3], "armor"), box([-8, 0, -9], [-6, 1, -3], "armor"),
            box([-5, 0, -8], [-4, 1, -3], "armor"), box([-8, 0, 3], [-6, 1, 6], "armor")]  # long toes, heel
    return [part("lt", "LT", lt, parent="ct", pivot=(-6.5, 31, 0)),
            part("ll", "LL", thigh, pivot=(LX, 22, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def left_arm(weapons):
    sh = [ball(-13, 37, 1.5, 3.5, "plate"), box([-14, 36, -2], [-13, 37, -2], "recess")]  # ball shoulder, lens
    upper = [yloft("frame", [(27, -13, 1.5, 1.8, 1.8, 0.5), (34, -13, 1.5, 1.8, 1.8, 0.5)])]
    fore = [zloft("armor", [(-8, -13.5, 25.5, 2.6, 3, 0.9), (2, -13.5, 25.5, 2.6, 3, 0.9)]),
            box([-15, 20, -11], [-12, 23, -8], "joint"), box([-15, 21, -12], [-12, 21, -12], "frame")]  # fist
    if any(w["size"] > 1 for w in weapons):                            # KIM-2A: ER large laser
        guns, m = tube(-15, 27, -6, -13, 1.2)
        guns.append(box([-17, 25, -9], [-13, 29, -6], "gun"))
    else:
        guns = [box([-17, 24, -9], [-11, 28, -7], "plate")]
        m = None
        for i in range(min(6, len(weapons))):
            x, y = -16 + 2 * (i % 3), 27 - 2 * (i // 3)
            guns.append(erase([x, y, -9], [x, y, -9]))               # port cluster
            m = m or [x + 0.5, y + 0.5, -9.0]
    return [part("la", "LA", sh, parent="lt", pivot=(-11, 37, 1), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-13, 33, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-13.5, 27, 0)),
            part("la_guns", "LA", guns, parent="la_fore", pivot=(-14, 26, -7))], m


def parts(sheet):
    body = torso()
    left = side_and_leg()
    right = [mirrored(p) for p in left]
    la, la_m = left_arm(sheet["arms"]["LA"])
    ra_src, ra_m = left_arm(sheet["arms"]["RA"])
    ra = [mirrored(p) for p in ra_src]
    flip = lambda m: [-m[0], m[1], m[2]]  # noqa: E731
    return (body + [left[0], right[0]] + la + ra + left[1:] + right[1:],
            {"LA": la_m, "RA": flip(ra_m)})
