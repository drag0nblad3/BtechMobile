"""War Dog WR-DG-02FC, sculpted from the TRO line art Tyler sent.

Read off the art (900 px tall ~ 46 cells, 20 px per cell):
  y 0-4 round tread feet, 5-18 bell shins, 19-23 knee blocks, 23-34 angular
  thigh housings that rise straight into the shoulder blocks (34-42), fins on
  top to 46. The torso is a small round pod hung between the two columns:
  bottom ring at 28, helmet canopy 34-42 with a visor and an antenna.
  Arms mount outside the columns at shoulder height.
"""
from sculpt import ball, box, circle, disc, erase, loft, mirrored, part, ring  # noqa: F401
from biped import rrect

UNIT = "war_dog_wrdg02fc"
VOXEL_SIZE = 0.05  # 46 cells tall: keeps the old world height
LEGS = "plantigrade"
SUBDIVIDE = 2  # coarse grid is already fine (~50 cells tall)
REFERENCES = ["/mnt/project-files/voxel/references/war_dog/war_dog_tyler.jpg"]
SIGNATURE = ("legs rise as angular columns into the shoulder blocks, a small round cockpit pod "
             "hangs between them, arms mount outside: sphere on the left shoulder, long Gauss right arm")
FEATURES = [
    "leg housings rise to the shoulders, between the torso pod and the arms",
    "small round torso pod with a ring at the bottom, hung between the columns",
    "helmet canopy with a visor band and a tall antenna",
    "tapered fin on top of each shoulder block",
    "big sphere on the left shoulder, arm bent with the laser along the outside",
    "right arm: blocky housing and a long stepped Gauss barrel with a muzzle brake",
    "bell-shaped shins over round tread feet, kneepads",
]
PROPORTIONS = {"legs": 0.70}  # hip (column top) / height, off the art
ASSEMBLIES = ["hd", "la_dome", "la_guns", "ra_guns", "lt_barrel", "lt_fin", "rt_fin",
              "ll_kneepad", "rl_kneepad"]

LX = -8  # leg / column centre (continuous x)


def yloft(mat, secs):
    """secs: (y, cx, hw, front, rear, chamfer) -> y-loft of chamfered outlines."""
    return loft("y", [(y, rrect(hw, f, r, c, cx)) for y, cx, hw, f, r, c in secs], mat)


def zloft(mat, secs):
    """secs: (z, cx, cy, hw, hh, chamfer) -> z-loft (outline in x, y)."""
    return loft("z", [(z, [(u, v + cy) for u, v in rrect(hw, hh, hh, c, cx)]) for z, cx, cy, hw, hh, c in secs], mat)


def torso():
    ct = [yloft("frame", [(27, 0, 3.5, 4, 3, 1.5), (28, 0, 4.5, 5, 4, 2.0)]),   # bottom ring
          yloft("armor", [(29, 0, 4, 4.5, 3.5, 2.0), (31, 0, 4, 5, 4, 2.0), (34, 0, 3.6, 4.5, 4, 1.8)]),
          box([-2, 29, -5], [1, 31, -5], "recess"),                           # chin vents
          erase([-1, 30, -5], [0, 30, -5]),
          box([-6, 31, 0], [5, 33, 2], "frame")]                            # yoke under both blocks
    hd = [yloft("armor", [(34, 0, 4, 6, 3, 2.0), (37, 0, 4.4, 7, 3.5, 2.6),
                          (40, 0, 4, 6.5, 4, 2.4), (42, 0, 3, 5, 4, 2.0), (43, 0, 1.8, 3, 3, 1.2)]),
          box([-4, 34, -3], [3, 34, 1], "frame"),                             # collar ring
          box([-3, 35, -8], [2, 41, -7], "recess"),                           # big round visor
          erase([-3, 35, -8], [-3, 35, -7]), erase([2, 35, -8], [2, 35, -7]),
          erase([-3, 41, -8], [-3, 41, -7]), erase([2, 41, -8], [2, 41, -7]),
          box([-2, 37, -8], [1, 37, -8], "glow"), box([-2, 39, -8], [1, 39, -8], "glow"),
          box([-1, 42, -5], [0, 44, 3], "plate"),                             # crest running back
          box([-2, 39, 3], [1, 42, 5], "plate"),                              # rear hump
          box([-3, 43, 1], [-3, 50, 1], "frame")]                             # antenna
    return ([part("ct", "CT", ct, pivot=(0, 30, 0)),
             part("hd", "HD", hd, parent="ct", pivot=(0, 35, -2))])


