"""Hornet HNT-151, sculpted from the 3039 TRO line art and the Wolf's Dragoons
sourcebook plate.

Read off the art (~36 cells tall):
  a ball torso (21-35) whose top front is a big glazed bubble canopy with
  bars; a small five-tube LRM rack on its upper right; two fat jump jet
  barrels standing on its back; stubby side pods for arms, a laser barrel
  out of each; long reverse-jointed legs with round knee hubs, slim hocks
  and forked claw feet with a rear toe.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hornet_hnt151"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hornet/HNT-151HORNET.png",
              "/mnt/project-files/voxel/references/hornet/Hornet.jpg",
              "/mnt/project-files/voxel/references/hornet/Hornet_WolfsDragoonsSB.jpg"]
SIGNATURE = ("ball torso with a big glazed bubble canopy over its top front, two fat jump jets on its back, stubby "
             "laser side pods, long reverse-jointed legs with claw feet")
FEATURES = [
    "ball torso",
    "big glazed bubble canopy with bars over the top front",
    "small five-tube LRM rack on the upper right",
    "two fat jump jet barrels standing on the back",
    "stubby side pods for arms, a laser barrel out of each",
    "long reverse-jointed legs: round knee hubs, slim hocks, forked claw feet with a rear toe",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "rt_gun", "la_guns", "ra_guns"]

LX = -3.5


def body():
    ct = [ball(-0.5, 28, 0, 6.6), xdrum(-5, 5, 20.5, 0, 1.4, "joint")]
    for cx in (-2.5, 1.5):
        ct.append(loft("y", [(23, disc(cx, 7.2, 2)), (33, disc(cx, 7.2, 2))], "frame"))      # jump jets
        ct.append(loft("y", [(22, disc(cx, 7.2, 1.5)), (23, disc(cx, 7.2, 1.5))], "recess"))
    hd = [ball(-0.5, 28.5, -1, 6.2, "glow"), erase([-8, 18, -9], [7, 28, 9]), erase([-8, 28, 1], [7, 37, 9])]
    for x in (-3, 2):
        hd.append(box([x, 29, -7], [x, 34, -1], "frame"))                    # canopy bars
    lt = [ball(-0.5, 28, 0, 6.6), erase([-3, 18, -9], [8, 38, 9]), erase([-5, 29, -9], [4, 38, 0])]               # left third of the ball
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 30, -3)),
            part("lt", "LT", lt, parent="ct", pivot=(-3.5, 26, 0.5))]


def rack():
    g, m = tube_box(1, 32, -5, 2, 0, 3)                                      # LRM 5
    g.insert(0, box([1, 31, -4], [5, 33, 0], "armor"))
    return part("rt_gun", "RT", g, parent="rt", pivot=(2.5, 30, -3)), m


def leg():
    thigh = [yloft("armor", [(14, LX, 1.6, 2, 2, 0.5), (20, LX, 1.8, 2.4, 2.2, 0.6)])]
    shin = [yloft("armor", [(8, LX, 1.4, 2.2, 1.8, 0.5), (14, LX, 1.6, 2.4, 2, 0.6)]),
            xdrum(-6, -1, 14, 0, 1.4, "joint")]                                                   # knee hub
    tarsus = [yloft("frame", [(3, LX, 1, 1.2, 1.2, 0.3), (8, LX, 1.2, 1.4, 1.4, 0.3)])]
    foot = [yloft("armor", [(0, LX, 1.8, 5.5, 2.6, 0.5), (2, LX, 1.4, 3, 1.8, 0.4), (3, LX, 1.1, 1.6, 1.4, 0.3)]),
            erase([-4, 0, -6], [-4, 1, -3])]                                                      # forked claw
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 14, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 8, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm(r):
    sh = [xdrum(-9, -6, 25.5, 0, 1.8, "joint")]
    pod = [zloft("armor", [(-4, -9.5, 25.5, 2, 2, 0.6), (2, -9.5, 25.5, 2, 2, 0.6)])]
    g, m = tube(-9.5, 25.5, 0, -8, r)
    g.insert(1, loft("z", [(-6, ring(-9.5, 25.5, 1.5)), (-4, ring(-9.5, 25.5, 1.5))], "frame"))                                       # laser
    return [part("la", "LA", sh, parent="lt", pivot=(-7.5, 25.5, 0), joint="shoulder"),
            part("la_fore", "LA", pod, parent="la", pivot=(-9.5, 25.5, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-9.5, 25.5, -4))], m


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[2]))
    rg, rm = rack()
    la, lm = arm(1.0)                                                        # small laser
    ra, am = arm(1.12)                                                       # medium laser
    ra = [mirrored(p) for p in ra]
    ll = leg()
    return (bd + [rg] + la + ra + ll + [mirrored(p) for p in ll],
            {"RT": rm, "LA": lm, "RA": [-am[0], am[1], am[2]]})
