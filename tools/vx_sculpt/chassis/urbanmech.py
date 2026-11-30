"""UrbanMech UM-R60, sculpted from the Salvage Box plastic miniature and the
UM-R63 line art.

Read off the mini (dome top to feet ~720 px ~ 32 cells, 22 px per cell):
  one round 'trash can' body (17-28) as wide as half the height, a ring of
  armour at the top with the visor slits, a low dome over it (28-32) and two
  antenna rods behind; a round pelvis bowl with a chevron (13-17); thin
  thighs into big egg-shaped shins (2-11) on flat wedge feet. The right arm
  is a big gun housing on the shoulder with the barrel out of its front; the
  left arm is a small box with a round laser lens.
"""
import math

from sculpt import ball, box, disc, erase, loft, part, tube, tube_box, xdrum, yloft  # noqa: F401

UNIT = "urbanmech_umr60"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/urbanmech/Salvage_Box_UrbanMech_-_UrbanMech.jpg",
              "/mnt/project-files/voxel/references/urbanmech/UM-R63_UrbanMech.jpg"]
SIGNATURE = "squat round 'trash can' body on egg-shaped shins: a gun housing for a right arm, a laser box for a left"
FEATURES = [
    "round 'trash can' body as wide as half the height",
    "armour ring at the top with visor slits, low dome above it",
    "two antenna rods on the back of the dome",
    "round pelvis bowl with a chevron",
    "thin thighs into big egg-shaped shins on flat wedge feet",
    "right arm: big gun housing on the shoulder, barrel out of its front",
    "left arm: small box with a round laser lens",
]
PROPORTIONS = {"legs": 0.42}  # antenna tips included
VARIANTS = ["urbanmech_umaiv", "urbanmech_umr60l", "urbanmech_umr68", "urbanmech_umr69",
            "urbanmech_umr70", "urbanmech_umr80", "urbanmech_umr93"]
ASSEMBLIES = ["hd", "hd_rods", "la_guns", "ra_guns", "lt_gun"]

LX = -4
CAN = [(18, 5.6), (19, 6.8), (20, 7.3), (24, 7.6), (25, 8.0), (27, 8.0), (28, 7.2)]


def can(r, lo=-99.0, hi=99.0, n=24):
    """Round body section in (x, z), clipped to lo <= x <= hi (same vertex count)."""
    return [(min(hi, max(lo, r * math.sin(2 * math.pi * i / n))), -r * math.cos(2 * math.pi * i / n))
            for i in range(n)]


def body(sheet):
    ct = [loft("y", [(y, can(r)) for y, r in CAN], "armor"),
          loft("y", [(12, disc(0, 0, 2.6)), (13, disc(0, 0, 3.8)), (16, disc(0, 0, 4.8)), (18, disc(0, 0, 5.2))], "armor"),
          xdrum(-4.5, 4.5, 15, 0, 1.5, "joint"),                        # hip axle
          box([-4, 26, -8], [3, 26, -8], "recess"), box([-3, 26, -8], [-1, 26, -8], "glow"),
          box([1, 26, -8], [2, 26, -8], "glow"), box([-1, 21, -8], [0, 22, -8], "recess")]                        # visor slits
    for d in range(3):                                                  # pelvis chevron
        ct.append(box([-d - 1, 13 + d, -5], [-d - 1, 13 + d, -5], "recess"))
        ct.append(box([d, 13 + d, -5], [d, 13 + d, -5], "recess"))
    hd = [loft("y", [(28, can(7.0)), (29, can(6.3)), (30, can(4.8)), (31, can(2.8))], "armor"),
          box([-1, 31, -1], [0, 31, 0], "frame")]                      # hatch
    rods = [box([-4, 30, 3], [-3, 31, 4], "frame"), box([-4, 32, 4], [-4, 35, 4], "frame"),
            box([-2, 30, 4], [-1, 31, 5], "frame"), box([-2, 32, 5], [-2, 35, 5], "frame")]
    lt = [loft("y", [(y, can(r, hi=-3.5)) for y, r in CAN], "armor")]
    rt = [loft("y", [(y, can(r, lo=3.5)) for y, r in CAN], "armor")]
    if sheet["torso"].get("LT"):
        gun, m = tube(-4, 21, -4, -7, 1.1)
    else:
        gun, m = [box([-5, 20, -6], [-4, 22, -6], "plate")], None
    return [part("ct", "CT", ct, pivot=(0, 22, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 29, 0)),
            part("hd_rods", "HD", rods, parent="hd", pivot=(-3, 31, 4)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 22, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(5, 22, 0)),
            part("lt_gun", "LT", gun, parent="lt", pivot=(-4, 21, -5))], m


