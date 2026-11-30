"""Wolf Trap (Tora) WFT-1, sculpted from the 3050 Upgrade and 3050 line art.

Read off the art (~44 cells tall):
  a round helmet head (38-43) with a visor slit, round ear pods and two
  antennas, on a neck ring; an angular chest (26-37) with the LRM 10 box
  set in its front below the head; two medium laser ports in the left
  torso; a small round drum on the back of the left shoulder; the right
  arm is one long LB 10-X: a ribbed jacket and a stepped muzzle cone; the
  left arm has a blocky pauldron and a clawed hand; a wide hip skirt; long
  blocky legs on broad feet with a heel spur.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "wolf_trap_tora_wft1"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/wolf_trap/3050U_Wolf_Trap.jpg",
              "/mnt/project-files/voxel/references/wolf_trap/3050_WolfTrap.jpg"]
SIGNATURE = "round-helmeted medium with one long ribbed LB 10-X right arm and an LRM box in its chest"
FEATURES = [
    "round helmet head with a visor slit, round ear pods and two antennas",
    "angular chest with the LRM 10 box set in its front below the head",
    "two medium laser ports in the left torso",
    "small round drum on the back of the left shoulder",
    "right arm is one long LB 10-X: ribbed jacket, stepped muzzle cone",
    "left arm: blocky pauldron and a clawed hand",
    "wide hip skirt, long blocky legs on broad feet with a heel spur",
]
PROPORTIONS = {"legs": 0.44}  # antenna tips included
ASSEMBLIES = ["hd", "ct_rack", "lt_guns", "lt_drum", "ra_guns", "la_pad"]

LX = -4.5


def body():
    ct = [yloft("armor", [(20, 0, 3.5, 3.5, 3, 1.0), (24, 0, 5, 4, 3.5, 1.2)]),        # hip skirt
          yloft("armor", [(24, 0, 3, 3.5, 3, 1.0), (27, 0, 3.5, 4.5, 3.5, 1.0), (36, 0, 3.5, 5, 4, 1.2),
                          (37, 0, 3, 4, 3.5, 1.0)]),
          xdrum(-6, 6, 21, 0, 1.6, "joint"),
          loft("y", [(37, disc(0, 0, 2)), (38, disc(0, 0, 2))], "frame")]               # neck ring
    hd = [ball(0, 40.5, -0.5, 3.3), box([-2, 40, -4], [1, 40, -4], "glow"),
          box([-2, 41, -4], [1, 41, -4], "recess"), box([-1, 37, -4], [0, 39, -4], "recess"),
          xdrum(-4, -2.5, 40, -0.5, 1.5, "armor"), xdrum(2.5, 4, 40, -0.5, 1.5, "armor"),   # ear pods
          box([-3, 43, 0], [-3, 47, 0], "frame"), box([2, 43, 1], [2, 48, 1], "frame")]
    rack, m = tube_box(-3, 28, -6, 3, 2, 2, "armor")
    side = [(27, 4.5, 1.8, 4, 3.5, 0.8), (35, 5, 2.2, 4.5, 3.8, 0.9), (37, 4.8, 1.8, 3.5, 3.2, 0.7)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    rt = [yloft("armor", [(y, cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    lg, lm = [], None
    for cy in (32, 30):
        g, mm = tube(-5, cy, -3, -6, 0.9)
        lg += g
        lm = lm or mm
    drum = [loft("z", [(1, ring(-5, 39, 1.8)), (4, ring(-5, 39, 1.8))], "frame"),
            box([-6, 37, 2], [-4, 37, 3], "frame")]
    return [part("ct", "CT", ct, pivot=(0, 30, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 39, 0)),
            part("ct_rack", "CT", rack, parent="ct", pivot=(0, 30, -5)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 31, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(5, 31, 0)),
            part("lt_guns", "LT", lg, parent="lt", pivot=(-5, 31, -4)),
            part("lt_drum", "LT", drum, parent="lt", pivot=(-5, 38, 2))], {"CT": m, "LT": lm}


def leg():
    thigh = [yloft("armor", [(11, LX, 2.2, 3, 3, 0.8), (20, LX, 2.6, 3.4, 3, 1.0)])]
    shin = [yloft("armor", [(3, LX, 2.2, 3, 3, 0.8), (11, LX, 2.6, 3.6, 3, 1.0)]),
            box([-6, 8, -5], [-4, 12, -5], "plate")]                     # knee plate
    foot = [yloft("armor", [(0, LX, 3.2, 6, 4.5, 1.0), (1, LX, 3, 5.5, 4.2, 1.0), (3, LX, 2.2, 3.5, 3, 0.7)]),
            box([-5, 0, 5], [-4, 1, 6], "armor")]                        # heel spur
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 3, 0), joint="ankle")]


def arms(sheet):
    la = [ball(-8.5, 34, 0, 2.2, "joint")]
    pad = [yloft("plate", [(33, -9, 2.6, 3.2, 3.2, 0.9), (37, -9, 2.6, 3.4, 3.4, 1.0), (38, -8.5, 2, 2.6, 2.6, 0.7)])]
    upper = [loft("y", [(27, disc(-9, 0, 1.6)), (33, disc(-9, 0, 1.8))], "armor")]
    fore = [zloft("armor", [(-6, -9, 25.5, 1.8, 2, 0.6), (1, -9, 25.5, 1.8, 2, 0.6)])]
    if sheet["hands"]["LA"]:
        for x in (-10, -8):                                              # claw fingers
            fore.append(box([x, 23, -8], [x, 25, -6], "joint"))
    ra = [ball(8.5, 34, 0, 2.2, "joint")]
    rup = [loft("y", [(28, disc(9, 0, 1.8)), (33, disc(9, 0, 2))], "armor")]
    jacket = [zloft("armor", [(-10, 9, 27, 2.6, 2.6, 1.0), (2, 9, 27, 2.6, 2.6, 1.0)])]
    for z in (-8, -6, -4, -2, 0):
        jacket.append(box([6, 27, z], [6, 27, z], "recess"))             # jacket ribs
    g, m = tube(9, 27, -10, -18, 1.4, "armor")
    g.insert(1, loft("z", [(-14, ring(9, 27, 2)), (-10, ring(9, 27, 2.4))], "armor"))   # muzzle cone
    return [part("la", "LA", la, parent="lt", pivot=(-8.5, 34, 0), joint="shoulder"),
            part("la_pad", "LA", pad, parent="la", pivot=(-9, 35, 0)),
            part("la_upper", "LA", upper, parent="la", pivot=(-9, 33, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-9, 27, 0)),
            part("ra", "RA", ra, parent="rt", pivot=(8.5, 34, 0), joint="shoulder"),
            part("ra_upper", "RA", rup, parent="ra", pivot=(9, 33, 0)),
            part("ra_fore", "RA", jacket, parent="ra_upper", pivot=(9, 28, 0)),
            part("ra_guns", "RA", g, parent="ra_fore", pivot=(9, 27, -10))], {"RA": m}


def parts(sheet):
    bd, mz = body()
    ar, am = arms(sheet)
    mz.update(am)
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], mz
