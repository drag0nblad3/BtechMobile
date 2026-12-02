"""Dragoon AEM-02, sculpted from the David White line art.

Read off the art (~42 cells tall):
  a wide hunched chest (26-34) with a sloped front, the cockpit a dark
  V canopy on its top middle with two whip antennae behind, slatted grilles
  low on the front; a ball hip under it; the arms roll up over the
  shoulders in big curved housings and come down in front as long forearms
  slanting forward and down, a barrel running out of each: the AC/20 on
  the right, the ER PPC on the left; thick legs with rounded knee pads,
  ribbed shins and wide feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "dragoon_aem02"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/dragoon/Dragoon.jpg"]
SIGNATURE = ("wide hunched chest with a V canopy and twin antennae, arms rolling up over the shoulders in big "
             "curved housings into slanted forearms with long barrels, thick ribbed legs on wide feet")
FEATURES = [
    "wide hunched chest with a sloped front",
    "cockpit a dark V canopy on the top middle, two whip antennae behind",
    "slatted grilles low on the front with the laser ports",
    "ball hip under the chest",
    "arms roll up over the shoulders in big curved housings",
    "long forearms slanting forward and down, a barrel along each: AC/20 right, ER PPC left",
    "thick legs with rounded knee pads, ribbed shins, wide feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ct_guns", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -5


def slant(cx, z0, y0, z1, y1, r, mat, shape=disc):
    """Round section running from (z0, y0) forward to (z1, y1)."""
    return loft("z", [(z1, shape(cx, y1, r)), (z0, shape(cx, y0, r))], mat)


def body():
    ct = [loft("y", [(17, disc(0, 0, 2.6)), (19, disc(0, 0, 3.4)), (22, disc(0, 0, 3.4)), (24, disc(0, 0, 2.6))],
               "frame"),                                                                           # ball hip
          yloft("armor", [(17, 0, 2.6, 3, 3, 0.9), (19, 0, 3, 3.2, 3.2, 1.0)]),
          yloft("armor", [(24, 0, 3.4, 4, 4, 1.4), (30, 0, 4.4, 5, 4.4, 1.8), (34, 0, 3.6, 3.6, 4, 1.4)]),
          xdrum(-6, 6, 18, 0, 1.8, "joint")]
    hd = [yloft("armor", [(31, 0, 2.2, 4.8, 1, 0.8), (35, 0, 2, 3.8, 1, 0.8), (36, 0, 1.4, 2.6, 1, 0.5)]),
          box([-2, 33, -5], [1, 34, -4], "glow"), box([-1, 32, -5], [0, 32, -5], "glow"),          # V canopy
          box([-3, 35, 0], [-3, 40, 0], "frame"), box([2, 35, 0], [2, 40, 0], "frame")]            # antennae
    g = [box([-2, 26, -5], [1, 28, -4], "recess")]
    for y in (26, 28):
        g.append(box([-2, y, -5], [1, y, -5], "frame"))
    lt = [yloft("armor", [(24, -4.5, 2.4, 3.6, 3.6, 1.0), (32, -5, 2.8, 4.4, 4, 1.2)])]
    lg = [box([-7, 26, -5], [-4, 27, -4], "frame"), erase([-6, 26, -5], [-6, 26, -5]),
          erase([-4, 26, -5], [-4, 26, -5])]                                                         # two lasers
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 33, -2)),
            part("ct_guns", "CT", g, parent="ct", pivot=(-0.5, 27, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 29, 0)),
            part("lt_gun", "LT", lg, parent="lt", pivot=(-5.5, 26.5, -4))], [-5.5, 26.5, -5.0]


def leg():
    thigh = [yloft("armor", [(13, LX, 2.8, 3.2, 3.2, 1.0), (19, LX, 3, 3.6, 3.4, 1.2)])]
    shin = [yloft("armor", [(3, LX, 2.8, 3.6, 3.2, 1.0), (13, LX, 3, 3.8, 3.4, 1.2)]),
            loft("z", [(-5, disc(-5, 12, 2)), (-4, disc(-5, 12, 2.2))], "plate")]                     # knee pad
    for y in (5, 7, 9):
        shin.append(box([-7, y, -4], [-3, y, -4], "recess"))                                          # ribs
    foot = [yloft("armor", [(0, LX, 3.4, 6, 3.6, 1.2), (3, LX, 2.8, 4.4, 3, 1.0)])]
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm(side):
    """Curved shoulder housing into a slanted forearm; side -1 left (ER PPC), +1 right (AC/20)."""
    x = -11 if side < 0 else 10
    sh = [ball(x + 0.5, 33, 1, 3.4, "armor")]                                                      # curved housing
    fore = [slant(x + 0.5, 1, 31, -5, 24, 2.4, "armor")]
    r = 1.2 if side < 0 else 1.6
    g = [slant(x + 0.5, -3, 26.5, -8, 21, r, "gun", ring),
         slant(x + 0.5, -6, 23.5, -7, 22.5, r + 0.5, "frame", ring)]
    g.append(erase([x, 21, -8], [x, 21, -8]))
    s, L = ("l", "LA") if side < 0 else ("r", "RA")
    return [part(f"{s}a", L, sh, parent=f"{s}t", pivot=(x + 0.5, 32, 0), joint="shoulder"),
            part(f"{s}a_fore", L, fore, parent=f"{s}a", pivot=(x + 0.5, 28, -2)),
            part(f"{s}a_guns", L, g, parent=f"{s}a_fore", pivot=(x + 0.5, 24, -5))], [x + 0.5, 21.5, -8.0]


def parts(sheet):
    bd, tm = body()
    bd.append(mirrored(bd[3]))
    rg = mirrored(bd[4])
    la, lm = arm(-1)
    ra, rm = arm(1)
    ll = leg()
    return (bd + [rg] + la + ra + ll + [mirrored(p) for p in ll],
            {"CT": [-0.5, 27, -5.0], "LT": tm, "RT": [-tm[0], tm[1], tm[2]], "LA": lm, "RA": rm})
