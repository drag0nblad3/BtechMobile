"""King Crab KGC-0000, sculpted from the ComStar Command Level II plastic
miniature and the KGC line art.

Read off the mini (feet to shell top ~1100 px ~ 36 cells, 30 px per cell):
  one wide oval carapace (21-34) like a crab shell, lowest at its front
  where the cockpit slit sits, two swept fins on the back; an LRM 15 rack on
  the top left, a large laser barrel on the top right front; the arms hang
  from under the shell sides and reach forward, each a long claw housing
  with upper and lower jaws round an AC/20 bore; thick bent legs on wide
  splayed feet with toes.
"""
import math

from sculpt import box, lift, disc, erase, loft, mirrored, part, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "king_crab_kgc0000"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/king_crab/ComStar_Command_Level_II_-_King_Crab.jpg",
              "/mnt/project-files/voxel/references/king_crab/KGC-King-Crab.png"]
SIGNATURE = "wide oval crab-shell body slung low between thick legs, two long claw arms round AC/20 bores"
FEATURES = [
    "one wide oval carapace like a crab shell, lowest at the front",
    "cockpit slit in the front of the shell",
    "two swept fins on the back of the shell",
    "LRM 15 rack on the top left, large laser barrel on the top right front",
    "arms hang from under the shell sides and reach forward",
    "each arm a long claw housing: upper and lower jaws round an AC/20 bore",
    "thick bent legs on wide splayed feet with toes",
]
PROPORTIONS = {"legs": 0.6}  # the mini crouches; straightened legs
VARIANTS = ["king_crab_kgc000"]
ASSEMBLIES = ["hd", "ct_fins", "lt_rack", "rt_gun", "la_guns", "ra_guns"]

LX = -7
SHELL = [(21, 8.5, 7.5, 6), (22, 11.5, 11, 8.5), (23, 12, 11.5, 9), (24, 11.5, 10.5, 8.8), (26, 9, 6.5, 7.6), (27, 6, 3, 5.6), (28, 3.5, 1.2, 3.5)]


def oval(hw, front, rear, xlo=-99.0, xhi=99.0, zhi=99.0, n=24):
    """Shell section in (x, z), -z forward, clamped to a box (same vertex count)."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        c = math.cos(a)
        z = rear * c if c > 0 else front * c
        pts.append((min(xhi, max(xlo, hw * math.sin(a))), min(zhi, -z)))
    return pts


def shell(**clip):
    return loft("y", [(y, oval(hw, f, r, **clip)) for y, hw, f, r in SHELL], "armor")


def body(sheet):
    ct = [shell(), box([-5, 17, -4], [4, 21, 4], "frame"),
          xdrum(-7.5, 7.5, 19, 0, 1.8, "joint"), erase([-8, 23, -9], [7, 23, -9])]   # hip axle; front sliver
    hd = [loft("y", [(21, oval(8.5, 7.5, 6, -3.5, 3.5, -5)), (24, oval(11.6, 10.6, 8.8, -3.5, 3.5, -7))], "armor"),
          box([-3, 22, -10], [2, 22, -10], "glow"), box([-3, 23, -10], [2, 23, -10], "recess")]
    fins = [box([-4, 27, 2], [3, 27, 5], "plate")]                       # fin root plate
    for x in (-4, 3):
        for k in range(3):
            fins.append(box([x, 28 + k, 3 + k], [x, 28 + k, 5 + k], "plate"))
    lt = [shell(xhi=-4)]
    rt = [shell(xlo=4)]
    rack, rack_m = tube_box(-10, 24, -6, 3, 2, 4, "armor")
    gun, gun_m = tube(6, 27, -3, -11, 1.1)
    gun += [box([5, 26, -4], [7, 28, 1], "armor")]
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 25, -8)),
            part("ct_fins", "CT", fins, parent="ct", pivot=(0, 28, 4)),
            part("lt", "LT", lt, parent="ct", pivot=(-7, 26, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(7, 26, 0)),
            part("lt_rack", "LT", rack, parent="lt", pivot=(-7, 27, -4)),
            part("rt_gun", "RT", gun, parent="rt", pivot=(6, 27, -2))], {"LT": rack_m, "RT": gun_m}


def leg():
    thigh = [yloft("armor", [(10, LX, 2.6, 3.2, 3, 0.9), (18, LX, 3, 3.6, 3.2, 1.0)])]
    shin = [yloft("armor", [(3, LX, 2.4, 3, 3, 0.8), (8, LX, 2.8, 3.6, 3.2, 0.9), (10, LX, 2.8, 4, 3, 1.0)]),
            box([-8, 8, -5], [-6, 11, -5], "plate")]                    # knee pad
    foot = [yloft("armor", [(0, LX, 4, 7, 4.5, 1.2), (1, LX, 3.8, 6.5, 4.2, 1.1), (3, LX, 2.6, 3.5, 3, 0.8)]),
            erase([-9, 0, -7], [-9, 1, -4]), erase([-6, 0, -7], [-6, 1, -4]),   # toes
            box([-8, 0, 4], [-7, 0, 5], "joint")]
    return [part("ll", "LL", thigh, pivot=(LX, 18, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 10, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 3, 0), joint="ankle")]


def arm(sheet):
    sh = [xdrum(-13, -9, 23, 0, 2.2, "joint")]
    upper = [yloft("armor", [(18, -12.5, 2.2, 2.4, 2.4, 0.7), (22, -12.5, 2.4, 2.6, 2.6, 0.8)])]
    claw = [zloft("armor", [(-12, -12.5, 17, 2.7, 3.2, 1.0), (2, -12.5, 17, 2.7, 3.2, 1.0)]),
            box([-15, 19, -17], [-11, 20, -12], "armor"),                # upper jaw
            box([-15, 13, -17], [-11, 14, -12], "armor"),                # lower jaw
            box([-15, 19, -17], [-11, 19, -17], "plate"), box([-15, 14, -17], [-11, 14, -17], "plate")]
    g, m = tube(-12.5, 16.5, -11, -16, 1.6)
    return [part("la", "LA", sh, parent="lt", pivot=(-11, 23, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-12.5, 22, 0)),
            part("la_fore", "LA", claw, parent="la_upper", pivot=(-12.5, 18, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-12.5, 16.5, -12))], m


def parts(sheet):
    bd, mz = body(sheet)
    la, la_m = arm(sheet)
    ra = [mirrored(p) for p in la]
    ll = leg()
    mz.update({"LA": la_m, "RA": [-la_m[0], la_m[1], la_m[2]]})
    lift(bd + la + ra, -1, mz)                                          # body hangs low between the legs
    return bd + la + ra + ll + [mirrored(p) for p in ll], mz