def left_side():
    blk = [yloft("armor", [(34, -8, 4, 5, 4, 1.5), (39, -8, 4, 5.5, 4.5, 1.5), (41, -8, 3, 4, 3.5, 1.5),
                           (42, -8, 2, 2.5, 2.5, 1.0)]),
           box([-12, 37, -5], [-10, 37, -5], "recess"),                       # window slot
           box([-5, 33, -5], [-5, 39, -2], "recess"),                         # vent strip by the head
           erase([-5, 34, -5], [-5, 34, -2]), erase([-5, 36, -5], [-5, 36, -2]), erase([-5, 38, -5], [-5, 38, -2])]
    fin = [box([-9, 42, -1], [-8, 42, 3], "armor"), box([-9, 43, 0], [-8, 43, 3], "plate"),
           box([-9, 44, 1], [-8, 44, 3], "plate"), box([-9, 45, 2], [-8, 46, 3], "plate")]
    gun = [box([-8, 35, -6], [-7, 36, -6], "gun"), erase([-8, 35, -6], [-8, 35, -6])]
    thigh = [yloft("armor", [(23, LX, 3.2, 4, 3.5, 1.6), (26, LX, 4, 5, 4, 2.0),
                             (31, LX, 4, 5, 4, 2.0), (33, LX, 3.8, 4.5, 4, 1.8)]),
             box([-10, 27, -5], [-9, 29, -5], "recess"),                      # panel window
             box([-7, 24, -4], [-6, 30, -4], "plate")]                        # front facet
    shin = [yloft("joint", [(19, LX, 2, 2.5, 2.5, 1.0), (22, LX, 2, 2.5, 2.5, 1.0)]),   # knee block
            loft("y", [(5, disc(LX, 0, 5.0)), (8, disc(LX, 0, 4.8)), (12, disc(LX, 0, 4.0)),
                       (16, disc(LX, -0.3, 3.3)), (18, disc(LX, -0.3, 3.0))], "armor"),
            box([-13, 5, -1], [-3, 5, 0], "recess"),                        # hem line
            box([-3, 7, 1], [-3, 8, 2], "frame"), box([-14, 7, 1], [-14, 8, 2], "frame")]  # piston bolts
    pad = [box([-9, 14, -4], [-8, 20, -3], "plate"), box([-9, 18, -5], [-8, 20, -5], "plate")]
    foot = [loft("y", [(0, disc(LX, -0.5, 5.6, 6.0)), (1, disc(LX, -0.5, 5.6, 6.0))], "frame"),  # tread
            loft("y", [(2, disc(LX, -0.5, 5.4, 5.8)), (4, disc(LX, -0.3, 5.0, 5.2))], "armor")]
    for z in range(-5, 5, 2):
        foot.append(erase([-14, 0, z], [-14, 0, z]))                         # tread notches
    return [part("lt", "LT", blk, parent="ct", pivot=(-8, 36, 0)),
            part("lt_fin", "LT", fin, parent="lt", pivot=(-8, 42, 1)),
            part("lt_barrel", "LT", gun, parent="lt", pivot=(-7, 36, -6)),
            part("ll", "LL", thigh, pivot=(LX, 32, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 21, 0), joint="knee"),
            part("ll_kneepad", "LL", pad, parent="ll_shin", pivot=(LX, 17, -4)),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 3, 0), joint="ankle")]


