"""Ebon Jaguar (Cauldron-Born) Prime, sculpted from the Gil Clan line art
and a painted miniature.

Read off the art (~34 cells tall):
  a low, level torso (20-27) ending in a sharp beak of a nose, the canopy
  on top of the beak; a square LRM 10 box with a 2x5 tube face raised on
  the top left, the twin SRM 2 tubes on the top right; the arms are long
  level gun pods at the sides, the Gauss rifle with a big bore and a ring
  on the right, the LB 5-X with a vented muzzle on the left, an ER medium
  laser under the left side of the nose; reverse-jointed legs with long
  thighs, a slim hock and toed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "ebon_jaguar"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/ebon_jaguar/Ebon_Jaguar_RGilClan_v16.png",
              "/mnt/project-files/voxel/references/ebon_jaguar/Cauldron_born_kappa_csj_savage_coyote_cso.jpg"]
SIGNATURE = ("low level torso with a sharp beak nose, an LRM box raised on the top left and twin SRM tubes on "
             "the right, long level gun-pod arms (Gauss right, LB-X left), reverse-jointed legs")
FEATURES = [
    "low, level torso ending in a sharp beak nose, canopy on top of the beak",
    "square LRM 10 box with a 2x5 tube face raised on the top left",
    "twin SRM 2 tubes on the top right",
    "arms are long level gun pods at the sides",
    "Gauss rifle with a big bore and a ring on the right pod",
    "LB 5-X with a vented muzzle on the left pod, ER medium laser under the left of the nose",
    "reverse-jointed legs: long thighs, slim hock, toed feet",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -4


def body():
    ct = [yloft("armor", [(17, 0, 2.6, 3, 3, 0.8), (20, 0, 3, 3.4, 3.4, 1.0)]),                       # pelvis
          zloft("armor", [(-5, 0, 23.5, 3.2, 3, 1.2), (0, 0, 24, 4, 3.4, 1.4), (5, 0, 24, 3.4, 3, 1.2)]),
          xdrum(-6, 6, 19, 0, 1.6, "joint"), erase([-2, 26, -5], [1, 26, -5])]
    hd = [zloft("armor", [(-12, 0, 22.5, 0.6, 0.6, 0.1), (-9, 0, 23, 1.8, 1.4, 0.5), (-6, 0, 23.5, 2.6, 2.4, 0.9),
                          (-3, 0, 24, 3, 2.8, 1.0)]),
          box([-1, 24, -10], [0, 25, -5], "glow")]                                                     # canopy
    for x in (-2, 1):
        hd.append(box([x, 22, -8], [x, 22, -7], "frame"))                                             # beak teeth
    lt = [yloft("armor", [(20, -4.5, 2, 3.6, 3.6, 0.6), (26, -4.5, 2.2, 3.8, 3.8, 0.7)])]
    lrm = [box([-6, 26, -1], [-5, 28, 1], "frame"), box([-9, 28, -3], [-3, 31, 1], "armor")]          # post, box
    lg = [box([-9, 28, -4], [-3, 31, -4], "frame")]
    for x in (-8, -7, -6, -5, -4):
        for y in (29, 30):
            if (x + y) % 2 == 0:
                lg.append(erase([x, y, -4], [x, y, -4]))                                                     # LRM 10 face
    ml = tube(-3, 22, -3, -8, 0.8)[0]                                                                # ER medium laser
    rg = []
    for x in (3, 5):
        rg += tube(x, 28, 2, -4, 0.8)[0]                                                              # SRM 2 tubes
    rg.insert(0, box([2, 26, -1], [5, 28, 2], "frame"))
    return [part("ct", "CT", ct, pivot=(0, 23, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 23.5, -6)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 23, 0)),
            part("lt_box", "LT", lrm, parent="lt", pivot=(-6, 29, 0)),
            part("lt_gun", "LT", lg, parent="lt_box", pivot=(-6, 29.5, -4)),
            part("lt_laser", "LT", ml, parent="lt", pivot=(-3, 22, -5))], \
        {"LT": [-5.5, 29.5, -4.0], "RT": [3.5, 28.5, -4.0]}, rg


def leg():
    thigh = [yloft("armor", [(13, LX, 2.2, 3.4, 2.6, 0.7), (19, LX, 2.6, 3.4, 3, 0.8)])]
    shin = [yloft("armor", [(7, LX, 1.8, 2.4, 3.2, 0.6), (13, LX, 2.2, 2.6, 3.2, 0.7)])]
    tarsus = [yloft("frame", [(3, LX, 1.3, 1.4, 1.4, 0.4), (7, LX, 1.5, 1.6, 1.6, 0.4)])]
    foot = [yloft("armor", [(0, LX, 2.6, 6, 3, 0.8), (2, LX, 2, 3.6, 2.2, 0.5)]),
            erase([-4, 0, -7], [-4, 1, -3])]                                                         # toes
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 7, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm(side):
    """Level gun pod; side -1 left (LB 5-X), +1 right (Gauss rifle)."""
    x = -10 if side < 0 else 10
    sh = [xdrum(-8.5, -6, 24, 0, 1.8, "joint") if side < 0 else xdrum(6, 8.5, 24, 0, 1.8, "joint")]
    pod = [zloft("armor", [(-5, x, 24, 2, 2.2, 0.7), (5, x, 24, 2.2, 2.4, 0.8)])]
    if side < 0:
        g, m = tube(x, 24, -3, -9, 1.3)                                                              # LB 5-X
        g.insert(1, loft("z", [(-9, ring(x, 24, 1.8)), (-7, ring(x, 24, 1.8))], "frame"))
        g += [erase([x - 2, 24, -9], [x - 2, 24, -9]), erase([x + 1, 24, -9], [x + 1, 24, -9])]     # vents
    else:
        g, m = tube(x, 24, -3, -12, 1.3)                                                             # Gauss rifle
        g.insert(1, loft("z", [(-12, ring(x, 24, 1.9)), (-10, ring(x, 24, 1.9))], "frame"))
    s, L = ("l", "LA") if side < 0 else ("r", "RA")
    return [part(f"{s}a", L, sh, parent=f"{s}t", pivot=(7 * side, 24, 0), joint="shoulder"),
            part(f"{s}a_fore", L, pod, parent=f"{s}a", pivot=(x, 24, 0)),
            part(f"{s}a_guns", L, g, parent=f"{s}a_fore", pivot=(x, 24, -6))], m


def parts(sheet):
    bd, mz, rg = body()
    rt = mirrored(bd[2])
    bd += [rt, part("rt_gun", "RT", rg, parent="rt", pivot=(4, 27, 0))]
    la, lm = arm(-1)
    ra, rm = arm(1)
    mz.update({"LA": lm, "RA": rm})
    ll = leg()
    return bd + la + ra + ll + [mirrored(p) for p in ll], mz
