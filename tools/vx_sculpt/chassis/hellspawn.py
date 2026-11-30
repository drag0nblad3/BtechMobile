"""Hellspawn HSN-7D, sculpted from the Experimental TRO line art, the MW4
model and the MWO render.

Read off the art (~40 cells tall):
  a wide flat box torso (24-30) with a small cockpit hump and canopy on top
  centre and an antenna beside it; a tall LRM 10 box on each shoulder, its
  port grid facing forward and its lid flipped up behind; short fat arm
  pods held forward at chest height, each with a laser barrel; a pulse
  laser port in the right chest; reverse-jointed legs with big knee blocks
  carrying a grille, slim hocks and broad toed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hellspawn_hsn7d"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hellspawn/Experimental_Hellspawn.jpg",
              "/mnt/project-files/voxel/references/hellspawn/MWO_Hellspawn.png",
              "/mnt/project-files/voxel/references/hellspawn/MW4-M_Hellspawn.png"]
SIGNATURE = ("wide flat box torso with a small cockpit hump, a tall lidded LRM box on each shoulder, short fat "
             "arm pods held forward, reverse-jointed legs with grilled knee blocks")
FEATURES = [
    "wide flat box torso",
    "small cockpit hump with a canopy on top centre, antenna beside it",
    "tall LRM 10 box on each shoulder, port grid forward, lid flipped up behind",
    "short fat arm pods held forward at chest height, a laser barrel in each",
    "pulse laser port in the right chest",
    "reverse-jointed legs: big knee blocks with a grille, slim hocks, broad toed feet",
]
PROPORTIONS = {"legs": 0.56}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns", "ra_lrm"]

LX = -4.5


def lrm_box(x0):
    """Shoulder LRM 10: box, front port grid, lid flipped up at the rear."""
    g = [box([x0, 30, -3], [x0 + 4, 35, 2], "armor"), box([x0, 36, 2], [x0 + 4, 40, 2], "plate"),
         box([x0 + 1, 35, 2], [x0 + 3, 35, 2], "joint")]                                         # lid, hinge
    t, m = tube_box(x0, 30, -4, 2, 2, 2)
    return g + t, m


def body():
    ct = [yloft("armor", [(20, 0, 2.6, 3, 3, 0.7), (24, 0, 3, 3.4, 3.4, 0.8)]),                    # pelvis
          yloft("armor", [(24, 0, 3.6, 4.4, 4, 1.0), (30, 0, 3.6, 4.4, 4, 1.0)]),
          xdrum(-6, 6, 22, 0, 1.6, "joint")]
    for x in (-2, 1):
        ct.append(box([x, 26, -5], [x, 28, -5], "recess"))                   # chest vents
    hd = [yloft("armor", [(29, -0.5, 2, 2.6, 2.6, 0.6), (33, -0.5, 1.6, 2, 2.2, 0.5)]),          # cockpit hump
          box([-2, 31, -3], [1, 32, -3], "glow"), box([1, 33, 1], [1, 38, 1], "frame")]           # canopy, antenna
    lt = [yloft("armor", [(24, -5.8, 2.6, 4.2, 3.8, 0.8), (30, -5.8, 2.6, 4.2, 3.8, 0.8)])]
    g, m = lrm_box(-10)
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 31, -1)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 27, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-8, 32, 0))], m


def chest_port():
    g = [box([3, 25, -5], [5, 27, -5], "plate"), erase([4, 26, -5], [4, 26, -5])]   # medium pulse laser
    return part("rt_gun", "RT", g, parent="rt", pivot=(4, 26, -5)), [4.5, 26.5, -5.0]


def leg():
    thigh = [yloft("armor", [(16, LX, 2.4, 3, 3, 0.7), (23, LX, 2.8, 3.4, 3.4, 0.8)])]
    shin = [yloft("armor", [(9, LX, 2.4, 3.2, 3, 0.8), (16, LX, 2.6, 3.4, 3, 0.8)]),
            box([-7, 10, -5], [-3, 13, -4], "plate")]                                             # knee block
    for y in (11, 12):
        shin.append(box([-6, y, -5], [-4, y, -5], "recess"))                 # grille
    tarsus = [yloft("armor", [(3, LX, 1.6, 1.8, 1.8, 0.4), (9, LX, 1.8, 2, 2, 0.5)])]
    foot = [yloft("armor", [(0, LX, 2.6, 5.5, 3, 0.6), (2, LX, 2.2, 3.6, 2.4, 0.5), (3, LX, 1.6, 2, 1.8, 0.4)]),
            erase([-5, 0, -6], [-4, 1, -4])]                                                      # toes
    return [part("ll", "LL", thigh, pivot=(LX, 23, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 16, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 9, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-10.5, -8.4, 27, 0, 2, "joint")]
    upper = [yloft("frame", [(23, -11.5, 1.3, 1.5, 1.5, 0.3), (27, -11.5, 1.5, 1.7, 1.7, 0.4)])]
    fore = [zloft("armor", [(-6, -11.5, 24.5, 2, 2, 0.6), (3, -11.5, 24.5, 2.2, 2.2, 0.7)])]   # arm pod
    g, m = tube(-11.5, 24.5, -4, -9, 1.12)                                   # medium pulse laser
    g.insert(1, loft("z", [(-7, ring(-11.5, 24.5, 1.6)), (-5, ring(-11.5, 24.5, 1.6))], "frame"))
    return [part("la", "LA", sh, parent="lt", pivot=(-9.5, 27, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11.5, 26, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11.5, 25, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11.5, 24.5, -7))], m


def parts(sheet):
    bd, tm = body()
    rt = mirrored(bd[2])
    bd = bd[:3] + [rt] + bd[3:]
    rg, rgm = chest_port()
    la, am = arm()
    ra = [mirrored(p) for p in la]
    lg, lm = lrm_box(-10)
    rl = mirrored(part("la_lrm", "LA", lg, parent="la", pivot=(-8, 32, 0)))     # right shoulder LRM 10
    ll = leg()
    flip = lambda v: [-v[0], v[1], v[2]]  # noqa: E731
    return (bd + [rg] + la + ra + [rl] + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": rgm, "LA": am, "RA": flip(lm)})
