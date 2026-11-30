"""Hermes HER-4WB, sculpted from the HER-1S and HER-3S line art and the CCG
Counterstrike paintings.

Read off the art (~40 cells tall):
  an egg-shaped torso (23-36), broad at the shoulders and tapering to a
  narrow waist, with a keel down its front and a small laser barrel in the
  chest; a small helmeted head with a short crest and an antenna; big round
  dome pauldrons over the shoulders; the left forearm a flared gun barrel
  held forward, the right a boxy forearm with a hand and a barrel along its
  top; long straight ribbed legs with knee discs and forked claw feet with a
  rear spur.
"""
from sculpt import ball, box, disc, erase, lift, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hermes_her4wb"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hermes/HER-Hermes.png",
              "/mnt/project-files/voxel/references/hermes/HER-3S_Hermes.jpg",
              "/mnt/project-files/voxel/references/hermes/CCG_Counterstrike_Hermes_3S.jpg"]
SIGNATURE = ("egg-shaped keeled torso tapering to a narrow waist, small crested helmet head, big round dome "
             "pauldrons, flared gun barrel left forearm, boxy right forearm with a hand, long ribbed legs, claw feet")
FEATURES = [
    "egg-shaped torso broad at the shoulders tapering to a narrow waist, keel down the front",
    "small laser barrel in the chest",
    "small helmeted head with a short crest and an antenna",
    "big round dome pauldrons over the shoulders",
    "left forearm a flared gun barrel held forward",
    "right forearm boxy with a hand and a barrel along its top",
    "long straight ribbed legs with knee discs",
    "forked claw feet with a rear spur",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ct_gun", "la_guns", "ra_guns"]

LX = -3.5


def body():
    ct = [yloft("armor", [(17, 0, 2, 2.4, 2.4, 0.6), (20, 0, 2.2, 2.6, 2.6, 0.7)]),                  # pelvis
          yloft("frame", [(20, 0, 1.6, 2, 2, 0.4), (22, 0, 1.6, 2, 2, 0.4)]),                     # waist
          yloft("armor", [(22, 0, 1.8, 3, 2.2, 0.8), (25, 0, 3.2, 4.6, 3.2, 1.6), (29, 0, 4.4, 5, 3.8, 2.0),
                          (32, 0, 4, 4, 3.4, 1.8), (33, 0, 3, 3, 2.8, 1.2)]),
          xdrum(-5, 5, 18, 0, 1.4, "joint")]
    for y in range(23, 31):
        ct.append(box([-1, y, -5 if y > 25 else -4], [0, y, -5 if y > 25 else -4], "plate"))   # keel
    hd = [yloft("armor", [(32, -0.5, 1.6, 2.2, 2, 0.5), (36, -0.5, 1.4, 1.8, 1.8, 0.6)]),
          box([-2, 34, -3], [1, 34, -3], "glow"), box([-1, 36, -2], [0, 38, 1], "armor"),         # visor, crest
          box([1, 36, 1], [1, 38, 1], "frame")]                                                   # antenna
    g, m = tube(-0.5, 26.5, 0, -8, 1.12)                                    # medium pulse laser
    g.insert(1, loft("z", [(-6, ring(-0.5, 26.5, 1.6)), (-3, ring(-0.5, 26.5, 1.6))], "frame"))
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 34, -1)),
            part("ct_gun", "CT", g, parent="ct", pivot=(-0.5, 26.5, -5))], m


def side():
    return part("lt", "LT", [yloft("armor", [(26, -4.4, 1.4, 2.4, 2.2, 0.6), (31, -4.6, 1.6, 2.6, 2.4, 0.7)])],
                parent="ct", pivot=(-4.5, 28, 0))


def leg():
    thigh = [yloft("armor", [(12, LX, 1.8, 2.2, 2.2, 0.6), (21, LX, 2, 2.4, 2.4, 0.7)])]
    shin = [yloft("armor", [(3, LX, 1.6, 2.2, 2, 0.5), (8, LX, 1.8, 2.4, 2.2, 0.6), (12, LX, 1.6, 2.2, 2, 0.5)]),
            loft("z", [(-4, ring(-3.5, 11, 1.4)), (-3, ring(-3.5, 11, 1.4))], "joint")]               # knee disc
    for y in (5, 7, 9):
        shin.append(box([-5, y, -3], [-2, y, -3], "recess"))                 # ribs
    foot = [yloft("armor", [(0, LX, 2, 5, 2.6, 0.5), (2, LX, 1.6, 3, 2, 0.4)]),
            erase([-4, 0, -6], [-3, 1, -4]),                                                      # claw fork
            box([-4, 0, 3], [-3, 1, 4], "plate")]                                                 # rear spur
    return [part("ll", "LL", thigh, pivot=(LX, 21, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-8.5, -6.5, 30, 0, 1.6, "joint"),
          yloft("armor", [(27, -8.5, 2.6, 3, 3, 1.0), (32, -8.5, 2.4, 2.8, 2.8, 1.1), (35, -8.5, 1.2, 1.4, 1.4, 0.4)])]  # pauldron
    upper = [yloft("frame", [(23, -8.5, 1.1, 1.3, 1.3, 0.3), (28, -8.5, 1.3, 1.5, 1.5, 0.3)])]
    fore = [zloft("armor", [(-3, -8.5, 22.5, 1.6, 1.6, 0.5), (2, -8.5, 22.5, 1.6, 1.6, 0.5)])]
    return [part("la", "LA", sh, parent="lt", pivot=(-7.5, 30, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-8.5, 27, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-8.5, 23, 0))]


def parts(sheet):
    bd, cm = body()
    lt = side()
    la = arm()
    ra = [mirrored(p) for p in la]
    lg = [loft("z", [(-9, ring(-8.5, 22.5, 2)), (-6, ring(-8.5, 22.5, 1.6)), (-2, ring(-8.5, 22.5, 1.6))], "armor")]
    t, lm = tube(-8.5, 22.5, -4, -9, 1.12)                                   # medium pulse laser, flared barrel
    la.append(part("la_guns", "LA", lg + t, parent="la_fore", pivot=(-8.5, 22.5, -5)))
    ra[2]["shapes"] = ra[2]["shapes"] + [box([6, 20, -6], [8, 22, -4], "joint")]                 # hand
    rg, rm = tube(8, 24.5, 1, -7, 1.12)                                        # medium pulse laser
    ra.append(part("ra_guns", "RA", rg, parent="ra_fore", pivot=(7.5, 24.5, -4)))
    upper = bd + [lt, mirrored(lt)] + la + ra
    mz = {"CT": cm, "LA": lm, "RA": rm}
    lift(upper, 3, mz)                                                       # long legs
    ll = leg()
    return (upper + ll + [mirrored(p) for p in ll], mz)
