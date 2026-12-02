"""Hussar HSR-300-D, sculpted from the TRO 2750 and HSR-300 line art.

Read off the art (~34 cells tall):
  an aircraft-style fuselage torso (23-31) lying level, its rounded nose
  glazed with a fighter canopy; the large laser barrel running forward along
  the top centre from a housing, two antennae at the rear; long side pods
  with finned vent grilles; thin arms hanging from struts under the pods,
  box forearms held forward with hands; tall reverse-jointed legs with long
  hocks and four-pronged star feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "hussar_hsr300d"
VOXEL_SIZE = 0.05
SUBDIVIDE = 3
LEGS = "digitigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hussar/HSR-Husar.png",
              "/mnt/project-files/voxel/references/hussar/Hussar.jpg",
              "/mnt/project-files/voxel/references/hussar/TRO_2750.jpg"]
SIGNATURE = ("level aircraft fuselage torso with a glazed fighter canopy nose, large laser barrel along the top, "
             "finned side pods, thin strut arms with box forearms, tall reverse-jointed legs, star feet")
FEATURES = [
    "aircraft-style fuselage torso lying level",
    "rounded nose glazed with a fighter canopy",
    "large laser barrel along the top centre from a housing, two antennae at the rear",
    "long side pods with finned vent grilles",
    "thin arms hanging from struts under the pods, box forearms with hands",
    "tall reverse-jointed legs with long hocks",
    "four-pronged star feet",
]
PROPORTIONS = {"legs": 0.6}
ASSEMBLIES = ["hd", "ct_laser"]

LX = -3.5


def body():
    ct = [zloft("armor", [(-10, -0.5, 26.5, 1.6, 1.4, 0.6), (-7, -0.5, 27, 3, 2.8, 1.2), (2, -0.5, 27, 3.4, 3.2, 1.4),
                          (8, -0.5, 27, 2.6, 2.4, 1.0)]),                                         # fuselage
          yloft("armor", [(19, 0, 2.2, 2.6, 2.6, 0.6), (24, 0, 2.6, 3, 3, 0.8)]),                  # keel / hips
          xdrum(-5, 5, 21, 0, 1.4, "joint")]
    for x in (-3, 2):
        ct.append(box([x, 29, 5], [x, 35, 5], "frame"))                      # antennae
    hd = [zloft("glow", [(-9, -0.5, 27.5, 1.2, 1, 0.4), (-7, -0.5, 28.5, 2.2, 1.6, 0.8), (-4, -0.5, 29, 2.4, 1.8, 0.9),
                         (-3, -0.5, 28.8, 1.8, 1.4, 0.7)])]                                       # fighter canopy
    for z in (-7, -5):
        hd.append(box([-2, 29, z], [1, 29, z], "frame"))                     # canopy bars
    lt = [zloft("armor", [(-6, -4.5, 26, 1.2, 1.4, 0.5), (-4, -4.5, 26, 1.8, 1.8, 0.7), (6, -4.5, 26, 1.8, 1.8, 0.7),
                          (8, -4.5, 26, 1.4, 1.4, 0.5)])]                                         # side pod
    for z in (-2, 0, 2):
        lt.append(box([-7, 25, z], [-7, 27, z], "recess"))                   # finned vents
    g, m = tube(-0.5, 32, 2, -13, 1.12)                                      # large laser
    g.insert(0, box([-2, 29, 0], [1, 32, 5], "armor"))                     # housing
    g.insert(1, loft("z", [(-6, ring(-0.5, 32, 1.6)), (-5, ring(-0.5, 32, 1.6))], "frame"))
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 28, -6)),
            part("ct_laser", "CT", g, parent="ct", pivot=(-0.5, 30, 2)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 26, 1))], m


def leg():
    thigh = [yloft("armor", [(15, LX, 1.4, 2, 1.8, 0.4), (21, LX, 1.6, 2.2, 2, 0.5)])]
    shin = [yloft("armor", [(9, LX, 1.5, 2.4, 2, 0.5), (15, LX, 1.8, 2.8, 2.2, 0.6)])]
    tarsus = [yloft("frame", [(2, LX, 1, 1.2, 1.2, 0.3), (9, LX, 1.2, 1.4, 1.4, 0.3)])]
    foot = [box([-4, 0, -7], [-3, 1, 4], "armor"), box([-7, 0, -1], [0, 1, 0], "armor"),
            box([-5, 1, -2], [-2, 2, 1], "armor")]                                                # star foot
    return [part("ll", "LL", thigh, pivot=(LX, 21, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 15, 0), joint="knee"),
            part("ll_tarsus", "LL", tarsus, parent="ll_shin", pivot=(LX, 9, 0), joint="hock"),
            part("ll_foot", "LL", foot, parent="ll_tarsus", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [yloft("joint", [(22, -6.5, 1.1, 1.3, 1.3, 0.3), (25, -6.5, 1.3, 1.5, 1.5, 0.3)])]
    upper = [yloft("frame", [(17, -7, 0.9, 1.1, 1.1, 0.2), (23, -7, 1, 1.2, 1.2, 0.2)])]
    fore = [box([-8, 15, -7], [-6, 17, 0], "armor"), box([-8, 14, -9], [-6, 16, -8], "joint")]  # box forearm, hand
    return [part("la", "LA", sh, parent="lt", pivot=(-6.5, 24, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-7, 22, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-7, 17, 0))]


def parts(sheet):
    bd, m = body()
    bd.append(mirrored(bd[3]))
    la = arm()
    ll = leg()
    return bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll], {"CT": m}
