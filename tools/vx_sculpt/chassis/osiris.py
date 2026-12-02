"""Osiris OSR-3D, sculpted from its TRO line art.

Read off the art (feet to torso top ~790 px ~ 41 cells, 19 px per cell):
  a ball cockpit body (27-38) wrapped by a visor band, two laser barrels and
  a machine gun poking from its front; a small top box with canopy slits and
  a big gun raised forward over the right torso; side torso boxes with vent grilles; a boxy pelvis (21-27);
  long bird legs (hip 24) with round hip actuators, reverse knees, upright
  tarsi and wide three-toed feet. The right arm is a box with two laser
  barrels held forward; the left arm a tall SRM 6 box with a 2x3 tube face.
"""
import math

from sculpt import ball, box, erase, mirrored, part, tube, tube_box, xdrum, yloft  # noqa: F401

UNIT = "osiris_osr3d"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/osiris/Osiris.jpg"]
SIGNATURE = ("ball-cockpit light 'Mech on long bird legs: visor band and chest lasers on the ball, "
             "tall SRM 6 box on the left arm, twin-laser right arm, big gun raised on top")
FEATURES = [
    "ball-shaped body wrapped by a visor band",
    "laser barrels and a machine gun poking from the ball front",
    "small top box with canopy slits",
    "side torso boxes with vent grilles",
    "big gun on a housing over the right torso, barrel raised forward",
    "boxy pelvis with round hip actuators",
    "long reverse-knee legs, upright tarsi, wide three-toed feet",
    "right arm: box with two laser barrels; left arm: tall SRM 6 box with a 2x3 tube face",
]
PROPORTIONS = {"legs": 0.52}  # hip over the whole height, top gun included
VARIANTS = ["osiris_osr4d", "osiris_osr5d"]
ASSEMBLIES = ["hd", "ct_guns", "lt_gun", "rt_gun", "la_guns", "ra_guns", "ll_hipcap", "rl_hipcap"]

LX = -6.5


def body(sheet):
    ct = [ball(0, 32.5, -0.5, 6.0),
          yloft("plate", [(33, 0, 6.2, 6.6, 6.2, 2.8), (33, 0, 6.2, 6.6, 6.2, 2.8)]),   # visor band
          yloft("armor", [(21, 0, 3, 3.5, 3, 1.0), (27, 0, 3.5, 4, 3.5, 1.2)])]      # pelvis
    ct.append(xdrum(-5.5, 5.5, 24, 0, 1.8, "joint"))                               # hip axle
    ct.append(box([-2, 33, -8], [1, 33, -8], "glow"))
    guns, m = [], []
    for w, (cx, cy) in zip(sheet["torso"]["CT"], [(-2.5, 29.5), (1.5, 29.5)]):
        g, mz = tube(cx, cy, -5, -8, 0.6)
        guns += g
        m.append(mz)
    hd = [yloft("armor", [(37, 0, 2.5, 2, 5, 0.8), (40, 0, 2.5, 2, 5, 0.8)]),
          box([-2, 39, -3], [1, 39, -3], "recess"), box([-1, 38, -3], [0, 38, -3], "glow")]
    parts = [part("ct", "CT", ct, pivot=(0, 30, 0)),
             part("hd", "HD", hd, parent="ct", pivot=(0, 38, -1))]
    mount = [box([-3, 28, -5], [2, 30, -5], "gun" if guns else "plate")]  # chest gun mount
    parts.append(part("ct_guns", "CT", guns + mount, parent="ct", pivot=(0, 29, -5)))
    return parts, ({"CT": m} if m else {})


def side(sheet, s):
    """One side torso box (s=-1 left, built at -x then mirrored by caller)."""
    lt = [yloft("armor", [(29, -7, 2, 1, 6, 0.8), (37, -7, 2, 1, 6, 0.8)]),
          box([-9, 31, 0], [-9, 35, 3], "recess")]
    for y in (32, 34):
        lt.append(box([-9, y, 0], [-9, y, 3], "frame"))                 # vent grille
    return lt


def side_gun(weapons, x0):
    if not weapons:
        return [box([x0, 31, -4], [x0 + 1, 32, -4], "plate")], None    # blank mount
    big = any(w["size"] > 1 for w in weapons)
    g, m = tube(x0 + 1, 31.5, -3, -8 if big else -6, 1.2 if big else 0.6)
    return g + [box([x0, 30, -4], [x0 + 1, 33, -3], "gun")], m


