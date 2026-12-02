"""Battle Hawk BH-K305, sculpted from the 3055 and 3055 Upgrade line art.

Read off the art (~38 cells tall):
  a chunky torso (21-33) of layered angular plates, chevron plates down the
  chest; the cockpit a tall dome with a big dark window rising out of the
  top front, a small round sensor cap on top behind it; boxy shoulder pads;
  long box forearms held forward ending in fists, three pulse laser ports on
  the right box, the Streak SRM 2 pair on the left; a hip block; reverse-
  jointed legs with big boxy shins on a short hock and wide oval foot pads.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "battle_hawk_bhk305"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/battle_hawk/3055_Battle_Hawk.jpg",
              "/mnt/project-files/voxel/references/battle_hawk/3055u_Battle_Hawk.jpg"]
SIGNATURE = ("chunky plated torso with a tall domed cockpit rising from the top front, long box forearms "
             "with fists, reverse-jointed legs on wide oval foot pads")
FEATURES = [
    "chunky torso of layered angular plates, chevron plates down the chest",
    "tall cockpit dome with a big dark window rising from the top front",
    "small round sensor cap on top behind the dome",
    "boxy shoulder pads",
    "long box forearms held forward ending in fists: three ports right, Streak pair left",
    "hip block",
    "reverse-jointed legs: big boxy shins on a short hock, wide oval foot pads",
]
PROPORTIONS = {"legs": 0.45}
ASSEMBLIES = ["hd", "ct_cap", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(15, 0, 2.5, 3, 3, 0.8), (20, 0, 3, 3.5, 3.5, 1.0)]),                # hip block
          yloft("armor", [(20, 0, 3, 4, 3.5, 1.0), (31, 0, 3, 4.5, 3.5, 1.0), (33, 0, 2.5, 3.5, 3, 0.8)]),
          xdrum(-6, 6, 17, 0, 1.6, "joint"), box([-2, 18, -4], [1, 18, -4], "recess")]
    for k in range(3):                                                     # chevron chest plates
        ct += [box([-3 + k, 27 - 2 * k, -5], [-3 + k, 28 - 2 * k, -5], "plate"),
               box([2 - k, 27 - 2 * k, -5], [2 - k, 28 - 2 * k, -5], "plate")]
    hd = [yloft("armor", [(27, 0, 2.3, 6.5, 2, 0.8), (35, 0, 2.6, 7, 2.5, 1.1), (37, 0, 2.1, 6, 2.2, 0.9),
                          (38, 0, 1.3, 4.5, 1.5, 0.5)]),
          box([-2, 30, -7], [1, 36, -7], "recess"), box([-1, 34, -7], [0, 35, -7], "glow")]
    cap = [loft("y", [(38, disc(0, 1.5, 1.6)), (39, disc(0, 1.5, 1.6))], "frame")]
    side = [(22, 5, 2, 3.2, 3, 0.8), (31, 5.4, 2.4, 4.2, 3.5, 1.0), (33, 5.1, 2, 3.4, 3, 0.7)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side]),
          box([-7, 25, -5], [-5, 25, -5], "plate")]
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 33, -3)),
            part("ct_cap", "CT", cap, parent="hd", pivot=(0, 38, 1)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 27, 0))]


def leg():
    thigh = [yloft("armor", [(11, LX, 2.1, 2.6, 2.6, 0.7), (17, LX, 2.4, 2.8, 2.8, 0.8)])]
    shin = [yloft("armor", [(5, LX, 2.8, 3.6, 3.6, 1.0), (11, LX, 2.8, 3.8, 3.4, 1.0)]),
            box([-6, 6, -4], [-4, 10, -4], "plate")]
    tarsus = [yloft("frame", [(2, LX, 1.6, 1.8, 1.8, 0.5), (5, LX, 1.8, 2, 2, 0.6)])]
    foot = [yloft("armor", [(0, LX, 3.3, 6.5, 4.5, 1.6), (2, LX, 2.8, 5, 3.8, 1.2)])]
    return [part("ll", "LL", thigh, pivot=(LX, 17, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 5, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm(side, weapons):
    """Left arm when side=-1 (cell x as written); the right arm is built at +x."""
    x = 9.5 * side
    n, N = ("l", "L") if side < 0 else ("r", "R")
    xi = int(x - 0.5) if side < 0 else int(x)                              # cell column at the arm centre
    pad = [yloft("armor", [(30, 8.8 * side, 1.9, 2.3, 2.5, 0.7), (34, 8.8 * side, 1.9, 2.3, 2.5, 0.7)])]
    upper = [yloft("frame", [(23, x, 1.4, 1.6, 1.6, 0.5), (30, x, 1.5, 1.7, 1.7, 0.5)])]
    fore = [zloft("armor", [(-11, x, 23, 1.9, 2.6, 0.5), (1, x, 23, 1.9, 2.6, 0.5)])]
    g = [box([xi - 1, 20, -14], [xi + 1, 23, -12], "joint"), box([xi - 1, 21, -15], [xi + 1, 21, -15], "frame")]  # fist
    ports = [(xi - 1, 25), (xi + 1, 25), (xi, 24)] if len(weapons) > 1 else [(xi - 1, 25), (xi + 1, 25)]
    g.append(box([xi - 1, 24, -12], [xi + 1, 25, -12], "frame"))         # weapon face plate
    for px, py in ports:
        g.append(erase([px, py, -12], [px, py, -12]))
    m = [ports[0][0] + 0.5, ports[0][1] + 0.5, -12.0]
    return [part(n + "a", N + "A", pad, parent=n + "t", pivot=(8.8 * side, 32, 0), joint="shoulder"),
            part(n + "a_upper", N + "A", upper, parent=n + "a", pivot=(x, 29, 0)),
            part(n + "a_fore", N + "A", fore, parent=n + "a_upper", pivot=(x, 23, 0)),
            part(n + "a_guns", N + "A", g, parent=n + "a_fore", pivot=(x, 22, -12))], m


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[3]))
    la, lm = arm(-1, sheet["arms"]["LA"])
    ra, rm = arm(1, sheet["arms"]["RA"])
    ll = leg()
    return bd + la + ra + ll + [mirrored(p) for p in ll], {"LA": lm, "RA": rm}
