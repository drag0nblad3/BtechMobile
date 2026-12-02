"""Bombard BMB-010, sculpted from the 3055 Upgrade Unabridged line art.

Read off the art (~40 cells tall):
  a small rounded torso (23-33) with mesh-plated side panels; the cockpit a
  dome on top with a roll bar over it; a block of four square plates low on
  the left front; the arms are two huge rounded AC/20 pods at shoulder
  height, a big bore low in each front and ribbed fins along the outer top;
  very thick legs: big round thighs, spiked knee and shin armour, heavy
  shins tapering onto block feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "bombard_bmb010"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/bombard/Bombard.JPG"]
SIGNATURE = ("small domed torso between two huge rounded AC/20 pods, very thick spiked legs on block feet")
FEATURES = [
    "small rounded torso with mesh-plated side panels",
    "cockpit dome on top with a roll bar over it",
    "block of four square plates low on the left front",
    "huge rounded AC/20 pod for each arm, big bore low in the front, ribbed fins on the outer top",
    "very thick legs: big round thighs, spiked knee and shin armour",
    "heavy shins tapering onto block feet",
]
PROPORTIONS = {"legs": 0.56}
ASSEMBLIES = ["hd", "la_guns", "ra_guns"]

LX = -5.5


def body():
    ct = [yloft("armor", [(19, 0, 2.8, 3.2, 3.2, 1.0), (23, 0, 3.2, 3.6, 3.6, 1.2)]),               # pelvis
          yloft("armor", [(23, 0, 3.2, 4, 3.8, 1.2), (31, 0, 3.4, 4.6, 4, 1.4), (33, 0, 2.6, 3.6, 3.4, 1.0)]),
          xdrum(-7, 7, 21, 0, 1.8, "joint"),
          box([-4, 24, -6], [0, 28, -5], "plate")]                                               # four plates
    ct += [box([-2, 24, -6], [-2, 28, -6], "recess"), box([-4, 26, -6], [0, 26, -6], "recess")]
    hd = [ball(0.5, 34.5, -0.5, 3.2), box([-1, 34, -4], [1, 35, -4], "glow")]
    for k, (y, z) in enumerate([(35, -4), (37, -3), (38, -1), (37, 1)]):                       # roll bar
        hd.append(box([2, y, z], [2, y + 1, z + 1], "frame"))
    side = [(24, 5.5, 2.4, 3.6, 3.4, 1.0), (31, 5.8, 2.6, 4.2, 3.8, 1.2), (33, 5.4, 2.2, 3.4, 3, 0.9)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    for y in (26, 28, 30):
        lt.append(box([-8, y, -4], [-4, y, -4], "frame"))                    # mesh plating
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0.5, 34, -1)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 28, 0))]


def leg():
    thigh = [yloft("armor", [(13, LX, 3, 3.6, 3.4, 1.2), (18, LX, 3.4, 4.2, 3.8, 1.5), (22, LX, 3.2, 4, 3.6, 1.4)])]
    shin = [yloft("armor", [(3, LX, 2.6, 3.4, 3, 1.0), (9, LX, 3.2, 4.2, 3.6, 1.2), (13, LX, 3, 4, 3.4, 1.1)]),
            box([-7, 11, -5], [-4, 13, -5], "plate")]                                            # knee plate
    for x, y, z in [(-9, 11, -2), (-9, 8, -1), (-9, 5, 0), (-7, 9, -5), (-4, 9, -5), (-2, 10, -2), (-9, 14, -1)]:
        (shin if y < 13 else thigh).append(box([x, y, z], [x, y, z], "frame"))                   # spikes
    for y in (4, 6):
        shin.append(box([-8, y, 1], [-8, y, 3], "recess"))                                     # calf ribs
    foot = [yloft("armor", [(0, LX, 3, 5.5, 3.5, 1.0), (3, LX, 2.4, 3.6, 2.8, 0.7)])]
    return [part("ll", "LL", thigh, pivot=(LX, 22, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-9.5, -8, 30, 0, 2, "joint")]
    pod = [zloft("armor", [(-7, -12.5, 29, 2.6, 3, 1.2), (-5, -12.5, 29, 3.4, 3.6, 1.6),
                           (6, -12.5, 29, 3.4, 3.6, 1.6), (7, -12.5, 29, 2.8, 3, 1.2)])]
    for z in (-3, -1, 1, 3):
        pod.append(box([-16, 30, z], [-16, 32, z], "frame"))                 # ribbed fins
    g, m = tube(-12, 27, -4, -9, 2.2)                                        # AC/20 barrel
    g.insert(1, loft("z", [(-9, ring(-12, 27, 2.7)), (-8, ring(-12, 27, 2.7))], "frame"))
    g.append(erase([-13, 26, -9], [-12, 27, -8]))                            # wide bore
    return [part("la", "LA", sh, parent="lt", pivot=(-8.5, 30, 0), joint="shoulder"),
            part("la_fore", "LA", pod, parent="la", pivot=(-12.5, 29, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-12, 27, -6))], m


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[2]))
    la, m = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LA": m, "RA": [-m[0], m[1], m[2]]})
