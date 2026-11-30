"""Bombardier BMB-05A, sculpted from the BMB line art.

Read off the art (~780 px ~ 52 cells, 15 px per cell):
  a squat box torso set high (36-47), two round ports and a cockpit slot on
  its front, a twin-barrel small laser on a post on the left of the roof; a
  ribbed waist column and a hip block (28-36); very long legs: boxy thighs
  down to the knees (21), huge box shins and big blocky feet with a toe
  plate. Arms bent forward: the right forearm a box ending in a grid of
  rocket tubes, the left a big pauldron over an Arrow IV box with a
  checkered band.
"""
from sculpt import box, erase, mirrored, part, tube, tube_box, yloft, zloft  # noqa: F401

UNIT = "bombardier_bmb05a"
VOXEL_SIZE = 0.05
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/bombardier/BMB-Bombardier.png"]
SIGNATURE = ("long-legged support 'Mech with a squat box torso set high: Arrow IV box on the left arm, "
             "rocket-tube grid on the right, twin-barrel laser post on the roof")
FEATURES = [
    "squat box torso set high on very long legs",
    "two round ports and a cockpit slot on the torso front",
    "twin-barrel small laser on a post on the left of the roof",
    "ribbed waist column above a hip block",
    "boxy thighs, huge box shins, big blocky feet with toe plates",
    "right forearm: box ending in a grid of rocket tubes",
    "left arm: big pauldron, Arrow IV box with a checkered band",
]
PROPORTIONS = {"legs": 0.62}
ASSEMBLIES = ["hd", "lt_gun", "la_guns", "ra_guns", "la_pad"]

LX = -6


def torso():
    ct = [yloft("armor", [(36, 0, 3, 5, 5, 1.0), (46, 0, 3, 5.5, 5, 1.0), (47, 0, 2.5, 4.5, 4.5, 0.8)]),
          yloft("frame", [(33, 0, 2, 2.5, 2.5, 0.6), (36, 0, 2, 2.5, 2.5, 0.6)]),   # waist column
          yloft("armor", [(28, 0, 3, 3.5, 3.5, 1.0), (32, 0, 3.5, 4, 3.5, 1.2)])]   # hip block
    for y in (33, 35):
        ct.append(box([-2, y, -3], [1, y, -3], "recess"))
    hd = [box([-2, 41, -6], [1, 44, -6], "armor"), box([-1, 43, -7], [0, 43, -7], "glow"),
          box([-2, 41, -7], [1, 41, -7], "recess")]
    return [part("ct", "CT", ct, pivot=(0, 40, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 42, -6))]


def left_side():
    lt = [yloft("armor", [(36, -5, 2, 5, 5, 0.8), (46, -5, 2, 5.5, 5, 0.8), (47, -5, 1.5, 4.5, 4.5, 0.6)]),
          zloft("plate", [(-7, -4.5, 41.5, 2.5, 2.5, 1.5), (-6, -4.5, 41.5, 2.5, 2.5, 1.5)]),   # round port
          box([-6, 41, -7], [-5, 42, -7], "recess")]
    gun = [box([-5, 48, -1], [-4, 50, 1], "frame"),                   # post
           box([-6, 51, -3], [-3, 52, 2], "gun")]
    for x in (-6, -4):
        g, _ = tube(x + 0.5, 51.5, -3, -10, 0.5)
        gun += g
    m = [-5.5, 51.5, -10.0]
    thigh = [yloft("armor", [(22, LX, 2.5, 3, 3, 0.8), (32, LX, 2.5, 3.5, 3, 0.8)]),
             box([-6, 29, -4], [-6, 29, -4], "recess")]
    shin = [yloft("joint", [(19, LX, 2, 2.5, 2.5, 0.6), (22, LX, 2, 2.5, 2.5, 0.6)]),
            yloft("armor", [(7, LX, 4, 5, 4.5, 1.2), (19, LX, 3.8, 5, 4.5, 1.2)]),
            box([-9, 9, -6], [-3, 9, -6], "recess"), box([-8, 12, -6], [-4, 17, -6], "plate")]
    foot = [yloft("armor", [(0, LX, 4, 8, 5, 1.0), (3, LX, 4, 7.5, 5, 1.0), (6, LX, 3.6, 5.5, 4.5, 0.8)]),
            box([-9, 1, -9], [-3, 1, -9], "recess")]
    return [part("lt", "LT", lt, parent="ct", pivot=(-5, 41, 0)),
            part("lt_gun", "LT", gun, parent="lt", pivot=(-5, 48, 0)),
            part("ll", "LL", thigh, pivot=(LX, 31, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 21, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 6, 0), joint="ankle")], m


def left_arm():
    sh = [box([-10, 41, -2], [-8, 44, 1], "joint"), box([-8, 42, -1], [-8, 43, 0], "frame"),
          yloft("armor", [(31, -11.5, 1.8, 2, 2, 0.6), (41, -11.5, 1.8, 2, 2, 0.6)])]
    pad = [yloft("armor", [(42, -12.5, 3, 4, 4, 1.0), (48, -12.5, 3, 4, 4, 1.0)]),
           box([-15, 44, -2], [-15, 47, 2], "recess")]
    fore = [yloft("armor", [(27, -11.5, 2.5, 6, 3, 0.8), (31, -11.5, 2.5, 6, 3, 0.8)]),
            box([-14, 31, -5], [-10, 31, -2], "plate")]
    for i, x in enumerate(range(-14, -9)):                             # checkered band
        fore.append(box([x, 29 + i % 2, -7], [x, 29 + i % 2, -7], "recess"))
    guns, m = tube_box(-15, 26, -11, 2, 2, 5)                          # Arrow IV box
    guns += [box([-15, 31, -10], [-11, 31, -7], "plate")]
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 42, 0), joint="shoulder"),
            part("la_pad", "LA", pad, parent="la", pivot=(-12, 44, 0)),
            part("la_fore", "LA", fore, parent="la", pivot=(-11.5, 31, 0)),
            part("la_guns", "LA", guns, parent="la_fore", pivot=(-13, 28, -7))], m


def right_arm():
    sh = [box([7, 41, -2], [9, 44, 1], "joint"),
          yloft("armor", [(32, 11, 2.2, 2.2, 2.2, 0.8), (46, 11, 2.8, 3, 3, 1.0)])]
    fore = [yloft("armor", [(27, 11, 2.8, 6, 3, 0.8), (31, 11, 2.8, 6, 3, 0.8)]),
            box([13, 28, -4], [13, 30, 1], "recess")]
    guns, m = tube_box(8, 25, -10, 3, 3, 4)                            # rocket tube grid
    return [part("ra", "RA", sh, parent="rt", pivot=(9, 42, 0), joint="shoulder"),
            part("ra_fore", "RA", fore, parent="ra", pivot=(11, 31, 0)),
            part("ra_guns", "RA", guns, parent="ra_fore", pivot=(11, 28, -7))], m


def parts(sheet):
    body = torso()
    left, lt_m = left_side()
    right = [mirrored(p) for p in left if p["name"] != "lt_gun"]
    la, la_m = left_arm()
    ra, ra_m = right_arm()
    rt = [p for p in right if p["name"] == "rt"]
    legs_l = [p for p in left if p["loc"] == "LL"]
    legs_r = [p for p in right if p["loc"] == "RL"]
    return (body + left[:2] + rt + la + ra + legs_l + legs_r,
            {"LT": lt_m, "LA": la_m, "RA": ra_m})
