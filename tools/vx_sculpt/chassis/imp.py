"""Imp IMP-2E, sculpted from the IMP-1A line art and the Wolf's Dragoons and
Wolf Clan sourcebook plates.

Read off the art (~42 cells tall):
  a huge helmet-dome torso (22-41), round on top, with a dark visor band
  across its front; two small laser ports under the visor, a PPC barrel low
  in each side; round ring sockets at the shoulders; the left arm a short
  gun barrel straight out of its socket, the right a big LRM 15 box held
  forward with its port grid at the front; a plated skirt round the waist;
  thick blocky straight legs on big feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "imp_imp2e"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/imp/IMP-1A_Imp.jpg",
              "/mnt/project-files/voxel/references/imp/Imp_WolfsDragoonsSB.jpg",
              "/mnt/project-files/voxel/references/imp/Imp_WCSB.png"]
SIGNATURE = ("huge helmet-dome torso with a dark visor band, ring shoulder sockets, short gun-barrel left arm, big "
             "LRM box right forearm, plated skirt, thick blocky straight legs")
FEATURES = [
    "huge helmet-dome torso, round on top",
    "dark visor band across the front",
    "two small laser ports under the visor, a PPC barrel low in each side",
    "round ring sockets at the shoulders",
    "left arm a short gun barrel out of its socket",
    "right forearm a big LRM 15 box with its port grid at the front",
    "plated skirt round the waist",
    "thick blocky straight legs on big feet",
]
PROPORTIONS = {"legs": 0.45}
ASSEMBLIES = ["hd", "ct_gun", "lt_gun", "rt_gun", "la_guns", "ra_lrm"]

LX = -4

DOME = [(22, 0, 5.6, 5, 5, 1.6), (27, 0, 7.4, 6.4, 6, 2.6), (33, 0, 7.4, 6.4, 6, 2.8), (38, 0, 5.6, 5, 5, 2.4),
        (41, 0, 2.6, 2.4, 2.4, 1.0)]


def body():
    ct = [yloft("armor", DOME),
          yloft("plate", [(17, 0, 4.6, 4.2, 4, 1.0), (22, 0, 5, 4.6, 4.4, 1.2)]),                 # skirt
          xdrum(-6, 6, 18, 0, 1.8, "joint")]
    for x in (-3, 0, 2):
        ct.append(box([x, 18, -5], [x, 21, -5], "recess"))                   # skirt plates
    hd = [box([-4, 30, -6], [3, 33, -3], "armor"), box([-5, 31, -7], [4, 32, -7], "glow")]      # visor band
    g = [box([-2, 27, -7], [1, 28, -6], "plate"), erase([-2, 27, -7], [-2, 27, -7]), erase([1, 27, -7], [1, 27, -7])]
    lt = [yloft("armor", DOME), erase([-4, 20, -9], [9, 43, 9])]             # left part of the dome
    pg, pm = tube(-5.5, 26.5, -4, -9, 1.3)                                   # PPC
    pg.insert(1, loft("z", [(-7, ring(-5.5, 26.5, 1.8)), (-6, ring(-5.5, 26.5, 1.8))], "frame"))
    return [part("ct", "CT", ct, pivot=(0, 30, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 31.5, -5)),
            part("ct_gun", "CT", g, parent="ct", pivot=(-0.5, 27.5, -6)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 30, 0)),
            part("lt_gun", "LT", pg, parent="lt", pivot=(-5.5, 26.5, -6))], [-1.5, 27.5, -7.0], pm


def leg():
    thigh = [yloft("armor", [(12, LX, 2.6, 3, 3, 0.8), (19, LX, 3, 3.4, 3.2, 0.9)])]
    shin = [yloft("armor", [(3, LX, 3, 3.6, 3.2, 0.9), (12, LX, 3, 3.6, 3.2, 0.9)]),
            box([-6, 9, -4], [-3, 12, -4], "plate")]                                              # knee plate
    foot = [yloft("armor", [(0, LX, 3.4, 6, 3.6, 1.0), (3, LX, 2.8, 4, 3, 0.7)])]
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-10, -7, 30.5, 0, 2.6, "joint"), xdrum(-10, -9, 30.5, 0, 1.4, "recess")]       # ring socket
    upper = [yloft("frame", [(27, -10.5, 1.3, 1.5, 1.5, 0.3), (31, -10.5, 1.5, 1.7, 1.7, 0.4)])]
    return [part("la", "LA", sh, parent="lt", pivot=(-8.5, 30.5, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-10.5, 30, 0))]


def parts(sheet):
    bd, cm, tm = body()
    bd.insert(4, mirrored(bd[3]))
    bd.append(mirrored(bd[5]))
    la = arm()
    ra = [mirrored(p) for p in la]
    la.append(part("la_fore", "LA", [zloft("armor", [(-3, -10.5, 28.5, 2, 2, 0.6), (1, -10.5, 28.5, 2, 2, 0.6)])],
                   parent="la_upper", pivot=(-10.5, 28.5, 0)))
    g, lm = tube(-10.5, 28.5, -1, -10, 1.12)                                 # medium laser
    g.insert(1, loft("z", [(-6, ring(-10.5, 28.5, 1.6)), (-4, ring(-10.5, 28.5, 1.6))], "frame"))
    la.append(part("la_guns", "LA", g, parent="la_fore", pivot=(-10.5, 28.5, -5)))
    ra.append(part("ra_fore", "RA", [zloft("armor", [(-3, 9.5, 27.5, 1.8, 1.8, 0.6), (1, 9.5, 27.5, 1.8, 1.8, 0.6)])],
                   parent="ra_upper", pivot=(9.5, 27.5, 0)))
    lg, rm = tube_box(8, 25, -11, 2, 2, 1)                                   # LRM 15
    lg.insert(0, box([7, 24, -10], [13, 30, -2], "armor"))
    ra.append(part("ra_lrm", "RA", lg, parent="ra_fore", pivot=(10, 27, -6)))
    ll = leg()
    flip = lambda v: [-v[0], v[1], v[2]]  # noqa: E731
    return (bd + la + ra + ll + [mirrored(p) for p in ll],
            {"CT": cm, "LT": tm, "RT": flip(tm), "LA": lm, "RA": rm})
