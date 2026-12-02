"""Duan Gung D9-G9, sculpted from the TRO 3058 line art.

Read off the art (~36 cells tall):
  a boxy torso (22-33) whose middle front is a rounded drum with the
  cockpit a dark visor band across it and the LRM 10 as a 2x5 block of
  tubes under the visor; a slab side block either side with a recessed
  panel; big ribbed round shoulder drums on the top corners; a ribbed
  waist ring over a wide hip barrel; jointed arms with round elbow discs
  and big box forearms, a laser bore in the front and a clawed hand under
  it; short legs: round hip drums, thin thighs, round knees, big boot
  blocks and wedge feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "duan_gung_d9g9"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/duan_gung/DuanGung.jpg"]
SIGNATURE = ("boxy torso with a rounded cockpit drum, visor band over a 2x5 LRM block, ribbed shoulder drums, "
             "box forearms with laser bores and claws, short legs in big boot blocks")
FEATURES = [
    "boxy torso, middle front a rounded drum",
    "cockpit a dark visor band across the drum, LRM 10 as a 2x5 tube block under it",
    "slab side blocks with recessed panels",
    "big ribbed round shoulder drums on the top corners",
    "ribbed waist ring over a wide hip barrel",
    "jointed arms, round elbow discs, big box forearms with a laser bore and a clawed hand",
    "short legs: round hip drums, thin thighs, round knees, big boot blocks, wedge feet",
]
PROPORTIONS = {"legs": 0.45}
ASSEMBLIES = ["hd", "ct_lrm", "la_guns", "ra_guns"]

LX = -4


def body():
    ct = [loft("y", [(15, disc(0, 0, 3.2)), (19, disc(0, 0, 3.6)), (20, disc(0, 0, 3))], "armor"),     # hip barrel
          yloft("frame", [(20, 0, 3, 3.2, 3.2, 0.9), (22, 0, 3, 3.2, 3.2, 0.9)]),                    # waist ring
          yloft("armor", [(22, 0, 3.4, 3.6, 3.6, 1.0), (33, 0, 3.4, 3.6, 3.6, 1.0)]),
          erase([-3, 28, -4], [-3, 28, -4]), erase([2, 28, -4], [2, 28, -4])]
    for x in (-3, -1, 1):
        ct.append(box([x, 20, -4], [x, 22, -4], "recess"))
    hd = [loft("y", [(23, disc(0, -1, 3.4)), (31, disc(0, -1, 3.4)), (32, disc(0, -1, 2.6))], "armor"),
          box([-3, 29, -5], [2, 30, -4], "glow")]                                                     # visor band
    lrm = [box([-5, 24, -5], [4, 27, -4], "frame")]
    for x in (-4, -2, 0, 2, 4):
        for y in (25, 27):
            lrm.append(erase([x - (x > 0), y, -5], [x - (x > 0), y, -5]))                              # LRM 10
    lt = [yloft("armor", [(22, -5, 2, 4, 3.6, 0.6), (33, -5, 2, 4, 3.6, 0.6)]),
          box([-7, 26, -5], [-6, 31, -5], "recess")]                                                  # side panel
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 28, -2)),
            part("ct_lrm", "CT", lrm, parent="hd", pivot=(0, 26, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 28, 0))], [0.5, 26.5, -5.0]


def leg():
    hip = [xdrum(-7, -5, 17, 0, 2.2, "joint")]
    thigh = [yloft("frame", [(11, LX, 1.2, 1.4, 1.4, 0.3), (17, LX, 1.4, 1.6, 1.6, 0.4)])] + hip
    shin = [xdrum(-6, -2, 11, 0, 1.4, "joint"), yloft("frame", [(8, LX, 1.2, 1.4, 1.4, 0.3), (11, LX, 1.2, 1.4, 1.4, 0.3)])]
    tarsus = [yloft("armor", [(2, LX, 2.4, 3, 2.8, 0.6), (8, LX, 2.2, 2.6, 2.6, 0.6)])]                 # boot
    foot = [yloft("armor", [(0, LX, 2.6, 6, 3.4, 0.8), (2, LX, 2.2, 3.6, 2.8, 0.6)])]
    return [part("ll", "LL", thigh, pivot=(LX, 17, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 8, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-11, -7, 31, 0, 3, "joint")]
    for x in (-10, -8):
        sh.append(box([x, 28, -3], [x, 28, 3], "recess"))                                              # ribs
    upper = [yloft("frame", [(25, -12, 1.2, 1.4, 1.4, 0.3), (29, -11, 1.2, 1.4, 1.4, 0.3)]),
             xdrum(-14, -10, 25, 0, 1.6, "joint")]                                                      # elbow disc
    fore = [box([-15, 21, -7], [-11, 25, 0], "armor")]
    for x in (-14, -13, -12):
        fore.append(box([x, 20, -9], [x, 21, -7], "joint"))                                           # claw
    g, m = tube(-13, 23.5, -6, -9, 1.1)                                                                 # medium laser
    g.insert(1, loft("z", [(-8, ring(-13, 23.5, 1.6)), (-7, ring(-13, 23.5, 1.6))], "frame"))
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11.5, 28, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-13, 23, -2)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-13, 23.5, -7))], m


def parts(sheet):
    bd, cm = body()
    bd.append(mirrored(bd[3]))
    la, m = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"CT": cm, "LA": m, "RA": [-m[0], m[1], m[2]]})
