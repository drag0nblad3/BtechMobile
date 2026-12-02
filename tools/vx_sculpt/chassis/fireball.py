"""Fireball ALM-7D, sculpted from the 3055 TRO and Upgrade line art.

Read off the art (~38 cells tall):
  a round ball torso (22-35), the cockpit a barred visor near the top of the
  sphere, a long tapered keel panel with a grille running down its front; a
  flat saucer skirt around the waist; a small launcher box on each top
  shoulder (Streak SRM 2 tubes on the left, a machine gun port on the
  right); segmented arms from round shoulder joints into big blocky
  forearms with hands; legs with knee caps, slim strapped shins and big
  oval feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "fireball_alm7d"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/fireball/ALM-Fireball.png",
              "/mnt/project-files/voxel/references/fireball/ALM-XF_Fireball.jpg"]
SIGNATURE = ("round ball torso with a barred visor and a tapered front keel, flat saucer waist skirt, small "
             "launcher boxes on the shoulders, blocky forearms with hands, big oval feet")
FEATURES = [
    "round ball torso",
    "cockpit a barred visor near the top of the sphere",
    "long tapered keel panel with a grille down the front",
    "flat saucer skirt around the waist",
    "small launcher box on each top shoulder: Streak SRM 2 left, machine gun right",
    "segmented arms into big blocky forearms with hands",
    "knee caps, slim strapped shins, big oval feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun"]

LX = -4


def body():
    ct = [yloft("armor", [(18, 0, 2, 2.6, 2.6, 0.6), (21, 0, 2.6, 3, 3, 0.8)]),                     # pelvis
          loft("y", [(22, disc(0, 0, 4)), (25, disc(0, 0, 6)), (29, disc(0, 0, 6.6)),
                     (33, disc(0, 0, 5.6)), (36, disc(0, 0, 3.4))], "armor"),                   # ball torso
          loft("y", [(21, disc(0, -0.5, 6.4)), (22, disc(0, -0.5, 6.4))], "plate"),                     # saucer skirt
          xdrum(-5, 5, 19, 0, 1.4, "joint")]
    hd = [yloft("armor", [(21, 0, 0.8, 7.4, 0, 0.3), (26, 0, 2, 7.6, 0, 0.7), (30, 0, 2.4, 7, 0, 0.8)]),   # keel
          box([-3, 32, -7], [2, 33, -5], "glow")]
    for x in (-2, 0):
        hd.append(box([x, 32, -7], [x, 33, -7], "frame"))                    # visor bars
    for y in (26, 28):
        hd.append(box([-2, y, -8], [1, y, -8], "recess"))                    # keel grille
    lt = [yloft("armor", [(28, -5, 1.6, 3, 3, 0.6), (35, -5.5, 1.6, 3, 3, 0.6)])]
    lg, lm = tube_box(-8, 35, -3, 2, 1, 4)                                    # Streak SRM 2
    rg, rm = tube(5, 36, 0, -3, 1.2, "armor")                               # machine gun housing
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 28, -5)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 29, 0)),
            part("lt_gun", "LT", lg, parent="lt", pivot=(-5.5, 36.5, -1)),
            part("rt_gun", "RT", rg, parent="rt", pivot=(5, 36, -2))], {"LT": lm, "RT": rm}


def leg():
    thigh = [yloft("armor", [(12, LX, 1.3, 1.7, 1.7, 0.4), (18, LX, 1.6, 2, 2, 0.5)])]
    shin = [yloft("armor", [(3, LX, 1.2, 1.5, 1.5, 0.3), (9, LX, 1.6, 2, 2, 0.5), (12, LX, 1.4, 1.8, 1.8, 0.4)]),
            box([-5, 9, -3], [-4, 12, -3], "plate")]                                             # knee cap
    for y in (5, 7):
        shin.append(box([-5, y, -2], [-4, y, -2], "frame"))                  # straps
    foot = [loft("y", [(0, disc(-4, -1.5, 3.4)), (2, disc(-4, -1.5, 3)), (3, disc(-4, -1, 1.6))], "armor")]
    return [part("ll", "LL", thigh, pivot=(LX, 18, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 12, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [ball(-8, 31, 0, 2.2, "joint")]
    upper = [yloft("frame", [(25, -9, 1.1, 1.3, 1.3, 0.3), (30, -9, 1.3, 1.5, 1.5, 0.3)]),
             box([-10, 27, -1], [-8, 28, 1], "joint")]                                         # elbow band
    fore = [yloft("armor", [(18, -9.5, 1.6, 2, 1.8, 0.5), (25, -9.5, 1.8, 2.2, 2, 0.6)])]
    for x in (-11, -10, -9):
        fore.append(box([x, 15, -2], [x, 17, -1], "joint"))                  # fingers
    return [part("la", "LA", sh, parent="lt", pivot=(-7.5, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-9, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-9, 25, 0))]


def parts(sheet):
    bd, mz = body()
    bd.insert(3, mirrored(bd[2]))
    la = arm()
    ll = leg()
    return bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll], mz
