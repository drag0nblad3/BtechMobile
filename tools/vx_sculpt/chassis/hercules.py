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

LX = -5


def body():
    ct = [yloft("armor", [(17, 0, 3.4, 3.8, 3.8, 1.0), (21, 0, 3.6, 4, 4, 1.1)]),                  # pelvis
          yloft("armor", [(21, 0, 3, 3.4, 3.4, 1.1), (24, 0, 3.6, 4, 4, 1.4), (27, 0, 3, 3.4, 3.4, 1.1)]),
          yloft("frame", [(27, 0, 3.8, 4.2, 4.2, 1.0), (28, 0, 3.8, 4.2, 4.2, 1.0)]),             # turret ring
          yloft("armor", [(28, 0, 4.2, 5.2, 4.8, 1.2), (36, 0, 3.8, 4.8, 4.4, 1.1)]),
          xdrum(-7, 7, 19, 0, 2, "joint")]
    for y in (23, 25):
        ct.append(box([-2, y, -5], [1, y, -5], "recess"))                    # waist ribs
    for x in range(-3, 3, 2):
        ct.append(box([x, 27, -5], [x, 27, -5], "recess"))                   # ring teeth
    hd = [yloft("armor", [(34, -0.5, 2.4, 4.2, 1.8, 0.6), (38, -0.5, 2.4, 4.2, 2, 1.0), (40, -0.5, 1.6, 2.8, 1.4, 0.6)])]
    for x in (-2, -1, 0, 1):
        hd.append(box([x, 37, -5], [x, 39, -5], "glow" if x in (-1, 0) else "recess"))       # slotted visor
    lt = [yloft("armor", [(28, -6.4, 3, 4.8, 4.4, 1.0), (36, -6.4, 2.8, 4.6, 4.2, 1.0)])]
    g, m = tube_box(-8, 36, -2, 1, 1, 3)                                     # Streak SRM 2
    g.insert(0, box([-8, 36, -1], [-6, 37, 1], "armor"))
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 37, -1)),
            part("lt", "LT", lt, parent="ct", pivot=(-6.5, 31, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-7, 37, 0))], m


def ppc():
    g, m = tube(6, 32, -4, -15, 1.3)                                         # ER PPC
    g.insert(0, box([4, 30, -6], [8, 34, -4], "armor"))                     # barrel housing
    g.insert(1, loft("z", [(-11, ring(6, 32, 1.8)), (-9, ring(6, 32, 1.8))], "frame"))
    return part("rt_gun", "RT", g, parent="rt", pivot=(6, 32, -5)), m


def leg():
    thigh = [yloft("armor", [(12, LX, 3, 3.8, 3.4, 1.0), (19, LX, 3.4, 4.2, 3.8, 1.2)])]
    shin = [yloft("armor", [(3, LX, 3.2, 4, 3.6, 1.0), (8, LX, 3.4, 4.2, 3.8, 1.1), (12, LX, 3.2, 4, 3.6, 1.0)]),
            box([-8, 9, -5], [-3, 12, -4], "plate")]                                             # knee plate
    foot = [yloft("armor", [(0, LX, 3.6, 6.6, 4, 1.0), (3, LX, 3, 4.2, 3.4, 0.8)])]               # wedge foot
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-11, -9, 32, 0, 2.2, "joint"),
          yloft("armor", [(28, -12.5, 2.8, 4, 4, 1.2), (37, -12.5, 2.6, 3.6, 3.6, 1.2)])]          # shoulder housing
    upper = [yloft("frame", [(23, -12.5, 1.8, 2, 2, 0.4), (29, -12.5, 2, 2.2, 2.2, 0.5)])]
    fore = [zloft("armor", [(-7, -12.5, 22, 2.6, 2.6, 0.8), (3, -12.5, 22, 2.8, 2.8, 0.9)])]
    return [part("la", "LA", sh, parent="lt", pivot=(-10, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-12.5, 28, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-12.5, 23.5, 0))]


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    pg, pm = ppc()
    la = arm()
    ra = [mirrored(p) for p in la]
    la[2]["shapes"] = la[2]["shapes"] + [box([-14, 19, -10], [-11, 23, -8], "joint")]          # fist
    lg, lm = tube(-12, 24.5, -4, -10, 1.12)                                  # medium pulse laser
    la.append(part("la_guns", "LA", lg, parent="la_fore", pivot=(-12, 24.5, -6)))
    rg, rm = tube(12, 22, -4, -17, 1.6)                                      # LB 10-X
    rg.insert(1, loft("z", [(-10, ring(12, 22, 2.2)), (-8, ring(12, 22, 2.2))], "frame"))
    ra.append(part("ra_guns", "RA", rg, parent="ra_fore", pivot=(11.5, 22, -8)))
    ll = leg()
    return (bd + [pg] + la + ra + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": pm, "LA": lm, "RA": rm})
