"""Champion CHP-3P, sculpted from the 3050 line art (TRO and Upgrade).

Read off the art (~38 cells tall):
  a sleek rounded pod for a torso (23-33), like a fighter cockpit: a big
  rounded nose with a barred canopy on its top front and two long round
  housings running back along the top; the arms are swept wings at mid
  torso height, a block at each root with laser ports in its front; the
  Ultra autocannon under the right side of the nose, the iNarc launcher in
  the left root block; reverse-jointed legs with long thighs, a slim hock
  and long toed feet with a heel spike.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "champion_chp3p"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/champion/Champion.jpg",
              "/mnt/project-files/voxel/references/champion/3050U_Champion.jpg"]
SIGNATURE = ("sleek fighter-cockpit pod with a barred canopy and two long top housings, swept wing arms with "
             "laser blocks at the roots, reverse-jointed legs on long toed feet")
FEATURES = [
    "sleek rounded pod torso like a fighter cockpit",
    "barred canopy on the top front of the nose",
    "two long round housings running back along the top",
    "arms are swept wings at mid torso height, a laser block at each root",
    "Ultra autocannon under the right side of the nose, iNarc launcher in the left root block",
    "reverse-jointed legs: long thighs, slim hock, long toed feet with a heel spike",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(18, 0, 2.6, 3, 3, 0.8), (24, 0, 3, 3.5, 3.5, 1.0)]),                # pelvis
          zloft("armor", [(-10, 0, 27, 2, 2, 0.8), (-8, 0, 27.5, 3.6, 3.6, 1.6), (-4, 0, 28, 4.6, 4.8, 2.2),
                          (3, 0, 28.5, 4.6, 5, 2.2), (6, 0, 28.5, 3.6, 4, 1.6)]),            # cockpit pod
          xdrum(-6, 6, 20, 0, 1.6, "joint")]
    for x in (-2, 0):
        ct.append(box([x, 24, -8], [x + 1, 24, -8], "recess"))              # nose slots
    hd = [zloft("armor", [(-9, 0, 30, 1.8, 1.4, 0.5), (-5, 0, 31.5, 2.6, 1.8, 0.7), (-2, 0, 32, 2.6, 1.8, 0.7)]),
          box([-2, 32, -9], [1, 33, -6], "glow")]
    for z in (-8, -6):
        hd.append(box([-2, 33, z], [1, 33, z], "frame"))                     # canopy bars
    lt = [yloft("armor", [(24, -5, 1.6, 2.5, 3.5, 0.6), (30, -5, 1.8, 3, 4, 0.7)]),            # flank
          zloft("armor", [(-2, -2.5, 32.5, 1.5, 1.5, 0.5), (0, -2.5, 32.5, 2, 2, 0.7), (6, -2.5, 32.5, 2, 2, 0.7),
                          (8, -2.5, 32.5, 1.3, 1.3, 0.4)])]                                  # top housing
    lg, lm = tube_box(-8, 24, -5, 1, 1, 3, "frame")                          # iNarc
    rg, rm = tube(5, 24, -3, -11, 1.1)                                       # Ultra AC/10
    rg.insert(1, loft("z", [(-11, ring(5, 24, 1.6)), (-10, ring(5, 24, 1.6))], "frame"))
    rt = mirrored(part("lt", "LT", lt, parent="ct", pivot=(-5, 29, 0)))
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 31, -6)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 29, 0)), rt,
            part("lt_gun", "LT", lg, parent="lt", pivot=(-6.5, 25.5, -4)),
            part("rt_gun", "RT", rg, parent="rt", pivot=(5, 24, -5))], {"LT": lm, "RT": rm}


def leg():
    thigh = [yloft("armor", [(14, LX, 2, 2.8, 2.6, 0.7), (20, LX, 2.4, 3.2, 3, 0.8)])]
    shin = [yloft("armor", [(7, LX, 1.8, 2.4, 3, 0.6), (14, LX, 2.2, 2.8, 3.2, 0.7)]),
            box([-5, 9, -3], [-4, 13, -3], "plate")]
    tarsus = [yloft("frame", [(3, LX, 1.3, 1.4, 1.4, 0.4), (7, LX, 1.5, 1.6, 1.6, 0.5)])]
    foot = [yloft("armor", [(0, LX, 2.8, 7, 3, 0.8), (2, LX, 2.2, 4.5, 2.4, 0.6), (3, LX, 1.6, 2.4, 2, 0.4)]),
            erase([-6, 0, -8], [-6, 1, -5]), erase([-4, 0, -8], [-4, 1, -5]),
            box([-5, 0, 3], [-4, 0, 6], "joint")]                                                 # toes, heel spike
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 14, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 7, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-8.5, -7, 27, 0, 1.6, "joint")]
    wing = [box([-11, 25, -6], [-8, 29, 0], "armor")]                        # root block
    for k in range(9):
        x = -12 - k
        wing.append(box([x, 26, -5 + (2 * k) // 3], [x, 27, 5 + k // 4], "plate"))   # swept wing
    g = [box([-11, 26, -7], [-8, 28, -7], "frame")]
    for x in (-10, -8):
        g.append(erase([x, 27, -7], [x, 27, -7]))                            # ER medium laser ports
    return [part("la", "LA", sh, parent="lt", pivot=(-7.5, 27, 0), joint="shoulder"),
            part("la_fore", "LA", wing, parent="la", pivot=(-12, 27, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-9.5, 27, -7))], [-9.5, 27.5, -7.0]


def parts(sheet):
    bd, mz = body()
    la, m = arm()
    mz.update({"LA": m, "RA": [-m[0], m[1], m[2]]})
    ll = leg()
    return bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll], mz
