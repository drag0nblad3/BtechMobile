"""Naginata NG-C3A, sculpted from the newer PLOG art (Tyler's pick).

Read off the art (feet to wing tips ~1000 px ~ 52 cells, 19 px per cell):
  y 0-4 boxy feet with sloped toes, 5-18 thick square shin pillars (each about
  as wide as a third of the chest), 19-29 short thighs with tall kneeplates,
  a round hip drum (24-29) under a decorated waist band (30-33), a blocky
  chest (33-44) with an LRM box on each side of the chest beside a small
  sunk head (41-46), big square pauldrons, flat wing panels behind the
  shoulders up to 52. Left arm: ER PPC forearm with a square muzzle; right
  arm: a hand, with a small LRM box along the outside of the forearm.
"""
from sculpt import box, disc, erase, loft, mirrored, part, ring  # noqa: F401
from biped import rrect

UNIT = "naginata_ngc3a"
VOXEL_SIZE = 0.052
LEGS = "plantigrade"
SUBDIVIDE = 2  # coarse grid is already fine (~50 cells tall)
REFERENCES = ["/mnt/project-files/voxel/references/naginata/naginata_plog_new.jpg"]
SIGNATURE = ("blocky assault with thick square shin pillars, a round hip drum, LRM boxes on the chest "
             "beside a small sunk head, flat wings behind square pauldrons, ER PPC left arm, right hand")
FEATURES = [
    "thick square shin pillars and boxy feet with sloped toes",
    "short thighs with tall kneeplates beside a round hip drum",
    "decorated waist band between the hip drum and the chest",
    "an LRM box on each side of the chest, beside the head",
    "small sunk dome head with two eye windows",
    "big square pauldrons with flat wing panels rising behind them",
    "left forearm: ER PPC with a square muzzle, elbow bent",
    "right arm: a fist, with a small LRM box along the outside of the forearm",
]
PROPORTIONS = {"legs": 0.55}
ASSEMBLIES = ["hd", "lt_rack", "rt_rack", "lt_fin", "rt_fin", "la_guns", "ra_guns",
              "ll_kneeplate", "rl_kneeplate"]

LX = -6.5  # leg centre


def yloft(mat, secs):
    """secs: (y, cx, hw, front, rear, chamfer) -> y-loft of chamfered outlines."""
    return loft("y", [(y, rrect(hw, f, r, c, cx)) for y, cx, hw, f, r, c in secs], mat)


def zloft(mat, secs):
    """secs: (z, cx, cy, hw, hh, chamfer) -> z-loft (outline in x, y)."""
    return loft("z", [(z, [(u, v + cy) for u, v in rrect(hw, hh, hh, c, cx)]) for z, cx, cy, hw, hh, c in secs], mat)


