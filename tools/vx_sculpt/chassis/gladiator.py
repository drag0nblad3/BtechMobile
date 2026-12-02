"""Gladiator GLD-7R, sculpted from the 3075 line art and the Shrapnel painting.

Read off the art (~40 cells tall):
  a round domed torso (25-36) split by a raised centre ridge that runs down
  into a face with a triangular visor; a ribbed collar band under it over a
  boxy pelvis; two exhaust stacks rising behind the dome; a tall launcher
  tower on the right shoulder with the SRM 4 ports in its front; the right
  forearm a long hexagonal plasma rifle with the fist above it; a block
  left shoulder and a forearm with the twin laser ports over a fist; heavy
  legs with knee plates and big rounded boots.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "gladiator_gld7r"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/gladiator/Gladiator_3075.jpg",
              "/mnt/project-files/voxel/references/gladiator/Gladiator_Shrapnel015.jpg"]
SIGNATURE = ("round domed torso split by a centre ridge with a triangular-visor face, ribbed collar, twin "
             "exhaust stacks, a launcher tower on the right shoulder over a long hexagonal plasma rifle arm")
FEATURES = [
    "round domed torso split by a raised centre ridge",
    "face with a triangular visor low on the ridge",
    "ribbed collar band over a boxy pelvis",
    "two exhaust stacks rising behind the dome",
    "tall launcher tower on the right shoulder, SRM 4 and small laser ports in its front",
    "right forearm a long hexagonal plasma rifle with the fist above it",
    "block left shoulder, forearm with twin laser ports over a fist",
    "heavy legs with knee plates and big rounded boots",
]
PROPORTIONS = {"legs": 0.47}
ASSEMBLIES = ["hd", "ct_stacks", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(17, 0, 3.4, 3.8, 3.6, 1.2), (22, 0, 3.6, 4, 3.8, 1.3)]),                 # pelvis
          yloft("frame", [(22, 0, 3.4, 3.8, 3.6, 1.0), (25, 0, 3.6, 4, 3.8, 1.0)]),               # collar band
          loft("y", [(25, disc(0, 0, 4.6)), (29, disc(0, 0, 5.6)), (33, disc(0, 0, 5.2)), (36, disc(0, 0, 3.6))],
               "armor"),
          xdrum(-6, 6, 19, 0, 1.8, "joint")]
    for x in (-3, -1, 1, 3):
        ct.append(box([x, 22, -4], [x, 24, -4], "recess"))                   # collar ribs
    hd = [yloft("armor", [(26, 0, 1.4, 6.2, 0, 0.5), (33, 0, 1.4, 6.0, 0, 0.5), (37, 0, 1, 4.2, 0, 0.3)]),
          box([-1, 28, -7], [0, 30, -7], "glow"), box([-2, 30, -7], [1, 30, -7], "glow")]           # visor
    stacks = []
    for x in (-3, 2):
        stacks.append(loft("y", [(34, disc(x + 0.5, 2.5, 1.2)), (41, disc(x + 0.5, 2.5, 1.2))], "frame"))
        stacks.append(erase([x, 41, 2], [x, 41, 2]))
    lt = [yloft("armor", [(26, -5, 2, 3.6, 3.4, 1.0), (33, -5.4, 2.2, 3.8, 3.6, 1.2)])]
    g = [box([6, 33, -4], [11, 43, 1], "armor"), box([7, 42, -5], [10, 43, -5], "plate")]                              # launcher tower
    for x, y in [(7, 39), (9, 39), (7, 37), (9, 37), (7, 34), (9, 34)]:
        g.append(erase([x, y, -4], [x, y, -3]))                              # SRM 4 and small laser ports
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 31, -5)),
            part("ct_stacks", "CT", stacks, parent="ct", pivot=(0, 36, 2.5)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 30, 0)),
            part("rt_gun", "RT", g, parent="rt", pivot=(8.5, 37, -1))], [7.5, 39.5, -4.0]


def leg():
    thigh = [yloft("armor", [(12, LX, 2.6, 3.2, 3, 1.0), (18, LX, 3, 3.6, 3.4, 1.1)])]
    shin = [yloft("armor", [(3, LX, 2.6, 3.2, 3, 0.9), (8, LX, 2.8, 3.8, 3.4, 1.1), (12, LX, 2.6, 3.4, 3, 1.0)]),
            box([-7, 8, -4], [-2, 12, -4], "plate")]                                             # knee plate
    foot = [loft("y", [(0, disc(-4.5, -1.5, 3.6)), (2, disc(-4.5, -1.5, 3.2)), (3, disc(-4.5, -1, 2.2))], "armor")]
    return [part("ll", "LL", thigh, pivot=(LX, 18, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [yloft("armor", [(29, -10.5, 2.2, 2.6, 2.6, 0.5), (36, -10.5, 2.2, 2.6, 2.6, 0.5)])]    # block shoulder
    upper = [yloft("frame", [(25, -10.5, 1.3, 1.5, 1.5, 0.3), (30, -10.5, 1.5, 1.7, 1.7, 0.4)])]
    fore = [zloft("armor", [(-5, -10.5, 23.5, 1.9, 2.2, 0.6), (3, -10.5, 23.5, 2.1, 2.4, 0.7)])]
    fist = [box([-12, 20, -8], [-9, 22, -6], "joint")]
    g, m = tube(-10, 24, -4, -6, 1.12)                                       # ER medium lasers
    g2, _ = tube(-12, 24, -4, -6, 1.12)
    g += g2
    return [part("la", "LA", sh, parent="lt", pivot=(-9.5, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-10.5, 29, 0)),
            part("la_fore", "LA", fore + fist, parent="la_upper", pivot=(-10.5, 24, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11, 24, -5))], m, fore


def rifle():
    g, m = tube(10, 21, -3, -17, 1.5)                                        # plasma rifle
    g.insert(1, loft("z", [(-12, ring(10, 21, 2.2)), (-4, ring(10, 21, 2.2))], "frame"))
    return part("ra_guns", "RA", g, parent="ra_fore", pivot=(10, 21, -6)), m


def parts(sheet):
    bd, tm = body()
    bd.insert(4, mirrored(bd[3]))
    la, lm, fore = arm()
    ra = [mirrored(p) for p in la[:2]]
    fist = [box([8, 25, -6], [11, 27, -3], "joint")]                         # fist above the rifle
    ra.append(mirrored(part("la_fore", "LA", fore, parent="la_upper", pivot=(-10.5, 24, 0))))
    ra[-1]["shapes"] = ra[-1]["shapes"] + fist
    rg, rm = rifle()
    ll = leg()
    return bd + la + ra + [rg] + ll + [mirrored(p) for p in ll], {"RT": tm, "LA": lm, "RA": rm}
