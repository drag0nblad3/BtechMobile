"""Hellstar, sculpted from the TRO 3060 line art and the WDS painting.

Read off the art (top of torso to the planted foot ~460 px ~ 50 cells):
  y 0-4 flat feet with a split toe, 5-20 tall boxy shins with a plate and a
  round hatch on the front, 21-23 knees, 24-31 short thighs; a tall boxy
  torso (30-49) set on top, its sloped front carrying a big four-pane canopy,
  a torso ER PPC muzzle low on each front corner. Arms hang from high
  shoulders with the forearms forward: each forearm is a long rectangular
  ER PPC pod with ribbed vents and a long barrel.
"""
from sculpt import box, erase, loft, mirrored, part, ring, tube, yloft, zloft  # noqa: F401

UNIT = "hellstar"
VOXEL_SIZE = 0.052
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hellstar/Hellstar.jpg",
              "/mnt/project-files/voxel/references/hellstar/WDS_Hellstar.png"]
SIGNATURE = ("tall boxy torso with a sloped four-pane canopy and PPC muzzles low on its front corners, "
             "long ER PPC pod forearms held forward from high shoulders, tall boxy shins")
FEATURES = [
    "tall boxy torso, deeper than wide, on top of the legs",
    "sloped front face with a big four-pane canopy",
    "torso ER PPC muzzle low on each front corner",
    "raised spine along the torso roof",
    "high shoulders; forearms are long rectangular ER PPC pods held forward",
    "ribbed vents along the outer side of each pod, long PPC barrel with rings",
    "tall boxy shins with a front plate and a round hatch, flat feet with a split toe",
]
PROPORTIONS = {"legs": 0.62}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns", "ll_hatch", "rl_hatch"]

LX = -5  # leg centre


def torso():
    ct = [yloft("armor", [(31, 0, 3, 6, 7, 1.0), (34, 0, 3, 8, 8, 1.0), (45, 0, 3, 8, 8, 1.0),
                          (47, 0, 2.5, 6, 7.5, 0.8)]),
          box([-1, 48, -4], [0, 48, 6], "plate"),                      # raised spine
          box([-2, 32, -7], [1, 34, -7], "recess")]                    # belly vent
    # Canopy head pushed out of the front of the torso, four big dark panes.
    hd = [yloft("armor", [(37, 0, 3.5, 11, 0, 1.2), (44, 0, 3.5, 11, 0, 1.2), (46, 0, 3, 9, 0, 1.0),
                          (47, 0, 2.5, 7, 0, 0.8)]),
          box([-3, 39, -11], [2, 45, -11], "recess"),
          box([-1, 39, -11], [0, 45, -11], "frame"), box([-3, 42, -11], [2, 42, -11], "frame"),
          box([-2, 46, -10], [1, 46, -10], "glow")]                    # sensor strip over the canopy
    return [part("ct", "CT", ct, pivot=(0, 38, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 42, -8))]


def left_side():
    lt = [yloft("armor", [(31, -5, 2, 6, 7, 0.8), (34, -5, 2, 8, 8, 0.8), (45, -5, 2, 8, 8, 0.8),
                          (47, -5, 1.5, 6, 7.5, 0.6)]),
          box([-7, 38, -6], [-7, 44, 5], "plate")]                     # side panel
    gun, m = tube(-5.5, 36.5, -9, -13, 2.0)
    gun += [box([-7, 35, -10], [-4, 38, -9], "gun"),                    # breech in the corner
            loft("z", [(-11, ring(-5.5, 36.5, 2.4)), (-11, ring(-5.5, 36.5, 2.4))], "trim")]
    thigh = [yloft("joint", [(24, LX, 2.5, 2.5, 2.5, 0.8), (31, LX, 2.5, 3, 3, 0.9)]),
             box([-8, 25, -2], [-8, 29, 1], "frame")]                  # thigh piston
    shin = [yloft("joint", [(21, LX, 2.2, 2.5, 2.5, 0.8), (23, LX, 2.2, 2.5, 2.5, 0.8)]),     # knee
            yloft("armor", [(5, LX, 3, 3.5, 3.5, 1.0), (19, LX, 3, 3.5, 3.5, 1.0), (20, LX, 2.5, 3, 3, 0.8)]),
            box([-7, 14, -4], [-4, 19, -4], "plate")]                  # upper shin plate
    hatch = [yloft("plate", [(7, LX, 1.5, 4.5, -3.5, 0.6), (11, LX, 1.5, 4.5, -3.5, 0.6)]),
             box([-6, 9, -5], [-5, 9, -5], "recess")]                  # round hatch
    foot = [yloft("armor", [(0, LX, 3.5, 7, 4, 1.0), (2, LX, 3.5, 6.5, 4, 1.0), (4, LX, 3, 4, 3.5, 0.8)]),
            erase([-6, 0, -7], [-5, 2, -5])]                           # split toe
    return [part("lt", "LT", lt, parent="ct", pivot=(-5, 38, 0)),
            part("lt_gun", "LT", gun, parent="lt", pivot=(-5, 36, -9)),
            part("ll", "LL", thigh, pivot=(LX, 30, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 22, 0), joint="knee"),
            part("ll_hatch", "LL", hatch, parent="ll_shin", pivot=(LX, 9, -4)),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 4, 0), joint="ankle")], m


def left_arm():
    sh = [zloft("joint", [(-2, -8, 44.5, 1, 2, 0.5), (2, -8, 44.5, 1, 2, 0.5)]),          # shoulder hub
          yloft("armor", [(43, -11, 2, 3, 3, 0.8), (48, -11, 2, 3.5, 3, 0.8)])]           # pauldron / upper arm
    fore = [yloft("armor", [(38, -12, 3, 12, 5, 1.0), (42, -12, 3, 12, 5, 1.0)])]         # long PPC pod
    for z in range(-9, 4, 2):
        fore.append(box([-16, 39, z], [-16, 41, z], "recess"))         # ribbed vents
    fore.append(box([-14, 43, -8], [-11, 43, -2], "plate"))            # hatch on top
    guns, m = tube(-12.5, 40.5, -12, -22, 1.4)
    guns += [box([-15, 39, -13], [-11, 42, -12], "gun"),              # breech set into the pod
             loft_ring(-12.5, 40.5, -15, 2.0), loft_ring(-12.5, 40.5, -19, 1.8)]
    return ([part("la", "LA", sh, parent="lt", pivot=(-8, 45, 0), joint="shoulder"),
             part("la_fore", "LA", fore, parent="la", pivot=(-11, 43, 0)),
             part("la_guns", "LA", guns, parent="la_fore", pivot=(-12.5, 40.5, -12))], m)


def loft_ring(cx, cy, z, r):
    from sculpt import loft, ring
    return loft("z", [(z, ring(cx, cy, r)), (z, ring(cx, cy, r))], "frame")


def parts(sheet):
    body = torso()
    left, lt_m = left_side()
    right = [mirrored(p) for p in left]
    la, la_m = left_arm()
    ra = [mirrored(p) for p in la]
    flip = lambda m: [-m[0], m[1], m[2]]  # noqa: E731
    return (body + left[:2] + right[:2] + la + ra + left[2:] + right[2:],
            {"LT": lt_m, "RT": flip(lt_m), "LA": la_m, "RA": flip(la_m)})
