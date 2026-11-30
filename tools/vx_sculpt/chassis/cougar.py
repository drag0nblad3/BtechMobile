"""Cougar Prime, sculpted from the TRO 3050 and the Gil Clan line art.

Read off the art (~36 cells tall):
  a low, wide hunched body (23-31) with a rounded beak of a cockpit jutting
  low out of its front, a small canopy on top of the beak; a big angular
  LRM 10 box on each top shoulder, ten tubes in a 2x5 face slanted to the
  front; round shoulder joints at the sides, the arms hung below them with
  a round elbow and the large pulse laser along the forearm, a long ribbed
  barrel out of the front; reverse-jointed legs with chevron-plated shins
  and splayed bird feet, two long front toes and a rear spur.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "cougar"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/cougar/Cougar.jpg",
              "/mnt/project-files/voxel/references/cougar/Cougar_RGilClan_v19.png"]
SIGNATURE = ("low wide hunched body with a rounded beak cockpit, an angular LRM box on each top shoulder, "
             "pulse laser barrels along the forearms, reverse-jointed legs on splayed bird feet")
FEATURES = [
    "low, wide hunched body",
    "rounded beak cockpit jutting low out of the front, small canopy on top",
    "big angular LRM 10 box on each top shoulder, 2x5 tube face",
    "round shoulder joints at the sides, round elbows",
    "large pulse laser along each forearm, long ribbed barrel",
    "reverse-jointed legs with chevron-plated shins",
    "splayed bird feet: two long front toes and a rear spur",
]
PROPORTIONS = {"legs": 0.6}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(18, 0, 2.6, 3, 3, 0.8), (22, 0, 3, 3.4, 3.4, 1.0)]),                    # pelvis
          yloft("armor", [(22, 0, 3.4, 4, 4, 1.2), (26, 0, 4, 4.4, 4.4, 1.4), (29, 0, 3.4, 3.8, 4, 1.2)]),
          xdrum(-6, 6, 20, 0, 1.6, "joint")]
    hd = [zloft("armor", [(-9, 0, 24.5, 1.4, 1.2, 0.5), (-8, 0, 25, 2.4, 2, 0.9), (-5, 0, 25.5, 3, 2.6, 1.1),
                          (-2, 0, 26, 3, 2.6, 1.1)]),
          box([-1, 28, -7], [0, 28, -5], "glow"), box([-1, 29, -6], [0, 29, -4], "frame")]          # canopy
    for k in range(2):
        hd.append(box([-3 + 4 * k, 25, -8 + k * 0], [-2 + 4 * k, 25, -8], "recess"))              # chevrons
    lt = [yloft("armor", [(22, -4.5, 2.4, 3.6, 3.6, 1.0), (28, -5, 2.8, 4, 4, 1.2)]),
          xdrum(-9, -7, 25, 0, 2.2, "joint")]
    box_lrm = [yloft("armor", [(27, -7, 2.8, 5.5, 3, 0.9), (30, -7, 2.8, 5, 3, 0.9), (31, -7, 2.4, 3.5, 2.6, 0.7)])]
    g = [box([-10, 28, -7], [-4, 29, -6], "plate")]
    for x in (-9, -8, -7, -6, -5):
        for y in (28, 29):
            g.append(erase([x, y, -7], [x, y, -7]))                                               # LRM 10 tubes
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 26, -5)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 27, 0)),
            part("lt_box", "LT", box_lrm, parent="lt", pivot=(-7, 29, 0)),
            part("lt_gun", "LT", g, parent="lt_box", pivot=(-7.5, 28.5, -7))], [-7.0, 28.5, -7.0]


def leg():
    thigh = [yloft("armor", [(14, LX, 2.2, 3.4, 2.6, 0.7), (20, LX, 2.6, 3.4, 3, 0.8)])]
    shin = [yloft("armor", [(8, LX, 1.8, 2.6, 2.6, 0.6), (14, LX, 2.2, 2.8, 2.8, 0.7)])]
    for y in (11, 12):
        shin.append(box([-6 + (y == 12), y, -3], [-4 - (y == 12), y, -3], "plate"))               # chevron
    tarsus = [yloft("frame", [(3, LX, 1.2, 1.4, 1.4, 0.4), (8, LX, 1.4, 1.6, 1.6, 0.4)])]
    foot = [yloft("armor", [(0, LX, 2.8, 7, 4, 0.8), (2, LX, 1.8, 3, 2, 0.5)]),
            erase([-5, 0, -8], [-4, 1, -3]), erase([-7, 0, 1], [-3, 1, 1])]                       # toes, spur
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 14, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 8, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-11.5, -9, 25, 0, 2.4, "armor")]
    upper = [yloft("frame", [(21, -11, 1.4, 1.6, 1.6, 0.4), (25, -11, 1.6, 1.8, 1.8, 0.4)]),
             xdrum(-12.5, -9.5, 21, 0, 1.8, "joint")]                                               # elbow
    fore = [zloft("armor", [(-6, -11, 20.5, 2.4, 2.4, 0.9), (3, -11, 20.5, 2.4, 2.4, 0.9)])]
    g, m = tube(-11, 20, -6, -14, 1.2)                                                            # large pulse laser
    g.insert(1, loft("z", [(-8, ring(-11, 20, 1.7)), (-7, ring(-11, 20, 1.7))], "frame"))
    g.insert(1, loft("z", [(-11, ring(-11, 20, 1.6)), (-10, ring(-11, 20, 1.6))], "frame"))
    return [part("la", "LA", sh, parent="lt", pivot=(-10, 25, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11, 24, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11, 21, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11, 20, -7))], m


def parts(sheet):
    bd, tm = body()
    bd += [mirrored(p) for p in bd[2:]]
    la, am = arm()
    ll = leg()
    flip = lambda v: [-v[0], v[1], v[2]]  # noqa: E731
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": flip(tm), "LA": am, "RA": flip(am)})
