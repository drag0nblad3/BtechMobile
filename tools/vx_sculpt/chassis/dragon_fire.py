"""Dragon Fire DGR-7K, sculpted from the Shrapnel line art and a painted
miniature.

Read off the art (~36 cells tall):
  a long torso that slopes down to the front like a Dragon's, the cockpit
  canopy on the low rounded nose, a small turret block high on the back;
  a side torso block either side of the nose, the large VSP laser barrel
  out of the right one and an ER medium laser out of the left; the arms
  are gun pods on round shoulder joints high at the sides, the Gauss rifle
  a long barrel with a muzzle ring out of the left, the ER PPC with its
  coils out of the right; thick legs, rounded knees, big hooded feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "dragon_fire_dgr7k"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/dragon_fire/Dragon_Fire_S19.jpg",
              "/mnt/project-files/voxel/references/dragon_fire/DragonFire_GodAndDavion_3rdCetiHussars.jpeg"]
SIGNATURE = ("long torso sloping down to a low canopy nose, gun-pod arms high at the sides with a long Gauss "
             "barrel left and an ER PPC right, VSP laser out of the right side torso, thick legs on hooded feet")
FEATURES = [
    "long torso sloping down to the front, canopy on the low rounded nose",
    "small turret block high on the back",
    "side torso block either side of the nose: large VSP laser right, ER medium laser left",
    "arms are gun pods on round shoulder joints high at the sides",
    "Gauss rifle a long barrel with a muzzle ring out of the left pod",
    "ER PPC with coils out of the right pod",
    "thick legs, rounded knees, big hooded feet",
]
PROPORTIONS = {"legs": 0.45}
ASSEMBLIES = ["hd", "ct_turret", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -5


def body():
    ct = [yloft("armor", [(17, 0, 2.8, 3.2, 3.2, 1.0), (21, 0, 3.2, 3.6, 3.6, 1.2)]),                  # pelvis
          zloft("armor", [(-9, 0, 24.5, 2, 2, 0.8), (-7, 0, 25, 3, 3, 1.2), (-3, 0, 26.5, 3.4, 4, 1.4),
                          (2, 0, 28, 3.4, 4.4, 1.4), (6, 0, 29, 2.8, 3.6, 1.2)]),
          xdrum(-6, 6, 19, 0, 1.8, "joint")]
    hd = [zloft("armor", [(-10, 0, 24, 1.4, 1.4, 0.5), (-8, 0, 24.5, 2.2, 2.2, 0.8), (-5, 0, 25.5, 2.2, 2.4, 0.8)]),
          box([-2, 26, -9], [1, 27, -6], "glow")]                                                     # canopy
    tur = [box([-2, 31, 1], [1, 33, 5], "armor"), box([1, 33, 4], [1, 35, 4], "frame")]               # turret, mast
    lt = [yloft("armor", [(21, -4.5, 2.2, 5, 3.4, 0.9), (28, -4.5, 2.4, 5.4, 3.6, 1.0), (30, -4.3, 2, 4, 3, 0.8)])]
    rt = mirrored(part("lt", "LT", lt, parent="ct", pivot=(-4.5, 26, 0)))
    lg, lm = tube(-5, 24, -2, -8, 0.8)                                                               # ER medium laser
    rg, rm = tube(4, 24, -5, -10, 1.0)                                                               # large VSP laser
    rg.insert(1, loft("z", [(-7, ring(4, 24, 1.4)), (-6, ring(4, 24, 1.4))], "frame"))
    return [part("ct", "CT", ct, pivot=(0, 25, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 25, -7)),
            part("ct_turret", "CT", tur, parent="ct", pivot=(0, 33, 3)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 26, 0)), rt,
            part("lt_gun", "LT", lg, parent="lt", pivot=(-5, 24, -6)),
            part("rt_gun", "RT", rg, parent="rt", pivot=(4, 24, -6))], {"LT": lm, "RT": rm}


def leg():
    thigh = [yloft("armor", [(12, LX, 2.6, 3.2, 3, 0.9), (17, LX, 3, 3.6, 3.4, 1.1)])]
    shin = [yloft("armor", [(3, LX, 2.6, 3.2, 3, 0.9), (8, LX, 3, 3.6, 3.4, 1.1), (12, LX, 2.8, 3.6, 3.2, 1.0)]),
            loft("z", [(-4, disc(-5, 11.5, 1.8)), (-3, disc(-5, 11.5, 2))], "plate")]                    # knee
    foot = [yloft("armor", [(0, LX, 3.2, 6, 3.6, 1.2), (3, LX, 2.6, 4, 2.8, 1.0)])]
    return [part("ll", "LL", thigh, pivot=(LX, 17, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm(side):
    """Gun pod arm; side -1 is the Gauss rifle (left), +1 the ER PPC (right)."""
    x = -11 if side < 0 else 10
    sh = [xdrum(-9, -6, 28, 0, 2.2, "joint") if side < 0 else xdrum(5, 8, 28, 0, 2.2, "joint")]
    pod = [zloft("armor", [(-4, x, 28, 2.8, 3, 1.0), (3, x, 28, 3, 3.2, 1.2)])]
    if side < 0:
        g, m = tube(x, 28, -1, -16, 1.4)                                                             # Gauss rifle
        g.insert(1, loft("z", [(-15, ring(x, 28, 1.9)), (-14, ring(x, 28, 1.9))], "frame"))
    else:
        g, m = tube(x, 28, -1, -13, 1.3)                                                             # ER PPC
        for z in (-6, -9):
            g.insert(1, loft("z", [(z - 1, ring(x, 28, 1.8)), (z, ring(x, 28, 1.8))], "frame"))
    s, L = ("l", "LA") if side < 0 else ("r", "RA")
    return [part(f"{s}a", L, sh, parent=f"{s}t", pivot=(7.5 * side, 28, 0), joint="shoulder"),
            part(f"{s}a_fore", L, pod, parent=f"{s}a", pivot=(x, 28, 0)),
            part(f"{s}a_guns", L, g, parent=f"{s}a_fore", pivot=(x, 28, -6))], m


def parts(sheet):
    bd, mz = body()
    la, lm = arm(-1)
    ra, rm = arm(1)
    mz.update({"LA": lm, "RA": rm})
    ll = leg()
    return bd + la + ra + ll + [mirrored(p) for p in ll], mz