def legs():
    out = []
    for s in (-1, 1):
        x = LX * s
        n = "l" if s < 0 else "r"
        thigh = [yloft("frame", [(10, x, 1.4, 1.8, 1.8, 0.5), (15, x, 1.7, 2.1, 2.1, 0.6)])]
        shin = [loft("y", [(2, disc(x, 0.5, 2.6)), (4, disc(x, 0.3, 3.5)), (6, disc(x, 0.3, 3.8)),
                           (9, disc(x, 0.3, 3.0)), (10, disc(x, 0.3, 2.0))], "armor"),
                box([int(x) - 1 if s < 0 else int(x), 6, -4], [int(x) if s < 0 else int(x) + 1, 6, -4], "recess")]
        foot = [yloft("armor", [(0, x, 3, 5.5, 3.5, 1.0), (1, x, 2.8, 4.5, 3.2, 0.9), (2, x, 2.2, 3, 2.6, 0.7)])]
        N = n.upper()
        out += [part(n + "l", N + "L", thigh, pivot=(x, 15, 0), joint="hip"),
                part(n + "l_shin", N + "L", shin, parent=n + "l", pivot=(x, 10, 0), joint="knee"),
                part(n + "l_foot", N + "L", foot, parent=n + "l_shin", pivot=(x, 2, 0), joint="ankle")]
    return out


def right_weapon(w):
    """The gun out of the front of the right housing; (shapes, muzzle)."""
    name = w["name"]
    if "MRM" in name or "Arrow" in name:
        return tube_box(8, 20, -6, 3, 2, 3, "armor")
    if w["size"] >= 3:                                                  # AC/20: fat short barrel
        g, m = tube(10.5, 23.5, -4, -9, 2.3)
        return g + [erase([9, 22, -9], [11, 24, -9])], m
    g, m = tube(10.5, 23.5, -4, -14, 1.9, "armor")
    if "Rotary" in name:                                                # clustered bores
        g = g[:1] + [erase([x, y, -14], [x, y, -14]) for x in (9, 11) for y in (22, 24)]
        m = [9.5, 22.5, -14.0]
    elif "PPC" in name or "Plasma" in name:
        g += [loft("z", [(-13, disc(10.5, 23.5, 2.3)), (-11, disc(10.5, 23.5, 2.3))], "frame")]
    else:
        g += [loft("z", [(-6, disc(10.5, 23.5, 2.2)), (-5, disc(10.5, 23.5, 2.2))], "frame")]
    return g, m


def arms(sheet):
    ra = [xdrum(6.5, 9, 24, 0, 1.8, "joint")]
    house = [yloft("armor", [(19, 11, 3, 3.5, 3.5, 1.0), (28, 11, 3, 4, 4, 1.0), (29, 11, 2.5, 3.4, 3.4, 0.8)]),
             box([14, 22, -2], [14, 25, 1], "recess"),                  # side window
             box([10, 29, -1], [12, 30, 1], "frame")]                    # top sight
    rg, rm = right_weapon(sheet["arms"]["RA"][0])
    la = [xdrum(-9, -6.5, 23, 0, 1.6, "joint")]
    lbox = [yloft("armor", [(20, -10.5, 2, 3, 3, 0.8), (26, -10.5, 2, 3, 3, 0.8)])]
    lg, lm = tube(-10, 23, -2, -5, 1.1)
    lg += [loft("z", [(-4, disc(-10, 23, 1.8)), (-3, disc(-10, 23, 1.8))], "frame")]   # lens ring
    return [part("ra", "RA", ra, parent="rt", pivot=(8, 24, 0), joint="shoulder"),
            part("ra_fore", "RA", house, parent="ra", pivot=(11, 24, 0)),
            part("ra_guns", "RA", rg, parent="ra_fore", pivot=(10.5, 23.5, -4)),
            part("la", "LA", la, parent="lt", pivot=(-8, 23, 0), joint="shoulder"),
            part("la_fore", "LA", lbox, parent="la", pivot=(-10.5, 23, 0)),
            part("la_guns", "LA", lg, parent="la_fore", pivot=(-10, 23, -3))], {"RA": rm, "LA": lm}


def parts(sheet):
    bd, lt_m = body(sheet)
    ar, mz = arms(sheet)
    if lt_m:
        mz["LT"] = lt_m
    return bd + legs() + ar, mz