def left_arm():
    sh = [box([-14, 35, -2], [-13, 38, 1], "joint"),                         # socket into the block
          box([-15, 33, -2], [-13, 36, 1], "joint"),                          # neck down from the socket
          yloft("joint", [(30, -17, 2.5, 2.5, 2.5, 1.0), (31, -17, 3, 3, 3, 1.2)]),  # ring under the sphere
          yloft("armor", [(23, -17, 2.6, 2.6, 2.6, 1.0), (29, -17, 3, 3, 3, 1.2)]),  # upper arm
          box([-20, 25, -1], [-20, 27, 0], "recess")]
    dome = [ball(-17.5, 37, 0, 5.4)]
    fore = [zloft("armor", [(-9, -17, 21.5, 2.6, 2.6, 1.0), (2, -17, 21.5, 3, 3, 1.2)]),
            box([-18, 18, -13], [-15, 23, -10], "joint"),                     # fist
            box([-20, 20, -5], [-20, 22, -2], "recess")]
    guns = [box([-23, 20, -7], [-21, 23, 0], "gun"), box([-23, 20, -14], [-22, 21, -8], "gun"),
            box([-23, 19, -11], [-21, 22, -11], "trim"),                      # barrel ring
            erase([-23, 20, -14], [-22, 21, -14])]
    return ([part("la", "LA", sh, parent="lt", pivot=(-13, 37, 0), joint="shoulder"),
             part("la_dome", "LA", dome, parent="la", pivot=(-17, 37, 0)),
             part("la_fore", "LA", fore, parent="la", pivot=(-17, 23, 0)),
             part("la_guns", "LA", guns, parent="la_fore", pivot=(-22, 21, -5))],
            {"LA": [-22.0, 21.0, -14.0]})


def right_arm():
    sh = [yloft("armor", [(33, 14, 2.5, 3, 3, 1.0), (40, 14, 3, 3.5, 3.5, 1.3), (42, 14, 2, 2.5, 2.5, 1.0)]),  # pauldron
          box([12, 35, -2], [12, 38, 1], "joint"),                            # into the block
          yloft("joint", [(29, 14.5, 2, 2, 2, 0.8), (32, 14.5, 2, 2, 2, 0.8)])]
    fore = [zloft("armor", [(-9, 15, 26.5, 3.5, 3, 1.4), (3, 15, 29, 3.5, 3.5, 1.4)]),
            box([11, 28, -6], [11, 30, -2], "recess")]
    guns = [loft("z", [(-15, ring(15, 25, 2.6)), (-10, ring(15, 26, 2.6))], "gun"),     # sleeve
            loft("z", [(-13, ring(15, 25.3, 3.0)), (-12, ring(15, 25.5, 3.0))], "trim"),  # sleeve band
            loft("z", [(-25, ring(15, 22.5, 1.5)), (-16, ring(15, 24.5, 2.0))], "gun"),  # tapering barrel
            loft("z", [(-28, ring(15, 22, 2.2)), (-26, ring(15, 22.2, 2.2))], "trim"),  # muzzle brake
            erase([14, 21, -28], [15, 22, -26]),
            box([14, 22, -10], [14, 23, -4], "gun"), erase([14, 22, -10], [14, 22, -10])]  # pulse laser
    return ([part("ra", "RA", sh, parent="rt", pivot=(13, 37, 0), joint="shoulder"),
             part("ra_fore", "RA", fore, parent="ra", pivot=(15, 30, 0)),
             part("ra_guns", "RA", guns, parent="ra_fore", pivot=(15, 28, -10))],
            {"RA": [[15.0, 22.0, -28.0], [14.5, 22.5, -10.0]]})


def parts(sheet):
    body = torso()
    left = left_side()
    right = [mirrored(p) for p in left]
    la, la_m = left_arm()
    ra, ra_m = right_arm()
    order = body + left[:3] + right[:3] + la + ra + [left[3], *left[4:]] + [right[3], *right[4:]]
    muzzles = {"LT": [-6.5, 36.5, -7.0], **la_m, **ra_m}
    return order, muzzles
