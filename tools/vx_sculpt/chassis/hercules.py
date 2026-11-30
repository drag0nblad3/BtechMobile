"""Hercules HRC-LS-9000, sculpted from the 3055 TRO and Upgrade line art and
the CCG Mercenaries painting.

Read off the art (~40 cells tall):
  a tall upper torso (28-36) turning on a geared turret ring over a ribbed
  barrel-shaped waist; a domed cockpit head with a dark slotted visor on top,
  the round Streak SRM 2 launcher behind it on the left; the ER PPC barrel
  jutting forward from the right upper torso; big angular shoulder housings;
  the left forearm a heavy block held forward with a fist, the right forearm
  carrying the long LB 10-X barrel; straight legs with angular thighs,
  blocky shins and wedge feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hercules_hrcls9000"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hercules/HRC-Hercules.png",
              "/mnt/project-files/voxel/references/hercules/3055u_Hercules.jpg",
              "/mnt/project-files/voxel/references/hercules/CCG_Mercenaries_Hercules.jpg"]
SIGNATURE = ("tall upper torso on a geared turret ring over a ribbed waist, domed slotted-visor head, ER PPC "
             "barrel from the right torso, fist left arm, LB 10-X barrel right forearm, straight legs")
FEATURES = [
    "tall upper torso on a geared turret ring over a ribbed barrel waist",
    "domed cockpit head with a dark slotted visor",
    "round Streak SRM 2 launcher on top of the left torso",
    "ER PPC barrel jutting forward from the right upper torso",
    "big angular shoulder housings",
    "left forearm a heavy block held forward with a fist",
    "right forearm carrying the long LB 10-X barrel",
    "straight legs: angular thighs, blocky shins, wedge feet",
]
PROPORTIONS = {"legs": 0.48}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(17, 0, 2.8, 3.2, 3.2, 0.8), (21, 0, 3, 3.4, 3.4, 0.9)]),                 # pelvis
          yloft("armor", [(21, 0, 2.4, 2.8, 2.8, 0.9), (24, 0, 2.8, 3.2, 3.2, 1.1), (27, 0, 2.4, 2.8, 2.8, 0.9)]),
          yloft("frame", [(27, 0, 3.2, 3.6, 3.6, 0.8), (28, 0, 3.2, 3.6, 3.6, 0.8)]),             # turret ring
          yloft("armor", [(28, 0, 3.4, 4.4, 4, 1.0), (36, 0, 3, 4, 3.6, 0.9)]),
          xdrum(-6, 6, 19, 0, 1.8, "joint")]
    for y in (23, 25):
        ct.append(box([-2, y, -4], [1, y, -4], "recess"))                    # waist ribs
    for x in range(-3, 3, 2):
        ct.append(box([x, 27, -4], [x, 27, -4], "recess"))                   # ring teeth
    hd = [yloft("armor", [(34, -0.5, 2.2, 3.6, 1.6, 0.6), (38, -0.5, 2.2, 3.6, 1.8, 1.0), (40, -0.5, 1.4, 2.4, 1.2, 0.6)])]
    for x in (-2, -1, 0, 1):
        hd.append(box([x, 37, -4], [x, 39, -4], "glow" if x in (-1, 0) else "recess"))       # slotted visor
    lt = [yloft("armor", [(28, -5.6, 2.4, 4, 3.6, 0.9), (36, -5.6, 2.2, 3.8, 3.4, 0.8)])]
    g, m = tube_box(-7, 36, -2, 1, 1, 3)                                     # Streak SRM 2
    g.insert(0, box([-7, 36, -1], [-5, 37, 1], "armor"))
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 37, -1)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 31, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-6, 37, 0))], m


def ppc():
    g, m = tube(5, 32, -3, -13, 1.12)                                        # ER PPC
    g.insert(0, box([3, 30, -5], [6, 33, -3], "armor"))                     # barrel housing
    g.insert(1, loft("z", [(-9, ring(5, 32, 1.6)), (-8, ring(5, 32, 1.6))], "frame"))
    return part("rt_gun", "RT", g, parent="rt", pivot=(4.5, 31.5, -4)), m


def leg():
    thigh = [yloft("armor", [(12, LX, 2.4, 3.2, 2.8, 0.9), (19, LX, 2.8, 3.6, 3.2, 1.1)])]
    shin = [yloft("armor", [(3, LX, 2.6, 3.4, 3, 0.8), (12, LX, 2.8, 3.6, 3.2, 0.9)]),
            box([-6, 9, -5], [-3, 12, -4], "plate")]                                             # knee plate
    foot = [yloft("armor", [(0, LX, 3, 6, 3.4, 0.8), (3, LX, 2.4, 3.6, 2.8, 0.6)])]               # wedge foot
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-10, -8, 32, 0, 2, "joint"),
          yloft("armor", [(29, -11, 2.2, 3.4, 3.4, 1.0), (37, -11, 2, 3, 3, 1.0)])]              # shoulder housing
    upper = [yloft("frame", [(24, -11.5, 1.4, 1.6, 1.6, 0.3), (30, -11.5, 1.6, 1.8, 1.8, 0.4)])]
    fore = [zloft("armor", [(-7, -11.5, 22.5, 2, 2, 0.6), (3, -11.5, 22.5, 2.2, 2.2, 0.7)])]
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11.5, 29, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11.5, 24, 0))]


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    pg, pm = ppc()
    la = arm()
    ra = [mirrored(p) for p in la]
    la[2]["shapes"] = la[2]["shapes"] + [box([-13, 20, -10], [-10, 23, -8], "joint")]          # fist
    lg, lm = tube(-11, 24, -4, -9, 1.12)                                     # medium pulse laser
    la.append(part("la_guns", "LA", lg, parent="la_fore", pivot=(-11, 24, -6)))
    rg, rm = tube(11, 22, -4, -16, 1.5)                                      # LB 10-X
    rg.insert(1, loft("z", [(-9, ring(11, 22, 2)), (-7, ring(11, 22, 2))], "frame"))
    ra.append(part("ra_guns", "RA", rg, parent="ra_fore", pivot=(10.5, 22.5, -8)))
    ll = leg()
    return (bd + [pg] + la + ra + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": pm, "LA": lm, "RA": rm})
