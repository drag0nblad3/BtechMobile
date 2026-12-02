"""Excalibur EXC-B2, sculpted from the TRO 3050 line art and the plastic
miniature.

Read off the art (~42 cells tall):
  a knight's helmet head with a pointed crest and a barred visor slit; a
  chest (27-35) under wide flat oval pauldrons; a waist pinched in with
  vertical slots over a plated pelvis; the LRM 20 a tall box with a grid of
  tubes standing on the left shoulder; the right forearm carries the Gauss
  rifle, a long barrel run forward along it; the left arm ends in a fist;
  long legs with round knees and long pointed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "excalibur_excb2"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/excalibur/Excalibur.jpg",
              "/mnt/project-files/voxel/references/excalibur/Third_Star_League_Battle_Group_-_Excalibur.jpg"]
SIGNATURE = ("knight's helmet with a crest and barred visor, wide flat oval pauldrons, a tall LRM box on the "
             "left shoulder, pinched slotted waist, Gauss rifle along the right forearm, long pointed feet")
FEATURES = [
    "knight's helmet head with a pointed crest and a barred visor slit",
    "chest under wide flat oval pauldrons",
    "waist pinched in with vertical slots over a plated pelvis",
    "LRM 20 a tall box with a grid of tubes standing on the left shoulder",
    "right forearm carries the Gauss rifle, a long barrel run forward along it",
    "left arm ends in a fist",
    "long legs with round knees and long pointed feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "lt_gun", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(18, 0, 2.8, 3, 3, 0.9), (22, 0, 3, 3.2, 3.2, 1.0)]),                       # pelvis
          yloft("armor", [(22, 0, 2.2, 2.8, 2.6, 0.7), (26, 0, 2.6, 3.2, 3, 0.9)]),                  # pinched waist
          yloft("armor", [(26, 0, 3, 3.6, 3.4, 1.2), (32, 0, 3.8, 4.2, 3.8, 1.4), (35, 0, 3.2, 3.6, 3.4, 1.2)]),
          xdrum(-5.5, 5.5, 20, 0, 1.6, "joint")]
    for x in (-2, 0, 2):
        ct.append(box([x - (x > 0), 23, -3], [x - (x > 0), 25, -3], "recess"))                       # waist slots
    hd = [yloft("armor", [(34, 0, 2, 3.2, 2.2, 0.8), (38, 0, 2.4, 3.4, 2.6, 1.0), (40, 0, 1.4, 2.4, 1.8, 0.6)]),
          box([-1, 39, -3], [0, 41, 1], "plate"),                                                     # crest
          box([-2, 37, -4], [1, 37, -4], "glow")]
    for x in (-1, 0):
        hd.append(box([x, 35, -4], [x, 36, -4], "recess"))                                           # visor bars
    lt = [yloft("armor", [(26, -4, 1.8, 3.2, 3, 0.6), (34, -4.5, 2.2, 3.6, 3.2, 0.8)])]
    lrm = [box([-9, 34, -4], [-5, 40, 1], "armor")]
    lg = [box([-9, 35, -5], [-5, 39, -5], "frame")]
    for x in (-8, -6):
        for y in (35, 37, 39):
            lg.append(erase([x, y, -5], [x, y, -5]))                                                 # LRM tubes
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 36, 0)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 30, 0)),
            part("lt_box", "LT", lrm, parent="lt", pivot=(-7, 37, -1)),
            part("lt_gun", "LT", lg, parent="lt_box", pivot=(-7, 37, -5))], [-6.5, 37.5, -5.0]


def leg():
    thigh = [yloft("armor", [(13, LX, 2.2, 2.8, 2.6, 0.7), (20, LX, 2.6, 3.2, 3, 0.9)])]
    shin = [yloft("armor", [(3, LX, 1.8, 2.4, 2.4, 0.6), (13, LX, 2.2, 2.8, 2.6, 0.7)]),
            loft("z", [(-4, disc(-4.5, 13, 1.6)), (-3, disc(-4.5, 13, 1.8))], "joint")]               # knee
    foot = [yloft("armor", [(0, LX, 2.4, 7, 2.8, 0.7), (2, LX, 1.6, 3.6, 2, 0.5)])]
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    def pauldron(cx):
        return [yloft("armor", [(33, cx, 3, 3.4, 3, 1.4), (35, cx, 3.4, 3.8, 3.4, 1.6), (36, cx, 2.6, 3, 2.6, 1.2)]),
                xdrum(cx - 1.5, cx + 1.5, 32, 0, 1.6, "joint")]
    la = [part("la", "LA", pauldron(-9), parent="lt", pivot=(-8.5, 33, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("frame", [(26, -10, 1.3, 1.5, 1.5, 0.4), (32, -9.5, 1.4, 1.6, 1.6, 0.4)])],
               parent="la", pivot=(-10, 31, 0)),
          part("la_fore", "LA", [yloft("armor", [(20, -10.5, 1.5, 1.8, 1.8, 0.5), (26, -10.5, 1.7, 2, 2, 0.5)])]
               + [box([x, 17, -2], [x, 19, 0], "joint") for x in (-12, -11, -10)],
               parent="la_upper", pivot=(-10.5, 26, 0))]
    rfore = [zloft("armor", [(-5, 10, 25, 1.8, 2, 0.6), (2, 10, 25, 1.8, 2, 0.6)])]
    g, m = tube(10, 25, -2, -13, 1.2)                                                               # Gauss rifle
    g.insert(1, loft("z", [(-13, ring(10, 25, 1.7)), (-11, ring(10, 25, 1.7))], "frame"))
    ra = [part("ra", "RA", pauldron(8), parent="rt", pivot=(7.5, 33, 0), joint="shoulder"),
          part("ra_upper", "RA", [yloft("frame", [(26, 9.5, 1.3, 1.5, 1.5, 0.4), (32, 8.5, 1.4, 1.6, 1.6, 0.4)])],
               parent="ra", pivot=(9, 31, 0)),
          part("ra_fore", "RA", rfore, parent="ra_upper", pivot=(10, 25, 0)),
          part("ra_guns", "RA", g, parent="ra_fore", pivot=(10, 25, -5))]
    return la + ra, m


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    ar, m = arms()
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], {"LT": tm, "RA": m}
