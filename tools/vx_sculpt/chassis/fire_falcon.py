"""Fire Falcon Prime, sculpted from the RGil line art and the Ad Hoc Star mini.

Read off the references (~32 cells tall):
  an egg-shaped body (17-31) leaning forward, its nose low with a grinning
  cockpit mouth and three eye slots above it; weapon pods sit high on the
  shoulders: the right one a block with a cluster of four barrels, the left
  one a long pod with a big round laser muzzle; a Streak SRM 4 box low on the
  left flank. Bird legs with big round hip drums, reverse knees, long upright
  tarsi and three-toed feet with a rear spur.
"""
import math

from sculpt import box, disc, erase, loft, mirrored, part, tube, tube_box, xdrum, yloft  # noqa: F401

UNIT = "fire_falcon_prime"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/fire_falcon/ff_rgil.png",
              "/mnt/project-files/voxel/references/fire_falcon/adhoc.jpg"]
SIGNATURE = ("egg-bodied Clan scout leaning forward on bird legs: grinning cockpit low on the nose, "
             "four-barrel pod on the right shoulder, long laser pod on the left, Streak box on the left flank")
FEATURES = [
    "egg-shaped body, nose low and forward",
    "grinning cockpit mouth with teeth, three eye slots above it",
    "right shoulder: block with a cluster of four barrels",
    "left shoulder: long pod with a big round laser muzzle",
    "Streak SRM 4 box low on the left flank",
    "big round hip drums with slots",
    "reverse-knee bird legs, upright tarsi, three toes and a rear spur",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "lt_rack", "la_guns", "ra_guns", "ll_drum", "rl_drum", "ll_toes", "rl_toes"]

LX = -4


def egg():
    """Ellipsoid, one section per layer, its nose sinking forward."""
    cy, ry, rx, rz = 23.5, 6.5, 6.0, 7.5
    secs = []
    for y in range(17, 31):
        t = min(1.0, abs(y + 0.5 - cy) / ry)
        k = math.sqrt(max(0.0, 1 - t * t))
        if k * rx >= 1.5:
            secs.append((y, disc(0, -1 + 0.3 * (y - cy), rx * k, rz * k)))
    return loft("y", secs, "armor")


def body():
    ct = [egg(), box([-1, 29, -1], [0, 30, 4], "plate"),               # dorsal ridge
          erase([-3, 18, -9], [2, 21, -7])]                            # socket for the cockpit face
    hd = [box([-3, 18, -8], [2, 21, -7], "armor"),
          box([-3, 18, -9], [2, 20, -9], "recess"),                    # grinning mouth
          box([-3, 20, -9], [2, 20, -9], "plate"), erase([-2, 20, -9], [-2, 20, -9]),
          erase([0, 20, -9], [0, 20, -9]), erase([2, 20, -9], [2, 20, -9]),  # teeth
          box([-3, 21, -9], [2, 21, -9], "armor"),                     # upper lip
          box([-2, 23, -9], [-2, 23, -9], "recess"), box([0, 23, -9], [0, 23, -9], "recess"),
          box([2, 23, -9], [2, 23, -9], "recess")]                     # eye slots
    return [part("ct", "CT", ct, pivot=(0, 24, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 21, -9))]


def flanks():
    lt = [box([-6, 20, -3], [-6, 27, 4], "plate")]                     # flank cowling
    rack, rm = tube_box(-9, 19, -6, 2, 2, 5)
    rack += [box([-7, 20, -1], [-7, 23, 2], "frame")]                  # strut to the cowling
    rt = [box([5, 20, -3], [5, 27, 4], "plate")]
    return [part("lt", "LT", lt, parent="ct", pivot=(-6, 24, 0)),
            part("lt_rack", "LT", rack, parent="lt", pivot=(-7, 21, -3)),
            part("rt", "RT", rt, parent="ct", pivot=(6, 24, 0))], rm


def arms():
    la = [xdrum(-7, -4, 28.5, 0, 1.6, "joint")]                        # shoulder hub
    lp = [yloft("armor", [(27, -9.5, 2.5, 6, 3, 1.0), (30, -9.5, 2.5, 6, 3, 1.0)]),
          box([-12, 28, -4], [-12, 28, 1], "recess")]
    g, lm = tube(-10.5, 28.5, -6, -9, 1.6)                              # big round laser muzzle
    lp += g + [box([-8, 27, -7], [-7, 30, -6], "armor"),
               erase([-8, 28, -7], [-8, 28, -7]), erase([-8, 30, -7], [-8, 30, -7])]  # small tubes beside it
    ra = [xdrum(4, 7, 28.5, 0, 1.6, "joint")]
    rp = [loft("z", [(-6, disc(9.5, 28.5, 2.6)), (1, disc(9.5, 28.5, 2.6))], "armor")]  # round drum
    rm = None
    for i, (cx, cy) in enumerate([(8.5, 27.5), (10.5, 27.5), (8.5, 29.5), (10.5, 29.5)]):
        g, m = tube(cx, cy, -6, -9, 0.9)                               # four barrels
        rp += g
        rm = rm or m
    return ([part("la", "LA", la, parent="lt", pivot=(-5, 28, 0), joint="shoulder"),
             part("la_guns", "LA", lp, parent="la", pivot=(-9, 29, -2)),
             part("ra", "RA", ra, parent="rt", pivot=(5, 28, 0), joint="shoulder"),
             part("ra_guns", "RA", rp, parent="ra", pivot=(9, 28, -2))],
            {"LA": lm, "RA": rm})


def left_leg():
    drum = [xdrum(-8, -5, 17, 0.5, 3.0), box([-8, 16, -1], [-8, 18, 2], "recess"),
            erase([-8, 17, -1], [-8, 17, 2])]                          # slotted hip drum
    thigh = [yloft("joint", [(11, LX, 2, 2.5, 2.5, 0.8), (17, LX, 2, 2.5, 2.5, 0.8)])]
    shin = [yloft("armor", [(5, LX, 1.8, 2, 2.5, 0.7), (11, LX, 2.2, 2.5, 2.8, 0.8)])]
    tarsus = [yloft("frame", [(1, LX, 1.2, 1.2, 1.2, 0.4), (5, LX, 1.5, 1.5, 1.5, 0.5)])]
    foot = [box([-6, 0, -3], [-3, 0, 2], "armor"), box([-5, 0, 3], [-4, 0, 4], "joint")]  # rear spur
    toes = [box([-7, 0, -6], [-7, 0, -3], "joint"), box([-5, 0, -7], [-4, 0, -3], "joint"),
            box([-2, 0, -6], [-2, 0, -3], "joint")]                    # three toes
    return [part("ll", "LL", thigh, pivot=(LX, 17, 0), joint="hip"),
            part("ll_drum", "LL", drum, parent="ll", pivot=(-6.5, 17, 0)),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 5, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 1, 0), joint="ankle"),
            part("ll_toes", "LL", toes, parent="ll_foot", pivot=(LX, 0, -3))]


def parts(sheet):
    b = body()
    fl, rack_m = flanks()
    a, am = arms()
    ll = left_leg()
    rl = [mirrored(p) for p in ll]
    return b + fl + a + ll + rl, {"LT": rack_m, **am}
