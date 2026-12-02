"""Hatamoto-Hi HTM-27U, sculpted from the Hatamoto-Chi line art (3050 and
3050 Upgrade), the Hatamoto variant plates in Field Manual: Draconis
Combine/GU28, and the painted render. The Kaze, Ku and Mizo share this
chassis and import its body here, changing only the chest weapons.

Read off the art (~42 cells tall):
  a samurai: a kabuto helmet (36-40) with a forward-swept crest over a
  dark face slot; a broad chest (25-36) with the weapon ports in its front;
  tall rectangular shoulder plates (sode) rising above the shoulders; a
  belted waist with a skirt of hanging plates (kusazuri); fat forearms
  each wrapped round a PPC barrel, a hand under the right one; straight
  legs with round knee discs and block feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hatamoto_hi_htm27u"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hatamoto_hi/Hatamoto-Hi_HTM-27U_GU28.jpg",
              "/mnt/project-files/voxel/references/hatamoto_hi/3050U_Hatamoto-Chi.jpg",
              "/mnt/project-files/voxel/references/hatamoto_hi/Hatamoto-Chi_RGilClan_v33.jpg"]
SIGNATURE = ("samurai: kabuto helmet with a swept crest, tall rectangular sode shoulder plates, a skirt of "
             "hanging plates at the waist, fat PPC forearms, straight legs with round knee discs")
FEATURES = [
    "kabuto helmet with a forward-swept crest over a dark face slot",
    "broad chest with the weapon ports in its front",
    "tall rectangular sode shoulder plates rising above the shoulders",
    "belted waist with a skirt of hanging plates",
    "fat forearms each wrapped round a PPC barrel, a hand under the right",
    "straight legs with round knee discs and block feet",
]
PROPORTIONS = {"legs": 0.47}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def pulse_ports():
    """HTM-27U: two medium pulse lasers in each side of the chest."""
    g = [box([-7, 30, -5], [-3, 32, -4], "plate")]
    for x in (-6, -4):
        g.append(erase([x, 31, -5], [x, 31, -5]))
    return g, [-5.5, 31.5, -5.0]


def body(chest):
    ct = [yloft("armor", [(17, 0, 3, 3.4, 3.4, 0.8), (21, 0, 3.2, 3.6, 3.6, 0.9)]),                 # pelvis
          yloft("frame", [(21, 0, 2.8, 3.2, 3.2, 0.6), (24, 0, 2.8, 3.2, 3.2, 0.6)]),             # belt
          yloft("armor", [(24, 0, 3.4, 4.2, 3.8, 1.0), (30, 0, 3.8, 4.6, 4.2, 1.2), (36, 0, 3.4, 4.2, 3.8, 1.0)]),
          xdrum(-6, 6, 19, 0, 1.8, "joint")]
    for x0 in (-6, -2, 2):
        ct.append(box([x0, 14, -5], [x0 + 3, 21, -4], "plate"))              # skirt plates
        for y in (16, 18, 20):
            ct.append(box([x0, y, -5], [x0 + 3, y, -5], "recess"))
    for x in range(-3, 3, 2):
        ct.append(box([x, 22, -4], [x, 23, -4], "recess"))                   # belt ribs
    hd = [box([-2, 36, -4], [1, 39, 1], "armor"), box([-3, 39, -4], [2, 40, 2], "armor"),
          box([-1, 37, -5], [0, 38, -5], "glow")]
    for k in range(5):
        hd.append(box([-1 - k, 41 + k, -4], [-1 - k, 41 + k, -3], "trim"))   # V crest
        hd.append(box([k, 41 + k, -4], [k, 41 + k, -3], "trim"))
    hd.append(box([-4, 39, -5], [3, 39, 2], "armor"))                       # helmet brim
    lt = [yloft("armor", [(25, -5.5, 2.4, 4, 3.6, 0.8), (35, -5.8, 2.6, 4.4, 3.8, 0.9)])]
    g, m = chest()
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 38, -1.5)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 30, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-5, 31, -4.5))], m


def leg():
    thigh = [yloft("armor", [(12, LX, 2.4, 2.8, 2.6, 0.6), (19, LX, 2.6, 3.2, 3, 0.7)])]
    shin = [yloft("armor", [(3, LX, 2.4, 3, 2.8, 0.6), (12, LX, 2.4, 3, 2.8, 0.6)]),
            xdrum(-8, -7, 11, 0, 2, "joint"), loft("z", [(-4, ring(-4.5, 11, 1.8)), (-3, ring(-4.5, 11, 1.8))], "joint")]
    foot = [yloft("armor", [(0, LX, 3, 5, 3.4, 0.6), (3, LX, 2.6, 3.6, 3, 0.5)])]
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-10, -8, 33, 0, 2, "joint"),
          box([-14, 30, -4], [-11, 40, 4], "armor"), box([-15, 33, -4], [-15, 40, 4], "plate")]   # sode
    upper = [yloft("frame", [(26, -11, 1.4, 1.6, 1.6, 0.3), (32, -11, 1.6, 1.8, 1.8, 0.4)])]
    fore = [zloft("armor", [(-5, -11, 24.5, 2.4, 2.6, 0.7), (3, -11, 24.5, 2.6, 2.8, 0.8)])]
    g, m = tube(-11, 24.5, -4, -10, 1.3)                                     # PPC
    g.insert(1, loft("z", [(-8, ring(-11, 24.5, 1.9)), (-6, ring(-11, 24.5, 1.9))], "frame"))
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 33, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11, 31, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11, 26, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11, 24.5, -6))], m


def build(chest=pulse_ports, rt_only=False):
    bd, tm = body(chest)
    rt = [mirrored(p) for p in bd[2:]]
    if rt_only:                                                              # chest guns on the right only
        bd = bd[:3]
    bd += rt
    la, am = arm()
    ra = [mirrored(p) for p in la]
    ra[2]["shapes"] = ra[2]["shapes"] + [box([9, 21, -4], [11, 22, -2], "joint")]   # right hand
    ll = leg()
    flip = lambda v: [-v[0], v[1], v[2]]  # noqa: E731
    mz = {"RT": flip(tm), "LA": am, "RA": flip(am)}
    if not rt_only:
        mz["LT"] = tm
    return bd + la + ra + ll + [mirrored(p) for p in ll], mz


def parts(sheet):
    return build()