def lrm_box(x0, y0, z_face, cols, rows, depth, mat="armor"):
    """Launcher box with cols x rows open tubes on its front face; returns
    (shapes, muzzle). Tubes are one cell, with one-cell walls between."""
    w, h = 2 * cols + 1, 2 * rows + 1
    shapes = [box([x0, y0, z_face], [x0 + w - 1, y0 + h - 1, z_face + depth - 1], mat),
              box([x0, y0 + h - 1, z_face], [x0 + w - 1, y0 + h - 1, z_face], "plate")]
    for c in range(cols):
        for r in range(rows):
            x, y = x0 + 1 + 2 * c, y0 + 1 + 2 * r
            shapes.append(erase([x, y, z_face], [x, y, z_face]))
    return shapes, [x0 + 1.5 + 2 * (cols // 2), y0 + 1.5 + 2 * (rows // 2), float(z_face)]  # middle tube


def torso():
    ct = [loft("y", [(23, disc(0, -1.5, 3.4)), (24, disc(0, -1.5, 3.8))], "frame"),   # drum mouth
          loft("y", [(25, disc(0, -1.5, 4.0)), (29, disc(0, -1.5, 4.0))], "armor"),       # hip drum
          box([-1, 26, -6], [0, 27, -6], "recess"),                                      # badge
          loft("y", [(30, disc(0, -0.3, 5.0, 4.6)), (33, disc(0, -0.3, 5.0, 4.6))], "trim"),  # waist band
          yloft("armor", [(34, 0, 3, 5, 4, 1.0), (42, 0, 3, 5.5, 4, 1.0)]),               # centre chest
          box([-1, 35, -6], [0, 41, -6], "plate")]                                       # slat column
    for y in range(35, 42, 2):
        ct.append(erase([-1, y, -6], [0, y, -6]))
    hd = [loft("y", [(43, disc(0, -1, 2.8, 3.2)), (46, disc(0, -1, 2.8, 3.2)), (47, disc(0, -1, 2.2, 2.6)),
                     (48, disc(0, -1, 1.4, 1.7))], "armor"),
          box([-2, 45, -5], [-2, 46, -5], "glow"), box([1, 45, -5], [1, 46, -5], "glow"),
          box([-1, 45, -5], [0, 45, -5], "recess")]
    return [part("ct", "CT", ct, pivot=(0, 30, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 44, -1))]


def left_side():
    lt = [yloft("armor", [(34, -5, 2, 5, 4, 0.8), (42, -5, 2, 5, 4, 0.8), (43, -5, 1.6, 4, 3.5, 0.6)])]
    rack, rack_m = lrm_box(-8, 35, -9, 3, 3, 3)
    rack += [box([-8, 41, -9], [-2, 41, -9], "plate"), erase([-8, 41, -9], [-2, 41, -9]),  # face tilts up
             box([-7, 36, -6], [-4, 40, -6], "frame")]                 # mount into the chest
    fin = [box([-7, 38, 4], [-5, 41, 5], "armor"),                     # root on the back
           box([-7, 38, 6], [-7, 50, 13], "plate")]                    # flat wing panel
    for k in range(4):                                                 # top edge sweeps up to the rear
        fin.append(box([-7, 51 + k // 2, 8 + 2 * k], [-7, 51 + k // 2, 13], "plate"))
    thigh = [yloft("joint", [(19, -7, 3, 3.5, 3.5, 1.0), (29, -7, 3, 3.5, 3.5, 1.0)])]
    plate = [box([-9, 20, -5], [-5, 28, -4], "armor"), box([-8, 21, -6], [-6, 27, -6], "plate")]
    shin = [yloft("armor", [(5, LX, 4.5, 4.5, 4.5, 1.2), (17, LX, 4.5, 4.5, 4.5, 1.2),
                            (18, LX, 4, 4, 4, 1.0)]),
            box([-10, 6, -5], [-4, 17, -5], "plate"),                  # front armour slab
            box([-10, 11, -5], [-4, 11, -5], "recess"),                # mid-shin ridge line
            box([-12, 6, 0], [-12, 17, 0], "recess"), box([-1, 6, 0], [-1, 17, 0], "recess")]  # calf grooves
    foot = [yloft("armor", [(0, LX, 5, 9, 5, 1.2), (2, LX, 5, 8.5, 5, 1.2), (4, LX, 4.6, 6, 4.6, 1.0)]),
            box([-10, 1, -9], [-4, 1, -9], "recess")]                  # toe tread
    return [part("lt", "LT", lt, parent="ct", pivot=(-5, 38, 0)),
            part("lt_rack", "LT", rack, parent="lt", pivot=(-5, 38, -6)),
            part("lt_fin", "LT", fin, parent="lt", pivot=(-6, 40, 5)),
            part("ll", "LL", thigh, pivot=(LX, 28, 0), joint="hip"),
            part("ll_kneeplate", "LL", plate, parent="ll", pivot=(LX, 24, -4)),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 18, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 4, 0), joint="ankle")], rack_m


def pauldron(cx):
    s = 1 if cx > 0 else -1
    out = [yloft("armor", [(33, cx, 3.5, 5, 4.5, 1.4), (43, cx, 3.5, 5.5, 4.5, 1.4), (45, cx, 2.8, 4.5, 4, 1.2)])]
    xo = int(cx + s * 3.5) - (1 if s > 0 else 0)  # outer face column
    for y in range(35, 43, 2):
        out.append(box([xo, y, -3], [xo, y, 3], "recess"))           # ribbed side
    return out


def left_arm():
    sh = pauldron(-10.5) + [yloft("joint", [(27, -10.5, 2.5, 2.5, 2.5, 0.8), (32, -10.5, 2.5, 2.5, 2.5, 0.8)])]
    fore = [zloft("armor", [(-9, -10.5, 24.5, 2.5, 2.5, 0.8), (2, -10.5, 27, 2.5, 2.5, 0.8)])]
    guns = [zloft("armor", [(-16, -10.5, 22.5, 3, 3, 0.4), (-10, -10.5, 23.5, 3, 3, 0.4)]),  # square PPC housing
            box([-13, 20, -16], [-9, 20, -16], "plate"),
            box([-12, 21, -17], [-10, 23, -17], "gun"),                # muzzle frame
            erase([-12, 21, -17], [-10, 22, -15])]                     # square bore
    return ([part("la", "LA", sh, parent="lt", pivot=(-10.5, 40, 0), joint="shoulder"),
             part("la_fore", "LA", fore, parent="la", pivot=(-10.5, 28, 0)),
             part("la_guns", "LA", guns, parent="la_fore", pivot=(-10.5, 23, -10))],
            {"LA": [-10.5, 22.0, -17.0]})


def right_arm():
    sh = pauldron(10.5) + [yloft("joint", [(27, 10.5, 2.5, 2.5, 2.5, 0.8), (32, 10.5, 2.5, 2.5, 2.5, 0.8)])]
    fore = [zloft("armor", [(-8, 10.5, 24.5, 2.5, 2.5, 0.8), (2, 10.5, 27, 2.5, 2.5, 0.8)]),
            box([8, 20, -12], [12, 25, -9], "joint"),                  # fist
            erase([8, 20, -12], [8, 20, -12]), erase([12, 20, -12], [12, 20, -12]),
            box([9, 22, -13], [11, 22, -13], "frame"), box([9, 24, -13], [11, 24, -13], "frame")]  # knuckles
    guns, m = lrm_box(13, 23, -9, 2, 2, 6)                             # small LRM along the outside
    return ([part("ra", "RA", sh, parent="rt", pivot=(10.5, 40, 0), joint="shoulder"),
             part("ra_fore", "RA", fore, parent="ra", pivot=(10.5, 28, 0)),
             part("ra_guns", "RA", guns, parent="ra_fore", pivot=(15, 25, -6))],
            {"RA": m})


def parts(sheet):
    body = torso()
    left, rack_m = left_side()
    right = [mirrored(p) for p in left]
    la, la_m = left_arm()
    ra, ra_m = right_arm()
    rm = [-rack_m[0], rack_m[1], rack_m[2]]
    return body + left[:3] + right[:3] + la + ra + left[3:] + right[3:], {"LT": rack_m, "RT": rm, **la_m, **ra_m}
