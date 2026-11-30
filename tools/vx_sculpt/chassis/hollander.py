"""Hollander BZK-F3, sculpted from the 3055 TRO line art and the BattleTech:
A Time of War plate.

Read off the art (~38 cells tall):
  a small rounded torso (21-29) dominated by a huge Gauss rifle along the
  top of the right side, its long barrel running far out past the front
  with a fat muzzle brake; a tall box cockpit head left of the gun with a
  tall dark window and an antenna; a small sensor pod with two round lights
  behind the gun; round shoulder joints, plain arms ending in big fists;
  blocky legs with round knee joints, banded shins and toed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hollander_bzkf3"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hollander/Hollander.jpg",
              "/mnt/project-files/voxel/references/hollander/HollanderBTAB4.png",
              "/mnt/project-files/voxel/references/hollander/Hollander_III.jpg"]
SIGNATURE = ("small torso under a huge Gauss rifle along the right top, its barrel far past the front with a fat "
             "muzzle brake, tall box head with a tall window, fists, blocky legs with round knees")
FEATURES = [
    "small rounded torso",
    "huge Gauss rifle along the top of the right side, barrel far past the front, fat muzzle brake",
    "tall box cockpit head left of the gun with a tall dark window and an antenna",
    "small sensor pod with two round lights behind the gun",
    "round shoulder joints, plain arms ending in big fists",
    "blocky legs with round knee joints, banded shins, toed feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "rt_gun"]

LX = -3.5


def body():
    ct = [yloft("armor", [(17, 0, 2.2, 2.6, 2.6, 0.7), (21, 0, 2.6, 3, 3, 0.8)]),                  # pelvis
          yloft("armor", [(21, 0, 2.4, 3, 2.8, 0.9), (25, 0, 3.4, 4, 3.6, 1.4), (29, 0, 3.2, 3.6, 3.4, 1.2)]),
          xdrum(-5, 5, 19, 0, 1.4, "joint")]
    hd = [box([-3, 28, -5], [0, 34, 0], "armor"), box([-2, 30, -6], [-1, 33, -6], "glow"),     # tall head, window
          box([-3, 34, 0], [-3, 38, 0], "frame")]                                                 # antenna
    lt = [yloft("armor", [(22, -4.4, 1.8, 3, 2.8, 0.8), (29, -4.8, 2.2, 3.4, 3, 1.0)])]
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-1.5, 31, -2.5)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 27, 0))]


def gauss():
    g, m = tube(4, 31, 3, -20, 1.5)                                          # Gauss rifle barrel
    g.insert(0, box([1, 28, -6], [6, 33, 5], "armor"))                      # receiver
    g.insert(1, loft("z", [(-20, ring(4, 31, 2.4)), (-16, ring(4, 31, 2.4))], "armor"))   # muzzle brake
    for z in (-12, -9):
        g.insert(1, loft("z", [(z, ring(4, 31, 2)), (z + 1, ring(4, 31, 2))], "frame"))
    g += [box([2, 33, 2], [5, 35, 4], "armor"), box([3, 34, 1], [3, 34, 1], "glow"),
          box([5, 34, 1], [5, 34, 1], "glow")]                                                    # sensor pod
    return part("rt_gun", "RT", g, parent="rt", pivot=(4, 30, 0)), m


def leg():
    thigh = [yloft("armor", [(13, LX, 2, 2.6, 2.4, 0.7), (19, LX, 2.2, 2.8, 2.6, 0.8)])]
    shin = [yloft("armor", [(3, LX, 2, 2.8, 2.4, 0.7), (11, LX, 2.2, 3, 2.6, 0.8)]),
            xdrum(-6, -1, 12, 0, 1.8, "joint")]                                                   # round knee
    for y in (6, 7):
        shin.append(box([-5, y, -4], [-2, y, -4], "recess"))                 # shin band
    foot = [yloft("armor", [(0, LX, 2.4, 5, 3, 0.6), (3, LX, 2, 3, 2.4, 0.5)]),
            erase([-4, 0, -6], [-3, 1, -4])]                                                      # toes
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-8, -6, 27, 0, 1.8, "joint")]
    upper = [yloft("armor", [(21, -8.5, 1.3, 1.6, 1.6, 0.4), (27, -8.5, 1.5, 1.8, 1.8, 0.4)])]
    fore = [zloft("armor", [(-6, -8.5, 19.5, 1.6, 1.6, 0.5), (1, -8.5, 19.5, 1.8, 1.8, 0.5)]),
            box([-10, 18, -9], [-7, 21, -7], "joint")]                                             # fist
    return [part("la", "LA", sh, parent="lt", pivot=(-7, 27, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-8.5, 26, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-8.5, 21, 0))]


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[2]))
    gp, gm = gauss()
    la = arm()
    ll = leg()
    return (bd + [gp] + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll], {"RT": gm})
