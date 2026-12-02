"""Argus AGS-4D, sculpted from the AB3 line art and the MW4 render.

Read off the art (~42 cells tall):
  a compact headless torso (26-38) with angular framed panels and a sensor
  eye on each side of the front; big round actuator discs at the shoulders
  and hips; the arms are shoulder pods: the right a long rotary autocannon
  barrel on a boxy housing with a machine gun under it, the left a big
  round LRM 10 drum with a tube face forward; long legs with round knee
  discs on the outside and long segmented feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "argus_ags4d"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/argus/Argus_AB3.jpg",
              "/mnt/project-files/voxel/references/argus/MW4-M_Argus.png"]
SIGNATURE = "compact headless torso between shoulder pods: a long rotary barrel right, a round LRM drum left; long legs"
FEATURES = [
    "compact headless torso with angular framed panels, a sensor eye each side of the front",
    "big round actuator discs at the shoulders and hips",
    "right arm pod: long rotary autocannon barrel on a boxy housing, machine gun under it",
    "left arm pod: big round LRM 10 drum, tube face forward",
    "long legs with round knee discs on the outside",
    "long segmented feet",
]
PROPORTIONS = {"legs": 0.56}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns", "ll_disc", "rl_disc"]

LX = -5


def body():
    ct = [yloft("armor", [(22, 0, 3, 3.5, 3, 1.0), (26, 0, 3.5, 4, 3.5, 1.0)]),               # pelvis
          yloft("armor", [(26, 0, 3.5, 4.5, 3.5, 1.0), (36, 0, 4, 5, 4, 1.2), (38, 0, 3.5, 4, 3.5, 1.0)]),
          xdrum(-7, 7, 24, 0, 2, "joint")]
    hd = [yloft("armor", [(33, 0, 2.6, 5.5, 2, 0.8), (38, 0, 2.6, 5.5, 2, 0.8), (39, 0, 2.2, 4.5, 2, 0.6)]),
          box([-2, 36, -6], [1, 36, -6], "glow"), box([-1, 33, -6], [0, 35, -6], "recess")]
    for y in (28, 30):
        ct.append(box([-3, y, -5], [2, y, -5], "recess"))                    # framed panels
    side = [(27, 5, 2, 4, 3.5, 0.8), (37, 5.5, 2.4, 4.5, 3.8, 0.9)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    rt = [yloft("armor", [(y, cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    lg, lm = tube(-5, 34, -3, -6, 1.1)
    rg, rm = tube(5, 34, -3, -6, 1.1)
    return [part("ct", "CT", ct, pivot=(0, 31, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 36, -3)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 32, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(5, 32, 0)),
            part("lt_gun", "LT", lg, parent="lt", pivot=(-5, 34, -4)),
            part("rt_gun", "RT", rg, parent="rt", pivot=(5, 34, -4))], {"LT": lm, "RT": rm}


def leg():
    thigh = [yloft("armor", [(14, LX, 2.2, 3, 2.8, 0.8), (23, LX, 2.6, 3.4, 3, 1.0)])]
    disc_ = [xdrum(-9, -7, 14, 0, 2.4, "joint")]
    shin = [yloft("armor", [(3, LX, 1.8, 2.4, 2.4, 0.6), (14, LX, 2.2, 3, 2.8, 0.8)])]
    foot = [yloft("armor", [(0, LX, 2.8, 7, 5, 0.9), (2, LX, 2.4, 6, 4.4, 0.8), (3, LX, 1.8, 3, 2.6, 0.6)]),
            erase([-6, 0, -5], [-6, 1, -5]), erase([-6, 0, 2], [-6, 1, 2])]  # segment gaps
    return [part("ll", "LL", thigh, pivot=(LX, 23, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 14, 0), joint="knee"),
            part("ll_disc", "LL", disc_, parent="ll_shin", pivot=(-8, 14, 0)),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 3, 0), joint="ankle")]


def arms():
    la = [xdrum(-9.5, -7, 34, 0, 3, "joint")]
    drum = [loft("z", [(-6, ring(-12.5, 34, 3.6)), (5, ring(-12.5, 34, 3.6))], "armor"),
            box([-14, 29, -2], [-11, 30, 3], "armor")]                       # under-hung box
    lg, lm = tube_box(-15, 32, -7, 2, 2, 2, "armor")
    ra = [xdrum(7, 9.5, 34, 0, 3, "joint")]
    house = [zloft("armor", [(-6, 12.5, 34, 2.8, 3.2, 1.0), (4, 12.5, 34, 2.8, 3.2, 1.0)])]
    rg, rm = tube(12, 35, -4, -16, 1.6)
    rg.insert(1, loft("z", [(-12, ring(12, 35, 1.9)), (-8, ring(12, 35, 1.9))], "frame"))
    for x, y in ((11, 34), (12, 35)):
        rg.append(erase([x, y, -16], [x, y, -16]))                           # rotary bores
    mg, _ = tube(12, 31, -4, -8, 0.8)
    rg += mg
    return [part("la", "LA", la, parent="lt", pivot=(-8, 34, 0), joint="shoulder"),
            part("la_fore", "LA", drum, parent="la", pivot=(-12.5, 34, 0)),
            part("la_guns", "LA", lg, parent="la_fore", pivot=(-12.5, 34, -6)),
            part("ra", "RA", ra, parent="rt", pivot=(8, 34, 0), joint="shoulder"),
            part("ra_fore", "RA", house, parent="ra", pivot=(12.5, 34, 0)),
            part("ra_guns", "RA", rg, parent="ra_fore", pivot=(12, 35, -5))], {"LA": lm, "RA": rm}


def parts(sheet):
    bd, mz = body()
    ar, am = arms()
    mz.update(am)
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], mz
