"""Daikyu DAI-01, sculpted from the TRO 3055 and 3055 Upgrade line art.

Read off the art (~40 cells tall):
  a long egg of a torso lying level on top of a narrow hip drum, rounded
  at the front where a dark visor slit wraps the nose, tapering to a point
  at the back; a row of five LRM tubes along the underside of the nose; a
  round launcher housing with a big bore on the left top side; long arms
  hung below the egg, the forearms held level and forward, an Ultra AC/5
  barrel along the underside of each and big fists, the left forearm
  fatter with the ER PPC beside it; thick legs, big rounded thighs, heavy
  shins and split-toed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "daikyu_dai01"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/daikyu/DAI-Daikyu.png",
              "/mnt/project-files/voxel/references/daikyu/3055u_Daikyu.jpg"]
SIGNATURE = ("long level egg torso with a wrapped visor at the front and a pointed tail, round launcher on the "
             "left top, long arms with level forearms carrying Ultra AC barrels, thick legs on split-toed feet")
FEATURES = [
    "long egg torso lying level on a narrow hip drum",
    "dark visor slit wrapping the rounded nose, pointed tail at the back",
    "row of five LRM tubes along the underside of the nose",
    "round launcher housing with a big bore on the left top side",
    "long arms, forearms level and forward with an Ultra AC/5 barrel underneath and big fists",
    "left forearm fatter with the ER PPC beside the autocannon",
    "thick legs: big rounded thighs, heavy shins, split-toed feet",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "lt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(17, 0, 2.6, 3, 3, 0.9), (20, 0, 3, 3.2, 3.2, 1.0)]),                      # pelvis
          loft("y", [(20, disc(0, 0.5, 2.6)), (24, disc(0, 0.5, 3.2))], "frame"),                    # hip drum
          zloft("armor", [(-5, 0, 28, 4, 3.6, 2.0), (-3, 0, 28.5, 5, 4.2, 2.8),
                          (3, 0, 29, 4.6, 4, 2.6), (7, 0, 29.5, 3.2, 2.8, 1.8), (10, 0, 30, 2, 1.6, 0.9),
                          (12, 0, 30.5, 1, 0.8, 0.3)]),
          xdrum(-6, 6, 18, 0, 1.6, "joint"), erase([-4, 26, -5], [-4, 26, -5]), erase([3, 26, -5], [3, 26, -5])]
    hd = [zloft("armor", [(-8, 0, 28.5, 2.4, 2.4, 1.0), (-6, 0, 29, 3.6, 3.2, 1.6), (-3, 0, 29.5, 3.8, 3.2, 1.6)]),
          box([-4, 30, -8], [3, 30, -7], "glow")]                                                    # wrapped visor
    lt = [zloft("armor", [(-4, -3, 28.5, 2.6, 3.2, 1.0), (4, -3, 29, 2.6, 3.2, 1.0)])]
    g = [loft("z", [(-6, disc(-5, 31.5, 1.8)), (3, disc(-5, 31.5, 1.8))], "armor")]                  # launcher housing
    g.insert(1, loft("z", [(-7, ring(-5, 31.5, 1.8)), (-6, ring(-5, 31.5, 1.8))], "frame"))
    g.append(erase([-6, 31, -7], [-5, 32, -6]))                                                     # bore
    lrm = [box([-4, 24, -7], [3, 25, -3], "frame")]
    for x in (-4, -2, 0, 2):
        lrm.append(erase([x, 25, -7], [x, 25, -7]))
    lrm.append(erase([3, 25, -7], [3, 25, -7]))                                                     # LRM 5 row
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 29, -5)),
            part("ct_lrm", "CT", lrm, parent="ct", pivot=(0, 25, -6)),
            part("lt", "LT", lt, parent="ct", pivot=(-3, 28.5, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-5, 31.5, -2))], [-5.0, 31.5, -7.0]


def leg():
    thigh = [yloft("armor", [(12, LX, 2.2, 2.6, 2.6, 0.8), (16, LX, 2.6, 3.2, 3, 1.1), (19, LX, 2.4, 2.8, 2.8, 0.9)])]
    shin = [yloft("armor", [(3, LX, 2, 2.6, 2.6, 0.7), (8, LX, 2.6, 3.2, 3, 1.0), (12, LX, 2.2, 2.6, 2.6, 0.8)])]
    foot = [yloft("armor", [(0, LX, 2.8, 6.5, 3, 0.9), (2, LX, 2.2, 4, 2.4, 0.6)]),
            erase([-5, 0, -8], [-5, 1, -4])]                                                        # split toes
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm(side):
    """One arm; side -1 is the left (ER PPC beside the autocannon)."""
    x = 10 if side > 0 else -11
    sh = [xdrum(-11, -7, 27, 0, 2, "joint") if side < 0 else xdrum(6, 10, 27, 0, 2, "joint")]
    upper = [yloft("armor", [(21, x, 1.6, 1.8, 1.8, 0.5), (27, x, 1.8, 2, 2, 0.5)])]
    fore = [zloft("armor", [(-9, x, 20, 2, 2, 0.7), (2, x, 20, 2, 2, 0.7)])]
    for dx in (-1, 0, 1):
        fore.append(box([x + dx, 19, -12], [x + dx, 21, -10], "joint"))                             # fist
    g, m = tube(x, 17, -8, -12, 0.9)                                                                 # Ultra AC/5
    if side < 0:
        g += tube(x - 2, 19, -8, -12, 0.9)[0]                                                        # ER PPC
        g.insert(1, loft("z", [(-9, ring(x - 2, 19, 1.4)), (-8, ring(x - 2, 19, 1.4))], "frame"))
    s, L = ("l", "LA") if side < 0 else ("r", "RA")
    par = "lt" if side < 0 else "rt"
    return [part(f"{s}a", L, sh, parent=par, pivot=(8 * side, 27, 0), joint="shoulder"),
            part(f"{s}a_upper", L, upper, parent=f"{s}a", pivot=(x, 26, 0)),
            part(f"{s}a_fore", L, fore, parent=f"{s}a_upper", pivot=(x, 21, 0)),
            part(f"{s}a_guns", L, g, parent=f"{s}a_fore", pivot=(x, 18, -9))], m


def parts(sheet):
    bd, tm = body()
    bd.append(mirrored(bd[3]))
    la, lm = arm(-1)
    ra, rm = arm(1)
    ll = leg()
    return bd + la + ra + ll + [mirrored(p) for p in ll], {"LT": tm, "LA": lm, "RA": rm}
