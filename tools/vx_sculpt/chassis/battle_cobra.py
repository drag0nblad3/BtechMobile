"""Battle Cobra Prime, sculpted from the Clan Support Star miniature and the
TRO line art.

Read off the mini (~38 cells tall):
  a pointed cockpit prow (24-34) between two big wing-like side torsos that
  rise up and out in a V, ribbed vent grilles on their fronts and round
  caps on their outer ends; a big round drum under the cockpit; arms hang
  from the wing tips into long round forearm guns held forward, the large
  pulse laser bore over the small one; reverse-jointed legs, thick shin
  blocks on a slim hock, split-toed block feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "battle_cobra"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/battle_cobra/Clan_Support_Star_-_Battle_Cobra.jpg",
              "/mnt/project-files/voxel/references/battle_cobra/Battlecobra.jpg"]
SIGNATURE = ("pointed cockpit prow between two vented wing torsos rising in a V, a round drum below, "
             "long round gun forearms hanging from the wing tips")
FEATURES = [
    "pointed cockpit prow in the middle",
    "two big wing-like side torsos rising up and out in a V",
    "ribbed vent grilles on the wing fronts, round caps on the outer ends",
    "big round drum under the cockpit",
    "arms hang from the wing tips into long round forearm guns",
    "large pulse laser bore over a small pulse laser bore",
    "reverse-jointed legs: thick shin blocks on a slim hock, split-toed block feet",
]
PROPORTIONS = {"legs": 0.47}
ASSEMBLIES = ["hd", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [loft("y", [(17, disc(0, 0, 3.4)), (19, disc(0, -0.5, 5)), (23, disc(0, -0.5, 5)), (25, disc(0, 0, 3.6))],
               "armor"),                                                   # round drum
          box([-3, 21, -5], [2, 21, -5], "recess"),
          yloft("armor", [(24, 0, 3, 4.5, 4, 1.0), (30, 0, 3, 5, 4, 1.0), (33, 0, 2, 4, 3.5, 0.6)]),
          xdrum(-6, 6, 18, 0, 1.6, "joint")]
    hd = [yloft("armor", [(24, 0, 3, 7, 0, 1.4), (28, 0, 3.4, 8.5, 0, 1.6), (33, 0, 3, 8, 0, 1.4), (36, 0, 1.6, 5.5, 0, 0.6)]),
          box([-1, 31, -9], [0, 32, -9], "glow"), box([-2, 27, -9], [1, 27, -9], "recess")]
    lt = []
    for k in range(8):                                                     # wing rising up and out
        x = -4 - k
        y0 = 26 + (3 * k) // 4
        lt.append(box([x, y0, -4], [x, y0 + 5, 4], "armor"))
        if k % 2 and k < 7:
            lt.append(box([x, y0 + 1, -5], [x, y0 + 4, -5], "recess"))      # vent ribs
    lt.append(xdrum(-13, -11, 34, 0, 2.8, "armor"))                        # wing-tip cap
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 30, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-7, 30, 0))], {}


def leg():
    thigh = [yloft("armor", [(11, LX, 2.2, 2.8, 2.8, 0.7), (18, LX, 2.5, 3, 3, 0.8)])]
    shin = [yloft("armor", [(6, LX, 2.6, 3.4, 3.6, 0.9), (11, LX, 2.8, 3.6, 3.4, 1.0)]),
            box([-6, 7, -4], [-4, 10, -4], "plate")]
    tarsus = [yloft("frame", [(2, LX, 1.5, 1.6, 1.6, 0.5), (6, LX, 1.7, 1.8, 1.8, 0.5)])]
    foot = [yloft("armor", [(0, LX, 2.8, 5.5, 3.5, 0.9), (2, LX, 2.4, 3.6, 3, 0.7)]),
            erase([-5, 0, -6], [-4, 1, -4])]                                  # split toes
    return [part("ll", "LL", thigh, pivot=(LX, 18, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 6, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-14, -12, 31, 0, 1.8, "joint")]
    upper = [yloft("frame", [(23, -13, 1.4, 1.6, 1.6, 0.5), (31, -13, 1.6, 1.8, 1.8, 0.5)])]
    fore = [loft("z", [(-9, ring(-13, 22, 2.3)), (2, ring(-13, 22, 2.3))], "armor")]   # long round forearm
    g, m = tube(-13, 23, -6, -12, 1.1)                                     # large pulse barrel
    g.insert(1, loft("z", [(-12, ring(-13, 23, 1.7)), (-11, ring(-13, 23, 1.7))], "frame"))
    s, _ = tube(-13, 20, -6, -10, 0.8)                                     # small pulse under it
    g += s
    return [part("la", "LA", sh, parent="lt", pivot=(-13, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-13, 29, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-13, 23, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-13, 22, -8))], m


def parts(sheet):
    bd, mz = body()
    bd.append(mirrored(bd[2]))
    la, m = arm()
    mz.update({"LA": m, "RA": [-m[0], m[1], m[2]]})
    ll = leg()
    return bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll], mz