def top_gun(weapons):
    """Big gun on a housing over the right torso, barrel raised forward."""
    if not weapons:
        return [box([2, 38, -1], [5, 39, 3], "plate")], None
    g = [box([2, 38, -2], [6, 40, 4], "armor"), box([2, 41, -1], [5, 42, 2], "armor")]  # housing, breech
    for k in range(7):
        g.append(box([3, 42 + k, -1 - k], [4, 43 + k, -k], "gun"))      # barrel raised 45 degrees
    g += [box([2, 47, -9], [5, 50, -8], "gun"), erase([3, 48, -9], [3, 48, -9])]  # muzzle collar, bore
    return g, [3.5, 48.5, -9.0]


def legs():
    cap = [xdrum(-10, -8, 24, 0, 2.2, "joint")]
    thigh = [yloft("armor", [(15, LX, 1.8, 2.2, 2.2, 0.7), (24, LX, 2.2, 2.6, 2.6, 0.9)])]
    shin = [yloft("armor", [(7, LX, 1.5, 2, 2.2, 0.6), (15, LX, 1.8, 2.4, 2.4, 0.7)])]
    tarsus = [yloft("frame", [(3, LX, 1.2, 1.2, 1.2, 0.4), (7, LX, 1.4, 1.4, 1.4, 0.5)])]
    foot = [box([-9, 0, -3], [-5, 1, 2], "armor"), box([-10, 0, -7], [-8, 1, -3], "armor"),
            box([-6, 0, -7], [-4, 1, -3], "armor"), box([-8, 0, 3], [-6, 1, 5], "armor")]
    return [part("ll", "LL", thigh, pivot=(LX, 24, 0), joint="hip"),
            part("ll_hipcap", "LL", cap, parent="ll", pivot=(-9, 24, 0)),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 15, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 7, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arms(sheet):
    la = [xdrum(-11, -9, 34, 0, 1.6, "joint")]
    lf = [yloft("armor", [(30, -12.5, 1.8, 4, 2.5, 0.6), (34, -12.5, 1.8, 4, 2.5, 0.6)])]
    lm = None
    if sheet["arms"]["LA"]:
        lg, lm = tube_box(-15, 29, -9, 2, 3, 5)                        # tall SRM 6 box
        lg += [box([-15, 36, -9], [-11, 41, -5], "armor")]
    else:
        lg = [box([-14, 31, -6], [-12, 33, -5], "plate")]              # empty hardpoint cap
    ra = [xdrum(9, 11, 34, 0, 1.6, "joint")]
    rf = [yloft("armor", [(31, 12.5, 2, 5, 3, 0.7), (35, 12.5, 2, 5, 3, 0.7)])]
    rg, rm = [], None
    for cy in (33, 35.5)[:len(sheet["arms"]["RA"])]:
        g, m = tube(13, cy, -5, -9, 1.1)
        rg += g
        rm = rm or m
    rg = rg or [box([11, 32, -6], [13, 34, -6], "plate")]
    rg.append(box([11, 31, -6], [13, 35, -5], "gun"))
    for bx in ([12, 32, -6], [12, 34, -6]):
        rg.append(erase(bx, bx)) if sheet["arms"]["RA"] else None
    out = [part("la", "LA", la, parent="lt", pivot=(-10, 34, 0), joint="shoulder"),
           part("la_fore", "LA", lf, parent="la", pivot=(-12.5, 32, 0)),
           part("la_guns", "LA", lg, parent="la_fore", pivot=(-13, 32, -5)),
           part("ra", "RA", ra, parent="rt", pivot=(10, 34, 0), joint="shoulder"),
           part("ra_fore", "RA", rf, parent="ra", pivot=(12.5, 33, 0)),
           part("ra_guns", "RA", rg, parent="ra_fore", pivot=(12.5, 33, -5))]
    m = {}
    if lm:
        m["LA"] = lm
    if rm:
        m["RA"] = rm
    return out, m


def parts(sheet):
    b, bm = body(sheet)
    lt = part("lt", "LT", side(sheet, -1), parent="ct", pivot=(-7, 33, 0))
    rt = mirrored(lt)
    lg, lgm = side_gun(sheet["torso"]["LT"], -8)
    rg, rgm = top_gun(sheet["torso"]["RT"])
    guns = [part("lt_gun", "LT", lg, parent="lt", pivot=(-7, 31, -4)),
            part("rt_gun", "RT", rg, parent="rt", pivot=(4, 40, 0))]
    a, am = arms(sheet)
    ll = legs()
    rl = [mirrored(p) for p in ll]
    m = {**bm, **am}
    if lgm:
        m["LT"] = lgm
    if rgm:
        m["RT"] = rgm
    return b + [lt, rt] + guns + a + ll + rl, m
