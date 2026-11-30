"""Griffin IIC 9, sculpted from the Clan line art and the Clan Cavalry Star
miniature.

Read off the art (~40 cells tall):
  a blocky torso (23-34); the cockpit a raised dark canopy in the top
  centre with two swept fins behind it; a round laser port in the middle of
  the chest; a launcher box low on each side of the chest (here each
  carries a Thunderbolt 5 tube); a slotted panel above each launcher; broad
  flat angular shoulder pads; boxy segmented arms with fists; very thick
  blocky legs with big knee plates and heavy feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "griffin_iic_9"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/griffin_iic/Griffin_IIC_RGilClan_v14.png",
              "/mnt/project-files/voxel/references/griffin_iic/Clan_Cavalry_Star_-_Griffin_IIC.jpg"]
SIGNATURE = ("blocky torso with a raised dark canopy and swept fins, a round chest laser port, launcher boxes "
             "low on the chest sides, broad flat shoulder pads, very thick blocky legs")
FEATURES = [
    "blocky torso",
    "raised dark canopy in the top centre with two swept fins",
    "round laser port in the middle of the chest",
    "launcher box low on each side of the chest (Thunderbolt 5 tubes)",
    "slotted panel above each launcher",
    "broad flat angular shoulder pads",
    "boxy segmented arms with fists",
    "very thick blocky legs with big knee plates and heavy feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "ct_gun", "lt_gun", "rt_gun"]

LX = -4


def body():
    ct = [yloft("armor", [(18, 0, 2.6, 3, 3, 0.8), (22, 0, 3, 3.4, 3.4, 1.0)]),                    # pelvis
          yloft("armor", [(22, 0, 2.6, 3.6, 3.4, 0.8), (28, 0, 3, 4.4, 3.8, 1.0), (34, 0, 2.8, 4, 3.6, 0.9)]),
          xdrum(-6, 6, 20, 0, 1.6, "joint")]
    g, cm = tube(0, 28, -3, -6, 1.6)                                         # X-pulse port
    g.insert(1, loft("z", [(-5, ring(0, 28, 2.2)), (-4, ring(0, 28, 2.2))], "frame"))
    hd = [yloft("armor", [(31, 0, 2, 4.6, 0, 0.6), (35, 0, 2, 4.2, 0, 0.6), (37, 0, 1.4, 3, 0, 0.4)]),
          box([-1, 32, -5], [0, 36, -5], "glow")]
    for x in (-2, 1):
        for k in range(4):
            hd.append(box([x, 35 + k, k], [x, 35 + k, k + 1], "frame"))      # swept fins
    lt = [yloft("armor", [(23, -4.8, 1.8, 4, 3.6, 0.8), (33, -5, 2.1, 4.4, 3.8, 0.9)])]
    for y in (29, 30):
        lt.append(box([-7, y, -5], [-4, y, -5], "recess"))                   # slotted panel
    lg, lm = tube(-5.5, 24.5, -3, -9, 1.6)                                   # Thunderbolt 5
    lg.insert(0, box([-8, 22, -6], [-3, 27, -3], "armor"))                   # launcher box
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("ct_gun", "CT", g, parent="ct", pivot=(0, 28, -4)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 34, -2)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 28, 0)),
            part("lt_gun", "LT", lg, parent="lt", pivot=(-5.5, 24.5, -5))], cm, lm


def leg():
    thigh = [yloft("armor", [(13, LX, 2.6, 3.2, 3, 0.8), (20, LX, 2.8, 3.6, 3.2, 0.9)])]
    shin = [yloft("armor", [(3, LX, 2.6, 3.2, 3, 0.8), (9, LX, 2.8, 3.6, 3.2, 0.9), (13, LX, 2.6, 3.2, 3, 0.8)]),
            box([-7, 10, -4], [-2, 14, -4], "plate")]                                            # knee plate
    foot = [yloft("armor", [(0, LX, 3, 5, 3.4, 0.8), (3, LX, 2.6, 3.8, 3, 0.6)])]
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [yloft("armor", [(31, -11.5, 2.2, 3.4, 3.4, 0.6), (35, -12, 2.8, 4, 4, 0.8)]),         # shoulder pad
          xdrum(-10, -7, 31, 0, 1.6, "joint")]
    upper = [yloft("armor", [(25, -12.5, 1.3, 1.6, 1.6, 0.4), (31, -12.5, 1.5, 1.8, 1.8, 0.5)])]
    fore = [yloft("armor", [(18, -12.5, 2, 2.4, 2.2, 0.6), (25, -12.5, 2.2, 2.6, 2.4, 0.7)])]
    fore.append(box([-14, 15, -2], [-11, 17, 1], "joint"))                  # fist
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 31, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-12.5, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-12.5, 25, 0))]


def parts(sheet):
    bd, cm, lm = body()
    bd += [mirrored(p) for p in bd[3:]]
    la = arm()
    ll = leg()
    return (bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll],
            {"CT": cm, "LT": lm, "RT": [-lm[0], lm[1], lm[2]]})
