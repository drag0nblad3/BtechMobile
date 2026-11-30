"""Grim Reaper GRM-R-PR29, sculpted from the TRO and 3055 Upgrade line art
and the painted render.

Read off the art (~40 cells tall):
  a tall rounded egg torso (23-36) split down the middle by a raised ridge
  with an antenna on top; the cockpit two round eye ports high on the
  ridge; tall rounded side torsos with a long grille vent in each front and
  the LRM 20 hatch on the right top; an ER large laser forearm on the
  right, the SRM 6 block with its six tubes over the left forearm beside
  the pulse laser; legs with faceted shins and wide pointed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "grim_reaper_grmrpr29"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/grim_reaper/3055u_Grim_Reaper.jpg",
              "/mnt/project-files/voxel/references/grim_reaper/GRM-R-PR-Grim_Reaper.png",
              "/mnt/project-files/voxel/references/grim_reaper/GRM-R-PR62A_Grim_Reaper_Avitue.jpg"]
SIGNATURE = ("tall rounded egg torso split by a central ridge with two eye ports and an antenna, grille vents in "
             "the side torsos, an ER large laser forearm and a six-tube SRM block forearm")
FEATURES = [
    "tall rounded egg torso split down the middle by a raised ridge",
    "cockpit two round eye ports high on the ridge, antenna on top",
    "tall rounded side torsos with a long grille vent in each front",
    "LRM 20 hatch on the right top",
    "ER large laser forearm on the right",
    "SRM 6 block with six tubes over the left forearm, pulse laser beside it",
    "faceted shins on wide pointed feet",
]
PROPORTIONS = {"legs": 0.48}
ASSEMBLIES = ["hd", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def body():
    ct = [yloft("armor", [(17, 0, 2.6, 3, 3, 0.8), (21, 0, 3, 3.4, 3.4, 1.0)]),                    # pelvis
          yloft("armor", [(21, 0, 2.6, 3.6, 3.4, 1.2), (27, 0, 3.2, 4.6, 4.2, 1.8), (33, 0, 3.2, 4.6, 4.2, 1.8),
                          (37, 0, 2.2, 3.4, 3.2, 1.2)]),
          xdrum(-6, 6, 19, 0, 1.6, "joint")]
    hd = [yloft("armor", [(23, 0, 1.2, 5.6, 0, 0.4), (32, 0, 1.6, 5.8, 0, 0.6), (37, 0, 1.4, 4.4, 0, 0.5)]),
          box([-1, 37, 0], [-1, 42, 0], "frame")]                                                 # antenna
    for x in (-2, 1):
        hd.append(box([x, 33, -6], [x, 34, -6], "glow"))                     # eye ports
    side = [(23, 4.6, 2.2, 3.8, 3.6, 1.2), (30, 5.4, 2.8, 4.4, 4.2, 1.8), (36, 4.8, 2.4, 3.6, 3.4, 1.4)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    for y in range(26, 33, 2):
        lt.append(box([-6, y, -5], [-4, y, -5], "recess"))                   # grille vent
    g, m = tube_box(2, 34, -3, 3, 1, 4)                                       # LRM 20 hatch
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 33, -4)),
            part("lt", "LT", lt, parent="ct", pivot=(-5, 29, 0)),
            part("rt_gun", "RT", g, parent="rt", pivot=(5.5, 35.5, -1))], m


def leg():
    thigh = [yloft("armor", [(13, LX, 2.2, 2.8, 2.6, 0.7), (19, LX, 2.6, 3.2, 3, 0.9)])]
    shin = [yloft("armor", [(3, LX, 2.4, 3.2, 2.6, 1.0), (9, LX, 2.6, 3.6, 3, 1.2), (13, LX, 2.2, 2.8, 2.6, 0.8)])]
    foot = [yloft("armor", [(0, LX, 3, 6.5, 3.4, 1.0), (2, LX, 2.4, 4.4, 2.8, 0.8)])]
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-11.5, -7.5, 33, 0, 2.4, "joint")]
    upper = [yloft("armor", [(26, -12, 1.5, 1.8, 1.8, 0.4), (33, -12, 1.7, 2, 2, 0.5)])]
    fore = [zloft("armor", [(-5, -12, 24.5, 1.9, 2.1, 0.6), (2, -12, 24.5, 2.1, 2.3, 0.7)])]
    fore.append(box([-13, 21, -6], [-11, 22, -5], "joint"))                  # hand
    g, m = tube_box(-15, 24, -8, 3, 2, 5)                                     # SRM 6
    pl, _ = tube(-11, 21, -4, -8, 1.12)                                      # medium pulse laser
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 33, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-12, 32, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-12, 26, 0)),
            part("la_guns", "LA", g + pl, parent="la_fore", pivot=(-12, 25, -7))], m, fore


def erll():
    g, m = tube(11, 23.5, -4, -15, 1.3)                                      # ER large laser
    g.insert(1, loft("z", [(-10, ring(11, 23.5, 2)), (-6, ring(11, 23.5, 2))], "frame"))
    return part("ra_guns", "RA", g, parent="ra_fore", pivot=(11, 23.5, -6)), m


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    la, lm, fore = arm()
    ra = [mirrored(p) for p in la[:3]]
    rg, rm = erll()
    ll = leg()
    return bd + la + ra + [rg] + ll + [mirrored(p) for p in ll], {"RT": tm, "LA": lm, "RA": rm}
