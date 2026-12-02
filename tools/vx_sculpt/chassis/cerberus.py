"""Cerberus MR-7K, sculpted from the 3055 Upgrade line art and the CCG
MechWarrior painting.

Read off the art (~42 cells tall):
  a top-heavy torso: a broad upper chest (25-36) under big rounded shoulder
  domes, a narrow ribbed waist over a plated pelvis; the cockpit a narrow
  helmet face in the middle front with a visor slit, a round radar dome on
  top behind it; two X-pulse laser ports on each side of the chest; thick
  forearms each housing a Gauss rifle, a big bore in the front; long legs
  whose shins flare into bells over small treaded feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "cerberus_mr7k"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/cerberus/3055u_Cerberus.jpg",
              "/mnt/project-files/voxel/references/cerberus/CCG_Mechwarrior_Cerberus.jpg"]
SIGNATURE = ("top-heavy assault: broad chest under shoulder domes over a narrow waist, a helmet-face cockpit "
             "with a radar dome, Gauss forearms, long legs flaring into bell shins")
FEATURES = [
    "broad upper chest under big rounded shoulder domes",
    "narrow ribbed waist over a plated pelvis",
    "cockpit a narrow helmet face with a visor slit, round radar dome on top",
    "two X-pulse laser ports on each side of the chest",
    "thick forearms each housing a Gauss rifle with a big front bore",
    "long legs whose shins flare into bells over small treaded feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ct_dome", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -5.5


def body():
    ct = [yloft("armor", [(17, 0, 3, 3.5, 3.5, 1.0), (21, 0, 3.4, 3.8, 3.8, 1.2)]),               # pelvis
          yloft("frame", [(21, 0, 2.4, 2.8, 2.8, 0.8), (25, 0, 2.6, 3, 3, 0.8)]),                # waist
          yloft("armor", [(25, 0, 3.2, 4.5, 4, 1.2), (33, 0, 3.5, 5, 4.5, 1.4), (36, 0, 3, 4, 4, 1.2)]),
          xdrum(-7, 7, 19, 0, 2, "joint")]
    for y in (22, 24):
        ct.append(box([-3, y, -3], [2, y, -3], "recess"))                    # waist ribs
    for x in (-4, 3):
        ct.append(box([x, 17, -4], [x, 20, -4], "plate"))                     # pelvis plates
    hd = [yloft("armor", [(28, 0, 1.8, 6.5, 1, 0.6), (35, 0, 2.2, 7, 1, 0.8), (36, 0, 1.8, 6, 1, 0.5)]),
          box([-2, 33, -7], [1, 33, -7], "glow")]
    dome = [loft("y", [(36, disc(0, 1.5, 2.8)), (38, disc(0, 1.5, 2.6)), (39, disc(0, 1.5, 1.6))], "frame")]
    side = [(26, 6, 2.4, 4.2, 4, 1.0), (33, 6.3, 2.7, 4.8, 4.4, 1.2), (35, 6, 2.4, 4, 4, 1.0)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    g = [box([-9, 28, -6], [-5, 30, -6], "plate")]
    for x in (-8, -6):
        g.append(erase([x, 29, -6], [x, 29, -6]))                            # X-pulse ports
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 33, -4)),
            part("ct_dome", "CT", dome, parent="ct", pivot=(0, 37, 1.5)),
            part("lt", "LT", lt, parent="ct", pivot=(-6.5, 31, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-7, 29, -6))], [-7.5, 29.5, -6.0]


def leg():
    thigh = [yloft("armor", [(13, LX, 2.6, 3, 3, 0.9), (20, LX, 2.8, 3.3, 3.2, 1.0)])]
    shin = [yloft("armor", [(2, LX, 3.4, 4.2, 4, 1.4), (6, LX, 3, 3.6, 3.4, 1.2), (13, LX, 2.4, 2.8, 2.8, 0.8)]),
            box([-7, 13, -3], [-4, 13, 2], "joint")]                                             # knee band
    foot = [yloft("armor", [(0, LX, 2.6, 5, 3.2, 0.8), (2, LX, 2.2, 3.4, 2.6, 0.6)])]
    for z in (-4, -2):
        foot.append(box([-8, 0, z], [-3, 0, z], "recess"))                   # tread
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [ball(-11.5, 36, 0, 3.6, "armor")]                                  # shoulder dome
    upper = [yloft("frame", [(27, -12, 1.6, 1.8, 1.8, 0.5), (34, -12, 1.8, 2, 2, 0.5)])]
    fore = [zloft("armor", [(-8, -11.5, 24.5, 2.6, 2.8, 1.0), (3, -11.5, 24.5, 2.6, 2.8, 1.0)]),
            box([-14, 23, -4], [-14, 26, 1], "recess")]                      # side grille
    g, m = tube(-11.5, 24.5, -6, -12, 1.9)                                   # Gauss rifle
    g.insert(1, loft("z", [(-12, ring(-11.5, 24.5, 2.4)), (-11, ring(-11.5, 24.5, 2.4))], "frame"))
    return [part("la", "LA", sh, parent="lt", pivot=(-10.5, 35, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11.5, 32, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11.5, 26, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11.5, 24.5, -8))], m


def parts(sheet):
    bd, tm = body()
    bd += [mirrored(p) for p in bd[3:]]
    la, am = arm()
    ll = leg()
    flip = lambda v: [-v[0], v[1], v[2]]  # noqa: E731
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": flip(tm), "LA": am, "RA": flip(am)})
