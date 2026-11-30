"""Patriot PKM-2C, sculpted from the PLOG line art.

Read off the art (~440 px ~ 48 cells, 9 px per cell):
  a framed bubble canopy (34-43) on top of a boxy torso (17-35) with a mesh
  grille on its front; two antenna masts rising from the right of the back;
  short stocky legs (hip 17, knee 9) with clawed feet. The left arm is a
  huge launcher: a shoulder box with two big round hatches on top, and a
  massive forearm box with a cluster of four Arrow IV tubes on its front.
  The right forearm carries the Heavy PPC: a thick barrel with coil rings.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, yloft, zloft  # noqa: F401

UNIT = "patriot_pkm2c"
VOXEL_SIZE = 0.052
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/patriot/Patriot.PNG"]
SIGNATURE = ("stocky heavy with a framed bubble canopy: huge Arrow IV launcher arm with a hatch box on the "
             "shoulder, Heavy PPC right arm, antenna masts on the back")
FEATURES = [
    "framed bubble canopy on top of a boxy torso",
    "mesh grille on the torso front",
    "two antenna masts rising from the right of the back",
    "left shoulder box with two big round hatches on top",
    "massive left forearm box with four Arrow IV tubes on its front",
    "right forearm: Heavy PPC, thick barrel with coil rings",
    "short stocky legs with clawed feet",
]
PROPORTIONS = {"legs": 0.36}
ASSEMBLIES = ["hd", "rt_mast", "la_pad", "la_guns", "ra_guns"]

LX = -4.5


def torso():
    ct = [yloft("armor", [(17, 0, 3, 4, 4, 1.0), (20, 0, 3, 5.5, 5, 1.0), (33, 0, 3, 5.5, 5, 1.0),
                          (35, 0, 2.5, 4, 4.5, 0.8)]),
          box([-2, 26, -6], [1, 30, -6], "recess")]                    # mesh grille
    for x in (-2, 0):
        for y in (26, 28, 30):
            ct.append(box([x, y, -6], [x, y, -6], "frame"))
    hd = [ball(0, 38.5, -2.5, 4.6), box([-3, 35, -3], [2, 35, 1], "frame")]
    for x in (-2, 1):
        hd.append(box([x, 37, -7], [x, 41, -7], "frame"))              # canopy frame ribs
    hd += [box([-1, 37, -7], [0, 40, -7], "glow"), box([-1, 43, -4], [0, 43, 0], "frame")]
    return [part("ct", "CT", ct, pivot=(0, 26, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 37, -1))]


def side_and_leg():
    lt = [yloft("armor", [(18, -5, 2.5, 4, 4, 0.8), (21, -5, 2.5, 5, 5, 0.8), (33, -5, 2.5, 5, 5, 0.8),
                          (35, -5, 2, 4, 4.5, 0.6)]),
          box([-8, 24, -5], [-8, 30, 3], "plate")]
    thigh = [yloft("joint", [(9, LX, 2.2, 2.8, 2.8, 0.8), (17, LX, 2.5, 3, 3, 0.9)])]
    shin = [yloft("armor", [(3, LX, 3, 3.8, 3.5, 1.0), (10, LX, 3, 4, 3.5, 1.0)]),
            box([-6, 6, -5], [-4, 9, -5], "plate")]
    foot = [yloft("armor", [(0, LX, 3.5, 6, 4.5, 1.0), (2, LX, 3.2, 5, 4, 0.8)]),
            erase([-6, 0, -6], [-6, 1, -4]), erase([-4, 0, -6], [-4, 1, -4]),
            box([-6, 0, 4], [-4, 0, 5], "joint")]                      # claws, heel spur
    return [part("lt", "LT", lt, parent="ct", pivot=(-5, 26, 0)),
            part("ll", "LL", thigh, pivot=(LX, 16, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 9, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def masts():
    return [part("rt_mast", "RT", [box([5, 33, 3], [6, 35, 5], "frame"), box([5, 36, 4], [5, 46, 4], "frame"),
                                   box([6, 36, 5], [6, 44, 5], "frame")], parent="rt", pivot=(5, 34, 4))]


def left_arm():
    sh = [box([-12, 29, -2], [-8, 33, 2], "joint")]
    pad = [yloft("armor", [(31, -13.5, 4.5, 5, 5, 1.2), (45, -13.5, 4.5, 5, 5, 1.2), (46, -13.5, 4, 4.5, 4.5, 1.0)]),
           box([-18, 36, -6], [-10, 38, -6], "plate")]                  # front band
    for cx in (-16, -11):
        pad += [loft("y", [(47, disc(cx, -1, 2.2)), (47, disc(cx, -1, 2.2))], "plate"),
                box([cx - 1, 47, -1], [cx, 47, -1], "recess")]         # big round hatches
    fore = [yloft("armor", [(25, -13.5, 3, 3.5, 3.5, 1.0), (31, -13.5, 3, 3.5, 3.5, 1.0)])]  # upper arm block
    guns = [yloft("armor", [(10, -14, 5.5, 13, 5, 1.6), (27, -14, 5.5, 13, 5, 1.6)]),         # huge launcher box
            box([-20, 12, -9], [-20, 25, 3], "recess"), box([-19, 27, -10], [-9, 27, 4], "plate")]
    m = None
    for cx, cy in ((-16, 14), (-12, 14), (-16, 19), (-12, 19), (-14, 23.5)):
        cx2, cy2 = int(cx), int(cy)
        guns += [box([cx2 - 2, cy2 - 2, -14], [cx2 + 1, cy2 + 1, -13], "plate"),
                 erase([cx2 - 1, cy2 - 1, -14], [cx2, cy2, -11])]     # Arrow IV tube mouths
        m = m or [float(cx2), float(cy2), -14.0]
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 31, 0), joint="shoulder"),
            part("la_pad", "LA", pad, parent="la", pivot=(-13.5, 38, 0)),
            part("la_fore", "LA", fore, parent="la", pivot=(-13.5, 28, 0)),
            part("la_guns", "LA", guns, parent="la_fore", pivot=(-14, 26, -3))], m


def right_arm():
    sh = [box([8, 30, -2], [9, 33, 1], "joint"),
          yloft("armor", [(29, 11, 2.5, 3, 3, 1.0), (35, 11, 3, 3.5, 3.5, 1.2)])]
    fore = [yloft("armor", [(21, 11, 2.5, 7, 3, 0.9), (26, 11, 2.5, 7, 3, 0.9)])]
    guns, m = tube(11.5, 23.5, -7, -16, 1.8)
    for z in (-10, -13):
        guns.append(loft("z", [(z, ring(11.5, 23.5, 2.6)), (z, ring(11.5, 23.5, 2.6))], "frame"))
    guns.append(loft("z", [(-16, ring(11.5, 23.5, 2.4)), (-16, ring(11.5, 23.5, 2.4))], "gun"))
    guns.append(erase([11, 23, -16], [11, 23, -15]))
    return [part("ra", "RA", sh, parent="rt", pivot=(9, 31, 0), joint="shoulder"),
            part("ra_fore", "RA", fore, parent="ra", pivot=(11, 27, 0)),
            part("ra_guns", "RA", guns, parent="ra_fore", pivot=(11.5, 23.5, -7))], m


def parts(sheet):
    body = torso()
    left = side_and_leg()
    right = [mirrored(p) for p in left]
    la, la_m = left_arm()
    ra, ra_m = right_arm()
    return (body + [left[0], right[0]] + masts() + la + ra + left[1:] + right[1:],
            {"LA": la_m, "RA": ra_m})
