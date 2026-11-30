"""Hermes III HER-4K, sculpted from the Shrapnel 23 line art, with the
Hermes II plates for the shared head and limbs.

Read off the art (~40 cells tall):
  a broad blocky chest (24-34) with a short fat large laser barrel jutting
  from each side of its front; a rounded helmet head with a dark visor slot,
  a fin at each side and an antenna; big block shoulders; blocky forearms
  ending in fists; a belted waist with a codpiece plate; chunky straight
  legs with knee plates and big toed block feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hermes_iii_her4k"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hermes_iii/Hermes_III_6K_Shrapnel_23.jpg",
              "/mnt/project-files/voxel/references/hermes_iii/HER-HermesII.png",
              "/mnt/project-files/voxel/references/hermes_iii/Hermes_II_XTROM.jpg"]
SIGNATURE = ("broad blocky chest with a fat large laser barrel jutting from each side, finned helmet head with a "
             "visor slot, block shoulders, fists on both arms, chunky legs with knee plates and toed feet")
FEATURES = [
    "broad blocky chest",
    "short fat large laser barrel jutting from each side of the chest front",
    "rounded helmet head with a dark visor slot, side fins and an antenna",
    "big block shoulders",
    "blocky forearms ending in fists",
    "belted waist with a codpiece plate",
    "chunky straight legs with knee plates and big toed block feet",
]
PROPORTIONS = {"legs": 0.48}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun"]

LX = -4.5


def body():
    ct = [yloft("armor", [(17, 0, 2.8, 3.2, 3.2, 0.8), (21, 0, 3, 3.4, 3.4, 0.9)]),                 # pelvis
          yloft("frame", [(21, 0, 2.4, 2.8, 2.8, 0.6), (24, 0, 2.4, 2.8, 2.8, 0.6)]),             # belted waist
          yloft("armor", [(24, 0, 3, 3.8, 3.6, 1.0), (29, 0, 3.6, 4.6, 4, 1.2), (34, 0, 3.2, 4, 3.6, 1.0)]),
          xdrum(-6, 6, 19, 0, 1.8, "joint"),
          box([-1, 17, -4], [0, 22, -4], "plate")]                                                # codpiece
    hd = [yloft("armor", [(33, -0.5, 2, 2.8, 2.2, 0.5), (37, -0.5, 2.2, 3, 2.4, 0.8), (40, -0.5, 1.4, 2, 1.8, 0.6)]),
          box([-2, 36, -4], [1, 36, -4], "glow")]                                                 # visor slot
    for x in (-3, 2):
        hd.append(box([x, 36, -2], [x, 40, 0], "plate"))                     # side fins
    hd.append(box([1, 40, 1], [1, 42, 1], "frame"))                          # antenna
    lt = [yloft("armor", [(25, -5.4, 2.4, 4, 3.6, 0.9), (33, -5.6, 2.4, 4.2, 3.6, 1.0)])]
    g, m = tube(-5, 29, -4, -13, 1.5)                                        # large laser
    for z in (-11, -7):
        g.insert(1, loft("z", [(z, ring(-5, 29, 2)), (z + 2, ring(-5, 29, 2))], "frame"))
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 36, -1)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 29, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-5.5, 28.5, -5))], m


def leg():
    thigh = [yloft("armor", [(12, LX, 2.4, 3, 2.8, 0.8), (19, LX, 2.8, 3.4, 3.2, 1.0)])]
    shin = [yloft("armor", [(3, LX, 2.4, 3, 2.8, 0.7), (12, LX, 2.6, 3.2, 3, 0.8)]),
            box([-6, 9, -5], [-3, 12, -4], "plate")]                                             # knee plate
    foot = [yloft("armor", [(0, LX, 3, 5.5, 3.4, 0.8), (3, LX, 2.4, 3.4, 2.8, 0.6)])]
    for x in (-6, -4):
        foot.append(box([x, 0, -6], [x, 1, -6], "recess"))                   # toe lines
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-10, -8, 31, 0, 2, "joint"),
          yloft("armor", [(29, -10.5, 2.2, 3, 3, 0.8), (35, -10.5, 2, 2.8, 2.8, 0.8)])]               # block shoulder
    upper = [yloft("frame", [(25, -11, 1.4, 1.6, 1.6, 0.3), (31, -11, 1.6, 1.8, 1.8, 0.4)])]
    fore = [zloft("armor", [(-5, -11, 23.5, 2, 2, 0.6), (2, -11, 23.5, 2.2, 2.2, 0.6)]),
            box([-12, 22, -8], [-10, 25, -6], "joint")]                                           # fist
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11, 29, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11, 25, 0))]


def parts(sheet):
    bd, tm = body()
    bd += [mirrored(p) for p in bd[2:]]
    la = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": [-tm[0], tm[1], tm[2]]})
