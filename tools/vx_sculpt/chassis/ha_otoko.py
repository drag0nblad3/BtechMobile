"""Ha Otoko HKO-1C, sculpted from the 3060 line art and a painted miniature.

Read off the art (~40 cells tall):
  a tall blocky torso (23-34) with a big grid of LRM 20 ports in each side
  of the chest; a small boxy head with a crest on top; a narrow belted
  waist over a skirted pelvis; huge flat rectangular slabs on the outer
  arms (each an LRM 10 box with its ports at the top front); boxy forearms
  with fists; long boxy legs with knee plates and block feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "ha_otoko_hko1c"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/ha_otoko/Haotoko.jpg",
              "/mnt/project-files/voxel/references/ha_otoko/Ha_otoko_ks_hyena_cso.jpg"]
SIGNATURE = ("tall blocky torso with a big LRM port grid in each side of the chest, small crested head, huge "
             "flat missile-box slabs on the outer arms, long boxy legs")
FEATURES = [
    "tall blocky torso",
    "big grid of LRM 20 ports in each side of the chest",
    "small boxy head with a crest",
    "narrow belted waist over a skirted pelvis",
    "huge flat rectangular LRM 10 slabs on the outer arms, ports at the top front",
    "boxy forearms with fists",
    "long boxy legs with knee plates and block feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -4


def body():
    ct = [yloft("armor", [(17, 0, 3, 3, 3, 0.6), (21, 0, 3, 3.2, 3.2, 0.7)]),                       # skirted pelvis
          yloft("frame", [(21, 0, 2.2, 2.6, 2.6, 0.5), (23, 0, 2.2, 2.6, 2.6, 0.5)]),             # waist
          yloft("armor", [(23, 0, 2.6, 3.6, 3.4, 0.7), (29, 0, 3, 4.2, 3.8, 0.8), (34, 0, 2.8, 3.8, 3.6, 0.7)]),
          xdrum(-5, 5, 19, 0, 1.4, "joint")]
    hd = [box([-2, 34, -4], [1, 37, 0], "armor"), box([-2, 35, -5], [1, 35, -5], "glow"),
          box([-1, 38, -3], [0, 39, 0], "frame")]                                                 # crest
    lt = [yloft("armor", [(23, -5, 2, 3.8, 3.6, 0.6), (34, -5.4, 2.4, 4.2, 3.8, 0.7)])]
    g, m = tube_box(-8, 25, -6, 2, 3, 3)                                      # LRM 20 grid
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 35, -2)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 29, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-5.5, 28.5, -5))], m


def leg():
    thigh = [yloft("armor", [(12, LX, 2, 2.4, 2.4, 0.5), (19, LX, 2.2, 2.8, 2.6, 0.6)])]
    shin = [yloft("armor", [(3, LX, 2, 2.6, 2.4, 0.5), (12, LX, 2.2, 2.8, 2.6, 0.6)]),
            box([-6, 9, -4], [-3, 13, -3], "plate")]                                             # knee plate
    foot = [yloft("armor", [(0, LX, 2.6, 4.8, 3, 0.6), (2, LX, 2.2, 3.4, 2.6, 0.4)])]
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-9.5, -7.5, 32, 0, 2, "joint")]
    upper = [yloft("armor", [(25, -10.5, 1.5, 1.8, 1.8, 0.4), (32, -10.5, 1.7, 2, 2, 0.4)])]
    fore = [yloft("armor", [(18, -10.5, 1.7, 2, 2, 0.4), (25, -10.5, 1.9, 2.2, 2.2, 0.5)]),
            box([-12, 15, -2], [-9, 17, 1], "joint")]                                             # fist
    g, m = tube_box(-15, 29, -5, 1, 2, 10)                                    # LRM 10 slab
    g.insert(0, box([-15, 22, -4], [-12, 34, 4], "armor"))
    return [part("la", "LA", sh, parent="lt", pivot=(-8.5, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-10.5, 31, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-10.5, 25, 0)),
            part("la_guns", "LA", g, parent="la_upper", pivot=(-14, 28, 0))], m


def parts(sheet):
    bd, tm = body()
    bd += [mirrored(p) for p in bd[2:]]
    la, am = arm()
    ll = leg()
    flip = lambda v: [-v[0], v[1], v[2]]  # noqa: E731
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": flip(tm), "LA": am, "RA": flip(am)})
