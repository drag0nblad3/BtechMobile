"""Gunsmith CH11-NG-A, sculpted from the Force Pack line art and the
BattleTech: A Time of War plate.

Read off the art (~38 cells tall):
  a small hunched egg torso (23-32) carrying a fighter-style cockpit pod on
  top, a long glazed canopy over its front; the arms are huge long boxy gun pods held
  level at chest height, each with its three medium laser barrels in a
  cluster at the front and a plated top; reverse-jointed legs: thighs
  forward to the knee, shins back to a slim hock, long toed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "gunsmith_ch11nga"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/gunsmith/Gunsmith.jpg",
              "/mnt/project-files/voxel/references/gunsmith/GunsmithBTAB4.jpg"]
SIGNATURE = ("small hunched torso under a fighter-style canopy pod, huge long boxy gun-pod arms with three laser "
             "barrels clustered at each front, reverse-jointed legs")
FEATURES = [
    "small hunched egg torso",
    "fighter-style cockpit pod on top with a long glazed canopy over its front",
    "arms are huge long boxy gun pods held level",
    "three medium laser barrels clustered at the front of each pod",
    "reverse-jointed legs: angled shin plates, slim hocks, long toed feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "la_guns", "ra_guns"]

LX = -3.5


def body():
    ct = [yloft("armor", [(18, 0, 2.2, 2.6, 2.6, 0.7), (22, 0, 2.6, 3, 3, 0.8)]),                  # pelvis
          yloft("armor", [(22, 0, 2.4, 3.2, 3, 0.9), (27, 0, 3, 4, 3.6, 1.2), (32, 0, 2.8, 3.6, 3.4, 1.0)]),
          xdrum(-5, 5, 20, 0, 1.4, "joint")]
    hd = [zloft("armor", [(-7, -0.5, 31, 1.6, 1.4, 0.5), (-5, -0.5, 31.5, 2.8, 2.4, 1.0), (1, -0.5, 32, 3.2, 2.8, 1.2),
                          (4, -0.5, 32, 2.6, 2.4, 1.0)]),                                        # cockpit pod
          zloft("glow", [(-6, -0.5, 33, 1, 0.8, 0.3), (-4, -0.5, 34, 2, 1.4, 0.6), (-1, -0.5, 34.5, 2.2, 1.6, 0.7),
                         (0, -0.5, 34.5, 1.6, 1.2, 0.5)])]                                       # canopy glass
    hd.append(box([-1, 34, -5], [0, 35, 0], "frame"))                     # canopy spine
    lt = [yloft("armor", [(23, -4.4, 1.8, 3.2, 3, 0.8), (31, -4.8, 2.1, 3.8, 3.2, 0.9)])]
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 33, -0.5)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 28, 0))]


def leg():
    thigh = [yloft("armor", [(14, LX, 1.6, 2.2, 2, 0.5), (20, LX, 2, 2.6, 2.4, 0.6)])]
    shin = [yloft("armor", [(7, LX, 1.5, 2.4, 2, 0.5), (14, LX, 1.8, 2.8, 2.2, 0.6)])]
    for y in range(9, 14):
        shin.append(box([-5, y, -3 - (y - 9) // 2], [-3, y, -3 - (y - 9) // 2], "plate"))   # angled shin plate
    tarsus = [yloft("frame", [(3, LX, 1, 1.2, 1.2, 0.3), (7, LX, 1.2, 1.4, 1.4, 0.3)])]
    foot = [yloft("armor", [(0, LX, 2, 5.5, 2.6, 0.5), (2, LX, 1.6, 3.4, 2, 0.4), (3, LX, 1.2, 1.8, 1.6, 0.3)]),
            erase([-4, 0, -6], [-4, 1, -4])]                                                     # toes
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 14, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 7, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-8, -6.5, 29, 0, 1.8, "joint")]
    pod = [box([-12, 23, -12], [-8, 27, 4], "armor"), box([-12, 28, -10], [-8, 28, 3], "plate"),
           box([-11, 28, 0], [-9, 29, 2], "armor")]   # gun pod
    g = []
    for cx, cy in [(-11, 24), (-9, 24), (-10, 26)]:
        bg, _ = tube(cx + 0.5, cy + 0.5, -10, -15, 1.12)                      # medium lasers
        g += bg
    return [part("la", "LA", sh, parent="lt", pivot=(-7, 29, 0), joint="shoulder"),
            part("la_fore", "LA", pod, parent="la", pivot=(-10, 27, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-10, 25, -13))], [-9.5, 26.5, -15.0]


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[2]))
    la, m = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LA": m, "RA": [-m[0], m[1], m[2]]})
