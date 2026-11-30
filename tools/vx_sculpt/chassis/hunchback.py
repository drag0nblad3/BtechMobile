"""Hunchback HBK-4G, sculpted from the Urban Lance plastic miniature.

Read off the mini (hunch top to feet ~1010 px ~ 42 cells, 24 px per cell):
  the AC/20 hunch: a big upright box over the right shoulder (32-41), taller
  than the head, its whole front a huge round bore; a small vented box head
  beside it; a chunky chest (22-33) over a narrow waist; a ribbed pauldron on
  the left shoulder; arms bent with fists, a medium laser along each
  forearm; blocky legs (hip 20, knee 11) on big flat feet.
"""
from sculpt import box, disc, erase, loft, mirrored, part, ring, tube, yloft, zloft  # noqa: F401

UNIT = "hunchback_hbk4g"
VOXEL_SIZE = 0.056
SUBDIVIDE = 2  # tests/unit/test_vx_model.gd uses this model as the format demo (20k-70k cells)
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hunchback/Inner_Sphere_Urban_Lance_-_Hunchback.jpg",
              "/mnt/project-files/voxel/references/hunchback/HBK-Hunchback.png"]
SIGNATURE = "stocky medium with the huge AC/20 hunch over its right shoulder, taller than its head"
FEATURES = [
    "huge upright AC/20 box over the right shoulder, taller than the head",
    "the hunch's whole front is one big round bore",
    "small vented box head beside the hunch",
    "chunky chest over a narrow waist",
    "ribbed pauldron on the left shoulder",
    "arms bent with fists, a medium laser along each forearm",
    "blocky legs on big flat feet",
]
PROPORTIONS = {"legs": 0.48}
VARIANTS = ["hunchback_hbk5m", "hunchback_hbk5sg"]
ASSEMBLIES = ["hd", "la_pad", "la_guns", "ra_guns"]

LX = -4


def torso():
    ct = [yloft("armor", [(18, 0, 2.2, 2.6, 2.6, 0.7), (22, 0, 2.6, 3.2, 3, 0.8)]),        # waist
          yloft("armor", [(22, 0, 2.4, 3.6, 3, 0.9), (25, 0, 2.8, 4.2, 3.2, 0.9), (30, 0, 3, 4.6, 3.5, 1.0), (33, 0, 2.6, 3.8, 3, 0.8)]),
          box([-2, 24, -6], [1, 27, -6], "plate"), box([-1, 25, -7], [0, 26, -7], "recess")]
    hd = [yloft("armor", [(33, -2, 2.5, 4, 2.5, 0.8), (37, -2, 2.5, 4, 2.5, 0.8)]),
          box([-4, 35, -5], [-1, 35, -5], "glow"), box([-4, 34, -5], [-1, 34, -5], "recess")]
    for y in (34, 36):
        hd.append(box([0, y, -3], [0, y, 1], "recess"))                # side vents
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-2, 35, -1))]


def sides(sheet):
    lt = [yloft("armor", [(25, -4.5, 1.8, 3.6, 3, 0.8), (31, -4.5, 2, 4, 3.2, 0.9), (33, -4.5, 1.6, 3.2, 2.6, 0.6)])]
    rt = [yloft("armor", [(25, 4.5, 1.8, 3.6, 3, 0.8), (31, 4.5, 2, 4, 3.2, 0.9), (33, 4.5, 1.6, 3.2, 2.6, 0.6)])]
    gun = sheet["torso"]["RT"][0]
    hunch = [yloft("armor", [(33, 6, 2.7, 5.2, 4, 1.3), (40, 6, 2.7, 5.2, 4, 1.3), (41, 6, 2.3, 4.6, 3.5, 1.0)]),
             box([5, 38, 1], [7, 38, 3], "recess")]                    # top vents
    if gun["size"] >= 3:                                               # AC/20: the whole front is the bore
        hunch += [loft("z", [(-6, ring(6, 37, 2.4)), (-6, ring(6, 37, 2.4))], "frame"),
                  erase([5, 36, -6], [6, 37, -4]), erase([4, 36, -6], [7, 36, -4]), erase([5, 35, -6], [6, 38, -4])]
        m = [6.0, 37.0, -6.0]
    else:                                                              # 5SG: Gauss barrel out of the box
        g, m = tube(6, 37, -5, -13, 1.2)
        hunch += g + [loft("z", [(-9, ring(6, 37, 1.8)), (-8, ring(6, 37, 1.8))], "frame")]
    return [part("lt", "LT", lt, parent="ct", pivot=(-5, 27, 0)),
            part("rt", "RT", rt + hunch, parent="ct", pivot=(5, 27, 0))], m      # the hunch is RT armour


