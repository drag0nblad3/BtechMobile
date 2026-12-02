"""Highlander IIC (3), sculpted from the 3060 line art, the MWO render and the
Clan Direct Fire Star painting.

Read off the art (~43 cells tall):
  a boxy chest (24-34) with an LRM 20 grid in its right front and a cluster
  of three round pulse laser ports in its left; huge ribbed drum shoulder
  housings with round end caps; a box cockpit head on top with a wide dark
  window and two antennae; the right arm a huge long box gun (the HAG 20)
  held forward along the forearm with a fin at its rear; the left forearm
  a round Streak launcher housing with a fist below; straight legs with big
  round knee domes and forked horseshoe feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "highlander_iic_3"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/highlander_iic/Highlanderiic.jpg",
              "/mnt/project-files/voxel/references/highlander_iic/MWO_Highlander_IIC_Art.png",
              "/mnt/project-files/voxel/references/highlander_iic/Clan_Direct_Fire_Star_-_Highlander_IIC.jpg"]
SIGNATURE = ("boxy chest with an LRM grid and laser cluster, huge ribbed drum shoulders, box head with two antennae, "
             "huge long box gun right arm, round launcher left forearm with a fist, round knee domes, horseshoe feet")
FEATURES = [
    "boxy chest",
    "LRM 20 grid in the right chest front, three round pulse laser ports in the left",
    "huge ribbed drum shoulder housings with round end caps",
    "box cockpit head with a wide dark window and two antennae",
    "right arm a huge long box gun held forward along the forearm, fin at its rear",
    "left forearm a round Streak launcher housing with a fist below",
    "straight legs with big round knee domes",
    "forked horseshoe feet",
]
PROPORTIONS = {"legs": 0.47}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]

LX = -5


def body():
    ct = [yloft("armor", [(17, 0, 3, 3.4, 3.4, 0.8), (21, 0, 3.2, 3.6, 3.6, 0.9)]),                  # pelvis
          yloft("frame", [(21, 0, 2.6, 3, 3, 0.6), (24, 0, 2.6, 3, 3, 0.6)]),                      # waist
          yloft("armor", [(24, 0, 3.2, 4.2, 3.8, 0.9), (30, 0, 3.4, 4.6, 4, 1.0), (34, 0, 3.2, 4.2, 3.8, 0.9)]),
          xdrum(-6, 6, 19, 0, 1.8, "joint"),
          box([-1, 17, -4], [0, 22, -4], "plate")]                                                 # pelvis plate
    hd = [box([-3, 34, -4], [2, 38, 1], "armor"), box([-2, 36, -5], [1, 37, -5], "glow")]       # cockpit, window
    for x in (-3, 2):
        hd.append(box([x, 39, 0], [x, 44, 0], "frame"))                      # antennae
    lt = [yloft("armor", [(24, -5.6, 2.4, 4.2, 3.8, 0.9), (34, -5.8, 2.4, 4.4, 3.8, 0.9)])]
    g = [box([-8, 26, -6], [-4, 31, -4], "plate")]
    for x, y in [(-7, 30), (-5, 30), (-6, 27)]:
        g.append(erase([x, y, -6], [x, y, -5]))                              # medium pulse lasers
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 36, -1.5)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 29, 0)),
            part("lt_gun", "LT", g, parent="lt", pivot=(-6, 28.5, -5))], [-5.5, 28.5, -6.0]


def lrm():
    g, m = tube_box(3, 26, -6, 2, 2, 3)                                      # LRM 20
    return part("rt_gun", "RT", g, parent="rt", pivot=(5.5, 28.5, -4.5)), m


def leg():
    thigh = [yloft("armor", [(13, LX, 2.6, 3, 3, 0.8), (20, LX, 2.8, 3.4, 3.2, 0.9)])]
    shin = [yloft("armor", [(3, LX, 2.4, 3, 2.8, 0.7), (13, LX, 2.6, 3.2, 3, 0.8)]),
            ball(LX, 12, -2, 3.4, "plate")]                                                     # knee dome
    foot = [yloft("armor", [(0, LX, 3, 6, 3.4, 0.8), (3, LX, 2.4, 3.6, 2.8, 0.6)]),
            erase([-6, 0, -7], [-5, 2, -5])]                                                      # horseshoe fork
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-14, -8, 31, -0.5, 4.4, "armor"), xdrum(-15, -14, 31, -0.5, 2.6, "joint")]           # drum shoulder
    for x in (-13, -11, -9):
        sh.append(box([x, 27, -5], [x, 35, -5], "recess"))                   # drum ribs
    upper = [yloft("frame", [(24, -11, 1.5, 1.7, 1.7, 0.3), (29, -11, 1.7, 1.9, 1.9, 0.4)])]
    fore = [zloft("armor", [(-5, -11, 22.5, 2.2, 2.2, 0.6), (2, -11, 22.5, 2.4, 2.4, 0.7)])]
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11, 28, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11, 24, 0))]


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    rg, rm = lrm()
    la = arm()
    ra = [mirrored(p) for p in la]
    la[2]["shapes"] = la[2]["shapes"] + [box([-12, 19, -7], [-10, 21, -5], "joint")]          # fist
    sg = [zloft("armor", [(-4, -13.5, 23.5, 1.6, 1.8, 0.6), (1, -13.5, 23.5, 1.6, 1.8, 0.6)])]   # launcher housing
    t, lm = tube_box(-15, 22, -5, 1, 1, 2)                                   # Streak SRM 6
    la.append(part("la_guns", "LA", sg + t, parent="la_fore", pivot=(-13.5, 23.5, -2)))
    hg = [box([9, 20, -13], [13, 24, 2], "armor"), box([10, 25, -1], [12, 26, 4], "plate")]    # HAG 20, fin
    t, hm = tube(11, 22, -12, -17, 1.3)
    ra.append(part("ra_guns", "RA", hg + t, parent="ra_fore", pivot=(10.5, 22, -5)))
    ll = leg()
    return (bd + [rg] + la + ra + ll + [mirrored(p) for p in ll],
            {"LT": tm, "RT": rm, "LA": lm, "RA": hm})
