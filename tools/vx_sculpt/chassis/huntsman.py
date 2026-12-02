"""Huntsman (Nobori-nin) Prime, sculpted from the Invading Clans line art, the
MWO render and the Clan Heavy Battle Star painting.

Read off the art (~38 cells tall):
  a hunched shield-shaped torso (21-33), its front a pentagon with a wide
  dark cockpit window slit high in the centre, a round sensor eye on top and
  a tall spike fin above it; grilles under the chest; tall box pods on the
  side torsos rising above the shoulders, the right one an LRM 10 grid, the
  left a flamer port; stubby forearms that end in gun clusters (the left a
  ring of Streak tubes over two lasers, the right an autocannon barrel with
  two lasers); reverse-jointed legs with round knee discs and flat feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "huntsman"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/huntsman/Noborinin.jpg",
              "/mnt/project-files/voxel/references/huntsman/MWO_Huntsman.png",
              "/mnt/project-files/voxel/references/huntsman/Clan_Heavy_Battle_Star_-_Huntsman.jpg"]
SIGNATURE = ("hunched pentagon shield torso with a wide window slit, sensor eye and tall spike fin on top, tall box "
             "pods on the side torsos, stubby gun-cluster forearms, reverse-jointed legs with knee discs")
FEATURES = [
    "hunched shield-shaped torso, pentagon front",
    "wide dark cockpit window slit high in the centre",
    "round sensor eye on top with a tall spike fin above it",
    "grilles under the chest",
    "tall box pods on the side torsos rising above the shoulders, LRM grid on the right",
    "stubby forearms ending in gun clusters: Streak ring left, autocannon barrel right",
    "reverse-jointed legs with round knee discs and flat feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(17, 0, 2.6, 3, 3, 0.8), (20, 0, 3, 3.4, 3.4, 0.9)]),                     # pelvis
          yloft("armor", [(20, 0, 2, 3.6, 3, 0.8), (24, 0, 3.8, 5, 3.6, 1.4), (30, 0, 4, 5, 3.8, 1.6),
                          (33, 0, 2.6, 3.6, 3, 1.0)]),                                            # pentagon shield
          xdrum(-6, 6, 18.5, 0, 1.6, "joint")]
    for x in (-3, -1, 1):
        ct.append(box([x, 22, -4], [x, 24, -4], "recess"))                   # chest grilles
    hd = [box([-3, 29, -5], [2, 32, -1], "armor"), box([-3, 29, -6], [2, 30, -6], "glow"),
          box([-2, 31, -6], [1, 31, -6], "glow"),                                                 # cockpit, window slit
          xdrum(-2, 1, 33, -1, 1.6, "armor"), box([-1, 33, -3], [0, 33, -3], "glow"),           # sensor eye
          box([-1, 34, -1], [0, 39, 0], "plate")]                                                # spike fin
    lt = [yloft("armor", [(22, -5.8, 2.2, 4, 3.4, 0.9), (31, -6, 2.4, 4.2, 3.4, 1.0)]),
          box([-10, 27, -4], [-6, 35, 3], "armor")]                                               # side pod
    g = [box([-9, 33, -5], [-7, 34, -5], "plate"), erase([-8, 33, -5], [-8, 33, -5])]       # flamer port
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 31, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-6, 29, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-8, 33.5, -4.5))], [-7.5, 33.5, -5.0]


def lrm():
    g, m = tube_box(5, 29, -5, 2, 1, 2)                                      # LRM 10
    return part("rt_gun", "RT", g, parent="rt", pivot=(7, 30.5, -4.5)), m


def leg():
    thigh = [yloft("armor", [(14, LX, 2.2, 2.8, 2.6, 0.7), (20, LX, 2.6, 3.2, 3, 0.9)])]
    shin = [yloft("armor", [(8, LX, 2, 2.6, 2.4, 0.6), (14, LX, 2.2, 3, 2.6, 0.7)]),
            xdrum(-7, -2, 14, 0, 2, "joint")]                                                     # knee disc
    tarsus = [yloft("frame", [(3, LX, 1.3, 1.5, 1.5, 0.3), (8, LX, 1.5, 1.7, 1.7, 0.4)])]
    foot = [yloft("armor", [(0, LX, 2.4, 5, 3, 0.6), (2, LX, 2, 3.4, 2.4, 0.5), (3, LX, 1.6, 2, 1.8, 0.4)])]
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 14, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 8, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-11, -9, 27, 0, 1.8, "joint")]
    upper = [yloft("frame", [(22, -11.5, 1.3, 1.5, 1.5, 0.3), (27, -11.5, 1.5, 1.7, 1.7, 0.4)])]
    fore = [zloft("armor", [(-5, -11.5, 21.5, 2.2, 2.2, 0.7), (2, -11.5, 21.5, 2.2, 2.2, 0.7)])]
    return [part("la", "LA", sh, parent="lt", pivot=(-10, 27, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11.5, 26, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11.5, 22, 0))]


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    rg, rm = lrm()
    la = arm()
    ra = [mirrored(p) for p in la]
    sg, lm = tube_box(-13, 21, -6, 1, 1, 2)                                  # Streak SRM 6 cluster
    la.append(part("la_guns", "LA", sg, parent="la_fore", pivot=(-11.5, 22, -5)))
    ag, am = tube(11, 22, -4, -11, 1.3)                                      # Ultra AC/2
    for x in (9.5, 12.5):
        t, _ = tube(x, 19.5, -4, -7, 1.0)                                    # ER medium lasers
        ag += t
    ra.append(part("ra_guns", "RA", ag, parent="ra_fore", pivot=(10.5, 21.5, -5)))
    ll = leg()
    return (bd + [rg] + la + ra + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": rm, "LA": lm, "RA": am})