def leg():
    thigh = [yloft("armor", [(11, LX, 2.5, 3, 3, 0.8), (20, LX, 2.8, 3.5, 3, 1.0)]),
             box([-6, 15, -4], [-3, 18, -4], "plate")]
    shin = [yloft("armor", [(3, LX, 2.8, 3.5, 3, 0.9), (11, LX, 2.8, 3.8, 3, 1.0)]),
            box([-5, 6, -5], [-4, 10, -5], "plate")]
    foot = [yloft("armor", [(0, LX, 3.2, 6, 4, 1.0), (2, LX, 3, 5, 3.8, 0.9)])]
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 11, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm(hand, side_x, pad):
    """Left-handed arm at -x (mirrored for the right)."""
    s = [yloft("armor", [(25, side_x, 2.2, 2.4, 2.4, 0.7), (31, side_x, 2.4, 2.6, 2.6, 0.8)]),
         box([-9, 28, -1], [-6, 30, 1], "joint")]
    pads = [yloft("plate", [(32, side_x - 0.3, 2.5, 2.7, 2.7, 0.9), (34, side_x - 0.3, 2.2, 2.4, 2.4, 0.8)])]
    for y in (32, 33):
        pads.append(box([int(side_x) - 3, y, -2], [int(side_x) - 3, y, 2], "recess"))  # ribs
    fore = [yloft("armor", [(21, side_x, 2.3, 6, 2.6, 0.7), (25, side_x, 2.3, 6, 2.6, 0.7)])]
    if hand:
        fore += [box([int(side_x) - 2, 19, -9], [int(side_x) + 1, 23, -7], "joint"),
                 box([int(side_x) - 2, 21, -10], [int(side_x) + 1, 21, -10], "frame")]
    g, m = tube(side_x - 2.5, 24.5, -2, -8, 0.6)
    guns = g + [box([int(side_x) - 3, 24, -3], [int(side_x) - 3, 25, 1], "gun")]
    return s, (pads if pad else []), fore, guns, m


def left_arm(sheet):
    s, pads, fore, guns, m = arm(sheet["hands"]["LA"], -10.5, True)
    return [part("la", "LA", s, parent="lt", pivot=(-9, 29, 0), joint="shoulder"),
            part("la_pad", "LA", pads, parent="la", pivot=(-10.5, 32, 0)),
            part("la_fore", "LA", fore, parent="la", pivot=(-10.5, 25, 0)),
            part("la_guns", "LA", guns, parent="la_fore", pivot=(-13, 24, -3))], m


def right_arm(sheet):
    s, _, fore, guns, m = arm(sheet["hands"]["RA"], -10.5, False)
    src = [part("la", "LA", s, parent="lt", pivot=(-9, 29, 0), joint="shoulder"),
           part("la_fore", "LA", fore, parent="la", pivot=(-10.5, 25, 0)),
           part("la_guns", "LA", guns, parent="la_fore", pivot=(-13, 24, -3))]
    return [mirrored(p) for p in src], [-m[0], m[1], m[2]]


def parts(sheet):
    body = torso()
    sd, rt_m = sides(sheet)
    la, la_m = left_arm(sheet)
    ra, ra_m = right_arm(sheet)
    ll = leg()
    rl = [mirrored(p) for p in ll]
    return body + sd + la + ra + ll + rl, {"RT": rt_m, "LA": la_m, "RA": ra_m}
