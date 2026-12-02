"""Falcon Hawk FNHK-9K, sculpted from the 3058 line art and a painted miniature.

Read off the art (~40 cells tall):
  a round bulbous torso (23-34) with a round hatch in the middle of the
  chest; a domed head with a dark visor and two small ear fins on top; big
  round shoulders; a fat ribbed ER PPC barrel held level along the right
  forearm, twin medium pulse laser barrels along the left; a ribbed waist
  ring over the pelvis and slim legs on short feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "falcon_hawk_fnhk9k"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/falcon_hawk/FalconHawk.jpg",
              "/mnt/project-files/voxel/references/falcon_hawk/Falconhawk_mobile_fire_gunjinokanrei_cso.jpg"]
SIGNATURE = ("round bulbous torso with a chest hatch, domed visor head with ear fins, big round shoulders, "
             "a fat ribbed ER PPC on the right forearm and twin pulse lasers on the left")
FEATURES = [
    "round bulbous torso with a round hatch in the middle of the chest",
    "domed head with a dark visor and two small ear fins",
    "big round shoulders",
    "fat ribbed ER PPC barrel along the right forearm",
    "twin medium pulse laser barrels along the left forearm",
    "ribbed waist ring over the pelvis, slim legs on short feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "la_guns", "ra_guns"]

LX = -4


def body():
    ct = [yloft("armor", [(17, 0, 2.4, 2.8, 2.8, 0.8), (21, 0, 2.8, 3.2, 3.2, 1.0)]),               # pelvis
          yloft("frame", [(21, 0, 2.4, 2.8, 2.8, 0.8), (23, 0, 2.4, 2.8, 2.8, 0.8)]),             # waist
          yloft("armor", [(23, 0, 2.6, 3.6, 3.4, 1.3), (27, 0, 3.4, 4.6, 4.2, 1.8), (31, 0, 3.4, 4.6, 4.2, 1.8),
                          (34, 0, 2.6, 3.4, 3.2, 1.3)]),
          xdrum(-6, 6, 19, 0, 1.6, "joint"),
          loft("z", [(-6, ring(0, 28, 1.3)), (-5, ring(0, 28, 1.3))], "frame")]                  # chest hatch
    for y in (21, 22):
        ct.append(box([-3, y, -3], [2, y, -3], "recess"))                    # waist ribs
    hd = [ball(-0.5, 35.5, -2, 2.9, "armor"),
          box([-2, 35, -5], [1, 36, -5], "glow")]
    for x in (-3, 2):  # fins
        hd.append(box([x, 37, 0], [x, 39, 0], "frame"))                        # ear fins
    side = [(24, 4.6, 1.8, 3.2, 3, 1.0), (28, 5, 2.2, 3.8, 3.4, 1.3), (32, 4.8, 2, 3.4, 3.2, 1.1)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 34, -1)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 28, 0))]


def leg():
    thigh = [yloft("armor", [(13, LX, 1.5, 1.9, 1.9, 0.5), (19, LX, 1.9, 2.4, 2.2, 0.6)])]
    shin = [yloft("armor", [(3, LX, 1.4, 1.8, 2, 0.4), (8, LX, 1.8, 2.6, 2.8, 0.6), (12, LX, 1.5, 2, 2, 0.5)]),
            xdrum(-6.5, -5, 12, 0, 1.6, "joint"),                                                # knee disc
            box([-5, 10, -3], [-4, 12, -3], "plate")]
    foot = [yloft("armor", [(0, LX, 2.2, 4.5, 2.6, 0.7), (2, LX, 1.8, 3, 2.2, 0.5)])]
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [ball(-9.5, 32, 0, 3, "armor")]                                     # round shoulder
    upper = [yloft("frame", [(26, -10.5, 1.3, 1.5, 1.5, 0.4), (31, -10.5, 1.5, 1.7, 1.7, 0.4)]),
             xdrum(-12, -9, 26, 0, 1.6, "joint")]                                                # elbow
    fore = [loft("z", [(3, ring(-11, 25, 2.2)), (-6, ring(-11, 25, 2.6)), (-8, ring(-11, 25, 2.4))], "armor")]
    for z in (-4, 0):
        fore.append(loft("z", [(z, ring(-11, 25, 2.9)), (z + 1, ring(-11, 25, 2.9))], "frame"))  # bands
    g, m = tube(-11.5, 26, -8, -11, 1.12)                                    # medium pulse lasers
    g2, _ = tube(-11.5, 23, -8, -10, 1.12)
    g += g2
    return [part("la", "LA", sh, parent="lt", pivot=(-9.5, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-10.5, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11, 26, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11, 24.5, -9))], m


def ppc():
    g, m = tube(10, 25, -8, -13, 1.6)                                        # ER PPC
    for z in (-12, -10):
        g.insert(1, loft("z", [(z, ring(10, 25, 2.4)), (z + 1, ring(10, 25, 2.4))], "frame"))   # ribs
    g.append(erase([9, 24, -13], [10, 25, -13]))                             # wide bore
    return part("ra_guns", "RA", g, parent="ra_fore", pivot=(10, 25, -9)), m


def parts(sheet):
    bd = body()
    bd.append(mirrored(bd[2]))
    la, lm = arm()
    ra = [mirrored(p) for p in la[:3]]
    rg, rm = ppc()
    ll = leg()
    return (bd + la + ra + [rg] + ll + [mirrored(p) for p in ll], {"LA": lm, "RA": rm})
