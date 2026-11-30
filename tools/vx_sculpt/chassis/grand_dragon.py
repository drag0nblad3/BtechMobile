"""Grand Dragon DRG-10K, sculpted from the TRO line art, a painted plate and
the miniature.

Read off the art (~38 cells tall):
  a hunched torso (23-33) that juts forward into a long wedge nose; the
  cockpit a slit high on the nose with two horn antennae behind it; a grid
  of MRM 20 ports in the left front of the nose; big round drum shoulders
  with flat end caps facing out; a snub-nose PPC forearm on the right, a
  left hand with the ER medium lasers under its wrist; heavy legs with big
  knee blocks and long flat feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "grand_dragon_drg10k"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/grand_dragon/House_Kurita_Command_Lance_-_Grand_Dragon.jpg",
              "/mnt/project-files/voxel/references/grand_dragon/Grand_Dragon.jpg",
              "/mnt/project-files/voxel/references/grand_dragon/Grand_Dragon_RGilClan_v24.png"]
SIGNATURE = ("hunched torso jutting into a long wedge nose with an MRM port grid and twin horns, big round drum "
             "shoulders, a snub PPC forearm, heavy legs with big knee blocks")
FEATURES = [
    "hunched torso jutting forward into a long wedge nose",
    "cockpit slit high on the nose, two horn antennae behind it",
    "grid of MRM 20 ports in the left front of the nose",
    "big round drum shoulders with flat end caps facing out",
    "snub-nose PPC forearm on the right",
    "left hand with ER medium lasers under the wrist",
    "heavy legs with big knee blocks, long flat feet",
]
PROPORTIONS = {"legs": 0.46}
ASSEMBLIES = ["hd", "lt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(17, 0, 2.8, 3.2, 3.2, 0.9), (21, 0, 3.2, 3.6, 3.6, 1.1)]),                # pelvis
          yloft("armor", [(21, 0, 3, 4, 3.6, 1.2), (25, 0, 3.6, 6.5, 4.2, 1.6), (31, 0, 3.6, 7, 4.4, 1.6),
                          (34, 0, 3, 5.5, 4, 1.2)]),
          xdrum(-6, 6, 19, 0, 1.8, "joint")]
    hd = [yloft("armor", [(27, 0, 2.6, 8.6, 0, 0.8), (31, 0, 3.4, 8.2, 0, 1.0), (35, 0, 2.4, 6.4, 0, 0.6)]),
          box([-2, 32, -8], [1, 32, -8], "glow")]
    for x in (-2, 1):
        for k in range(4):
            hd.append(box([x, 35 + k, -3 + k], [x, 35 + k, -2 + k], "frame"))   # swept horns
    lt = [yloft("armor", [(23, -5, 2.2, 4.4, 3.6, 1.0), (32, -5.4, 2.4, 5, 4, 1.2)])]
    lg, lm = tube_box(-7, 23, -9, 4, 2, 4)                                    # MRM 20 grid
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 32, -5)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 28, 0)),
            part("lt_gun", "LT", lg, parent="lt", pivot=(-2.5, 25.5, -8))], lm


def leg():
    thigh = [yloft("armor", [(13, LX, 2.4, 3, 2.8, 0.8), (19, LX, 2.8, 3.4, 3.2, 1.0)])]
    shin = [yloft("armor", [(3, LX, 2.4, 3, 3, 0.8), (9, LX, 2.6, 3.4, 3.2, 0.9), (13, LX, 2.4, 3, 3, 0.8)]),
            box([-7, 10, -5], [-2, 14, -3], "plate")]                                            # knee block
    foot = [yloft("armor", [(0, LX, 2.8, 6.5, 3.4, 0.8), (2, LX, 2.2, 4.4, 2.8, 0.6)])]
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-13, -8, 32, 0, 4.2, "armor"), xdrum(-13.5, -13, 32, 0, 3.2, "plate")]          # drum, end cap
    upper = [yloft("frame", [(25, -10.5, 1.3, 1.5, 1.5, 0.3), (28, -10.5, 1.5, 1.7, 1.7, 0.4)])]
    fore = [zloft("armor", [(-5, -10.5, 23.5, 1.9, 2.1, 0.6), (2, -10.5, 23.5, 2.1, 2.3, 0.7)])]
    hand = [box([-12, 20, -7], [-9, 22, -5], "joint")]
    g, m = tube(-10, 21, -3, -6, 1.12)                                       # ER medium lasers
    g2, _ = tube(-12, 21, -3, -5, 1.12)
    g += g2
    return [part("la", "LA", sh, parent="lt", pivot=(-9.5, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-10.5, 29, 0)),
            part("la_fore", "LA", fore + hand, parent="la_upper", pivot=(-10.5, 24, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11, 21.5, -4))], m, fore


def ppc():
    g, m = tube(10, 23.5, -4, -10, 1.9)                                      # snub-nose PPC
    g.insert(1, loft("z", [(-10, ring(10, 23.5, 2.5)), (-9, ring(10, 23.5, 2.5))], "frame"))
    return part("ra_guns", "RA", g, parent="ra_fore", pivot=(10, 23.5, -6)), m


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    la, lm, fore = arm()
    ra = [mirrored(p) for p in la[:2]]
    ra.append(mirrored(part("la_fore", "LA", fore, parent="la_upper", pivot=(-10.5, 24, 0))))
    rg, rm = ppc()
    ll = leg()
    return bd + la + ra + [rg] + ll + [mirrored(p) for p in ll], {"LT": tm, "LA": lm, "RA": rm}
