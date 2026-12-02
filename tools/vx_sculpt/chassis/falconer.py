"""Falconer FLC-8R, sculpted from the 3055 TRO and Upgrade line art and the
Shattered Fortress painting.

Read off the art (~38 cells tall):
  a low hunched torso (22-31) pushed forward between the legs with a
  fighter-style cockpit nose pod jutting from its front, a barred bubble
  canopy on top of the nose and two antennae behind it; two long
  rounded housings run back over the top; small medium laser ports in each
  side torso front; slim arms from round shoulder joints, a thin ER PPC
  barrel along the left forearm and a fat Gauss barrel along the right;
  wide-set straight legs, each thigh carrying a tall angular blade that
  rises past the hip to a point beside the top housings, on long flat feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "falconer_flc8r"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/falconer/FLC-Falconer.png",
              "/mnt/project-files/voxel/references/falconer/Falconer_S24.jpg",
              "/mnt/project-files/voxel/references/falconer/3055u_Falconer.jpg"]
SIGNATURE = ("low hunched torso with a fighter-style canopy nose and two long top housings, thin ER PPC and fat Gauss "
             "forearms, wide legs with tall angular thigh blades rising past the hips")
FEATURES = [
    "low hunched torso pushed forward between the legs",
    "fighter-style cockpit nose pod jutting forward, barred bubble canopy on top, two antennae behind",
    "two long rounded housings running back over the top",
    "medium laser ports in each side torso front",
    "thin ER PPC barrel along the left forearm, fat Gauss barrel along the right",
    "wide-set straight legs: each thigh carries a tall angular blade rising past the hip to a point",
    "long flat feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -6


def body():
    ct = [yloft("armor", [(17, 0, 2.6, 3, 3, 0.8), (21, 0, 3, 3.4, 3.4, 1.0)]),                    # pelvis
          yloft("armor", [(21, 0, 2.8, 4.5, 3.5, 1.2), (25, 0, 3.4, 6.5, 4, 1.6), (29, 0, 3.2, 7, 4.5, 1.6),
                          (31, 0, 2.4, 6, 4, 1.2)]),
          xdrum(-7, 7, 19, 0, 1.6, "joint"),
          erase([-3, 30, -7], [2, 31, 0])]                                   # seat for the nose pod
    hd = [zloft("armor", [(-10, 0, 27.5, 1.4, 1.2, 0.5), (-8, 0, 28, 2.6, 2.2, 1.0), (-3, 0, 28.5, 3, 2.6, 1.2),
                          (1, 0, 28.5, 2.6, 2.4, 1.0)]),                                         # cockpit nose pod
          zloft("glow", [(-8, -0.5, 30, 1, 0.8, 0.3), (-6, -0.5, 31, 1.8, 1.2, 0.6), (-3, -0.5, 31.5, 2, 1.4, 0.7),
                         (-2, -0.5, 31.2, 1.4, 1, 0.5)])]                                        # bubble canopy
    for z in (-6, -4):
        hd.append(box([-2, 31, z], [1, 31, z], "frame"))                     # canopy bars
    for x in (-2, 1):
        hd.append(box([x, 30, 0], [x, 36, 0], "frame"))                      # antennae
    lt = [yloft("armor", [(22, -5, 2, 4, 3.5, 1.0), (28, -5.3, 2.4, 5, 4, 1.2), (30, -5, 2, 4.5, 3.6, 1.0)]),
          zloft("armor", [(-3, -3.8, 32, 1.4, 1.4, 0.5), (-1, -3.8, 32.5, 2.4, 2.4, 0.9), (7, -3.8, 32.5, 2.4, 2.4, 0.9),
                          (10, -3.8, 32, 1.6, 1.6, 0.5)])]                                       # top housing
    g = [box([-7, 24, -5], [-4, 26, -5], "plate")]
    for x in (-6, -5):
        g.append(erase([x, 25, -5], [x, 25, -5]))                            # medium laser ports
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 30, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 27, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-5.5, 25, -5))], [-5.5, 25.5, -5.0]


def leg():
    thigh = [yloft("armor", [(12, LX, 2, 2.4, 2.4, 0.7), (19, LX, 2.2, 2.8, 2.6, 0.8)])]
    for y in range(10, 35):
        w = 2 if y < 28 else (1 if y < 32 else 0)
        zb = -4 + (y - 10) * 7 // 24                                         # leans back as it rises
        d = 4 if y < 26 else (3 if y < 31 else 1)
        thigh.append(box([-11 + (2 - w), y, zb], [-9, y, zb + d], "plate"))      # thigh blade
    thigh.append(box([-9, 12, -3], [-8, 19, 1], "plate"))                  # blade root
    shin = [yloft("armor", [(2, LX, 2, 2.8, 2.6, 0.7), (8, LX, 2.4, 3.2, 3, 0.9), (12, LX, 2, 2.6, 2.6, 0.7)])]
    for y in range(5, 12):
        shin.append(box([-7, y, -4 - (y - 5) // 3], [-5, y, -3], "plate"))                     # angled shin plate
    foot = [yloft("armor", [(0, LX, 2.6, 6.5, 3.5, 0.8), (2, LX, 2.2, 4.5, 2.8, 0.6)])]
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-9.5, -7.5, 27, 0, 2, "joint")]
    upper = [yloft("frame", [(21, -10.5, 1.2, 1.4, 1.4, 0.3), (27, -10.5, 1.4, 1.6, 1.6, 0.4)])]
    fore = [zloft("armor", [(-6, -10.5, 20.5, 1.5, 1.7, 0.5), (2, -10.5, 20.5, 1.7, 1.9, 0.6)])]
    g, m = tube(-11, 21, -6, -14, 1.12)                                      # ER PPC
    g.insert(1, loft("z", [(-9, ring(-11, 21, 1.6)), (-8, ring(-11, 21, 1.6))], "frame"))
    return [part("la", "LA", sh, parent="lt", pivot=(-8.5, 27, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-10.5, 26, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-10.5, 21, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11, 21, -7))], m


def gauss():
    g, m = tube(10, 20, -6, -12, 1.8)                                        # Gauss rifle
    g.insert(1, loft("z", [(-12, ring(10, 20, 2.3)), (-11, ring(10, 20, 2.3))], "frame"))
    return part("ra_guns", "RA", g, parent="ra_fore", pivot=(10, 20, -7)), m


def parts(sheet):
    bd, tm = body()
    bd += [mirrored(p) for p in bd[2:]]
    la, lm = arm()
    rg, rm = gauss()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la[:3]] + [rg] + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": [-tm[0], tm[1], tm[2]], "LA": lm, "RA": rm})
