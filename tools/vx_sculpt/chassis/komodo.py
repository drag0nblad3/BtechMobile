"""Komodo KIM-2, sculpted from the 3055 Upgrade line art and the KIM painting.

Read off the references (~44 cells tall):
  a wide flat-topped box torso (25-41) with a hooded cockpit window on the
  upper front, a recessed vent bay below it and two antenna rods on the
  back; ball shoulders on both upper corners; a round pelvis drum (21-25);
  long legs with clawed feet. Each forearm is a thick block held forward
  with a fist, three laser apertures in two rows on its front.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, tube, tube_box, yloft  # noqa: F401

UNIT = "komodo_kim2"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/komodo/3055u_Komodo.jpg",
              "/mnt/project-files/voxel/references/komodo/KIM-Komodo.png"]
SIGNATURE = ("wide flat box torso with a hooded cockpit, ball shoulders and a pelvis drum: laser-boat "
             "forearms held forward with fists, three apertures in each")
FEATURES = [
    "wide flat-topped box torso",
    "hooded cockpit window on the upper front, recessed vent bay below it",
    "two antenna rods on the back",
    "ball shoulders on both upper corners",
    "round pelvis drum under the torso",
    "forearms held forward: thick blocks with fists, three laser apertures each",
    "long legs with clawed feet",
]
PROPORTIONS = {"legs": 0.52}
VARIANTS = ["komodo_kim2a", "komodo_kim2c", "komodo_kim3c"]
ASSEMBLIES = ["hd", "ct_rods", "la_guns", "ra_guns"]

LX = -5


def torso():
    ct = [yloft("armor", [(25, 0, 3, 5, 5, 1.0), (40, 0, 3, 6, 5, 1.0), (41, 0, 2.5, 5, 4.5, 0.8)]),
          loft("y", [(21, disc(0, 0, 3.5)), (24, disc(0, 0, 4.2))], "frame"),   # pelvis drum
          box([-2, 27, -6], [1, 32, -6], "recess")]                    # vent bay
    for y in (28, 30):
        ct.append(box([-2, y, -6], [1, y, -6], "frame"))
    hd = [yloft("armor", [(33, -1.5, 3.2, 10, 0, 1.2), (38, -1.5, 3.2, 10, 0, 1.2), (40, -1.5, 2.5, 8, 0, 0.8)]),
          box([-4, 34, -10], [0, 37, -10], "recess"), box([-3, 35, -10], [-1, 36, -10], "glow")]
    rods = [box([-3, 42, 2], [-2, 42, 3], "frame"), box([-3, 43, 3], [-3, 49, 3], "frame"),
            box([-1, 43, 3], [-1, 47, 3], "frame")]
    return [part("ct", "CT", ct, pivot=(0, 32, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-1, 36, -5)),
            part("ct_rods", "CT", rods, parent="ct", pivot=(-2, 42, 3))]


def side_and_leg():
    lt = [yloft("armor", [(25, -4.5, 1.5, 4, 4, 0.8), (32, -6.5, 3.5, 5.5, 5, 1.0), (40, -6.5, 3.5, 6, 5, 1.0),
                          (41, -6.5, 3, 5, 4.5, 0.8)]),
          box([-9, 34, -7], [-5, 34, -7], "plate"), box([-10, 33, -5], [-10, 38, 3], "plate")]
    thigh = [yloft("armor", [(13, LX, 2.2, 3, 3, 0.8), (23, LX, 2.6, 3.5, 3, 1.0)])]
    shin = [yloft("armor", [(3, LX, 2.4, 3, 3, 0.8), (13, LX, 2.6, 3.5, 3, 0.9)]),
            box([-6, 6, -4], [-5, 10, -4], "recess")]
    foot = [yloft("armor", [(0, LX, 3, 6, 3.5, 0.8), (2, LX, 2.8, 5, 3.5, 0.8)]),
            erase([-6, 0, -6], [-6, 1, -4]), erase([-4, 0, -6], [-4, 1, -4]),
            box([-6, 0, 4], [-5, 0, 5], "joint")]
    return [part("lt", "LT", lt, parent="ct", pivot=(-6, 32, 0)),
            part("ll", "LL", thigh, pivot=(LX, 23, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def left_arm(weapons):
    sh = [ball(-13.5, 40.5, 0, 3.8, "plate"),                                        # ball shoulder
          yloft("frame", [(27, -13, 1.5, 1.8, 1.8, 0.5), (37, -13, 1.5, 1.8, 1.8, 0.5)])]
    fore = [yloft("armor", [(22, -13, 2.5, 7, 3, 0.9), (27, -13, 2.5, 7, 3, 0.9)]),
            box([-15, 21, -10], [-12, 25, -8], "joint"),                # fist
            box([-15, 23, -11], [-12, 23, -11], "frame")]
    if any(w["size"] > 1 for w in weapons):                            # KIM-2A: ER large laser
        guns, m = tube(-16.5, 25.5, -6, -12, 1.2)
        guns.append(box([-18, 24, -7], [-16, 27, -5], "gun"))
    else:
        guns = [box([-18, 22, -8], [-16, 26, -2], "gun")]
        m = None
        for x, y in [(-17, 23), (-17, 25), (-16, 24)][:len(weapons)]:
            guns.append(erase([x, y, -8], [x, y, -8]))                 # laser apertures
            m = m or [x + 0.5, y + 0.5, -8.0]
    return [part("la", "LA", sh, parent="lt", pivot=(-11, 39, 0), joint="shoulder"),
            part("la_fore", "LA", fore, parent="la", pivot=(-13, 27, 0)),
            part("la_guns", "LA", guns, parent="la_fore", pivot=(-17, 24, -5))], m


def parts(sheet):
    body = torso()
    left = side_and_leg()
    right = [mirrored(p) for p in left]
    la, la_m = left_arm(sheet["arms"]["LA"])
    ra_src, ra_m = left_arm(sheet["arms"]["RA"])
    ra = [mirrored(p) for p in ra_src]
    flip = lambda m: [-m[0], m[1], m[2]]  # noqa: E731
    return (body + [left[0], right[0]] + la + ra + left[1:] + right[1:],
            {"LA": la_m, "RA": flip(ra_m)})
