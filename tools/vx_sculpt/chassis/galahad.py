"""Galahad GLH-3D, sculpted from the 3058 line art and the Shrapnel painting.

Read off the art (~38 cells tall):
  a tall hunched torso (22-35) that bulges forward into a rounded chest, the
  cockpit a domed round hatch on top with a visor slot in its front; boxy
  shoulder blocks; the arms are long gun mounts held level, a long barrel
  on struts over each forearm (Light Gauss on the left, ER PPC on the
  right); a Light PPC muzzle low in the chest; thick legs with big square
  knee plates and wide toed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "galahad_glh3d_laodices"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/galahad/Galahad-1d.jpg",
              "/mnt/project-files/voxel/references/galahad/SLGalahad.jpg"]
SIGNATURE = ("tall hunched rounded torso under a domed round cockpit hatch, boxy shoulders, long barrels on "
             "struts held level over both forearms, thick legs with square knee plates")
FEATURES = [
    "tall hunched torso bulging forward into a rounded chest",
    "cockpit a domed round hatch on top with a visor slot",
    "boxy shoulder blocks",
    "long barrel on struts over each forearm, held level: Light Gauss left, ER PPC right",
    "Light PPC muzzle low in the chest",
    "thick legs with big square knee plates, wide toed feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ct_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(17, 0, 2.6, 3, 3, 0.8), (21, 0, 3, 3.4, 3.4, 1.0)]),                    # pelvis
          yloft("armor", [(21, 0, 2.6, 3.6, 3.4, 1.2), (26, 0, 3.2, 5.6, 4, 2.0), (31, 0, 3.4, 5.6, 4.2, 2.0),
                          (35, 0, 3, 4.5, 4, 1.6)]),
          xdrum(-6, 6, 19, 0, 1.6, "joint")]
    ct.append(erase([-1, 23, -6], [0, 24, -5]))                              # Light PPC socket
    g, cm = tube(-0.5, 23.5, -4, -7, 1.2)
    hd = [loft("y", [(33, disc(0, -1.5, 3.6)), (36, disc(0, -1.5, 3.4)), (38, disc(0, -1.5, 2.4))], "armor"),
          box([-2, 35, -5], [1, 35, -5], "glow")]
    side = [(23, 4.6, 1.8, 3.6, 3.2, 1.0), (28, 5, 2.2, 4.6, 3.8, 1.4), (34, 4.8, 2, 3.8, 3.4, 1.2)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side]),
          xdrum(-8, -6.5, 28, -2, 1.6, "joint")]                                                 # round side port
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("ct_gun", "CT", g, parent="ct", pivot=(-0.5, 23.5, -5)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 35, -1)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 28, 0))], cm


def leg():
    thigh = [yloft("armor", [(13, LX, 2.2, 2.8, 2.6, 0.8), (19, LX, 2.6, 3.2, 3, 0.9)])]
    shin = [yloft("armor", [(3, LX, 2, 2.6, 2.6, 0.7), (9, LX, 2.4, 3.2, 3, 0.9), (13, LX, 2.2, 2.8, 2.6, 0.8)]),
            box([-7, 9, -4], [-2, 13, -3], "plate")]                                             # knee plate
    foot = [yloft("armor", [(0, LX, 3, 6, 3.4, 0.9), (2, LX, 2.4, 4, 2.8, 0.6)]),
            erase([-5, 0, -6], [-5, 1, -4])]                                                     # toes
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm(r_bore):
    sh = [yloft("armor", [(29, -10, 2, 2.6, 2.6, 0.5), (34, -10, 2, 2.6, 2.6, 0.5)])]            # shoulder block
    upper = [yloft("frame", [(25, -10.5, 1.2, 1.4, 1.4, 0.3), (30, -10.5, 1.4, 1.6, 1.6, 0.4)])]
    fore = [zloft("armor", [(-5, -10.5, 24.5, 1.6, 1.8, 0.5), (2, -10.5, 24.5, 1.8, 2, 0.6)])]
    for k in range(5):
        fore.append(box([-11, 25 + k // 2, -5 - k], [-10, 25 + k // 2, -5 - k], "frame"))   # strut
    g, m = tube(-10.5, 28.5, -2, -15, r_bore)                                # long barrel
    g.insert(1, loft("z", [(-6, ring(-10.5, 28.5, r_bore + 0.5)), (-4, ring(-10.5, 28.5, r_bore + 0.5))], "frame"))
    g2, _ = tube(-10.5, 22.5, -4, -13, 1.12)                                 # lower barrel
    g += g2
    return [part("la", "LA", sh, parent="lt", pivot=(-9.5, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-10.5, 29, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-10.5, 25, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-10.5, 25.5, -6))], m


def parts(sheet):
    bd, cm = body()
    bd.append(mirrored(bd[3]))
    la, lm = arm(1.3)
    ra_src, rm = arm(1.6)
    ra = [mirrored(p) for p in ra_src]
    ll = leg()
    return (bd + la + ra + ll + [mirrored(p) for p in ll],
            {"CT": cm, "LA": lm, "RA": [-rm[0], rm[1], rm[2]]})
