"""Gravedigger GDR-1C, sculpted from the Dark Age line art and the
MechWarrior: Dark Age figure.

Read off the art (~38 cells tall):
  a wide boxy torso (23-33) with ribbed side plates; the cockpit a small
  helmet in the top centre with a blue visor and two horn crests behind it;
  the LRM 15 a big block of ports in the right front; a rotary AC/5 cluster
  on the right forearm and a long large laser barrel on the left, both held
  forward from big shoulder blocks; legs with X-braced plates on the
  thighs and shins and short block feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "gravedigger_gdr1c"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/gravedigger/Gravedigger.jpg",
              "/mnt/project-files/voxel/references/gravedigger/MWDA-SOL012-Gravedigger-Iceberg.jpg"]
SIGNATURE = ("wide boxy torso with a big LRM port block in the right front, small horned helmet on top, rotary "
             "AC forearm and long large laser arm, X-braced leg plates")
FEATURES = [
    "wide boxy torso with ribbed side plates",
    "small helmet in the top centre with a visor and two horn crests",
    "big block of LRM 15 ports in the right front",
    "rotary AC/5 cluster on the right forearm",
    "long large laser barrel on the left forearm",
    "big shoulder blocks",
    "X-braced plates on thighs and shins, short block feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "rt_gun", "la_guns", "ra_guns"]

LX = -4.5


def xbrace(x, y0, y1, z):
    """Square plate on the front face with an X cut into it."""
    out = [box([x - 2, y0, z], [x + 2, y1, z], "plate")]
    n = y1 - y0
    for k in range(n + 1):
        for dx in sorted({round(k * 4 / n), 4 - round(k * 4 / n)}):
            out.append(box([x - 2 + dx, y0 + k, z], [x - 2 + dx, y0 + k, z], "recess"))
    return out


def body():
    ct = [yloft("armor", [(18, 0, 2.6, 3, 3, 0.8), (22, 0, 3, 3.4, 3.4, 1.0)]),                    # pelvis
          yloft("armor", [(22, 0, 3.2, 3.6, 3.4, 0.8), (27, 0, 3.6, 4.4, 4, 1.0), (33, 0, 3.4, 4.2, 3.8, 1.0)]),
          xdrum(-6, 6, 20, 0, 1.6, "joint")]
    hd = [ball(-0.5, 34, -1.5, 2.2, "armor"), box([-2, 34, -4], [1, 34, -4], "glow")]
    for x in (-2, 1):
        for k in range(3):
            hd.append(box([x, 35 + k, k], [x, 35 + k, k], "frame"))          # horn crests
    lt = [yloft("armor", [(23, -5.5, 2.4, 4, 3.6, 0.8), (32, -5.8, 2.6, 4.4, 3.8, 0.9)])]
    for y in (25, 27, 29, 31):
        lt.append(box([-9, y, -2], [-9, y, 2], "recess"))                    # side ribs
    g, m = tube_box(2, 24, -6, 3, 2, 3)                                       # LRM 15
    return [part("ct", "CT", ct, pivot=(0, 27, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(-0.5, 34, -1.5)),
            part("lt", "LT", lt, parent="ct", pivot=(-5.5, 28, 0)),
            part("rt_gun", "RT", g, parent="rt", pivot=(5.5, 26.5, -5))], m


def leg():
    thigh = [yloft("armor", [(13, LX, 2.4, 2.8, 2.6, 0.7), (20, LX, 2.6, 3.2, 3, 0.8)])]
    thigh += xbrace(-5, 15, 19, -4)
    shin = [yloft("armor", [(3, LX, 2.2, 2.8, 2.6, 0.6), (13, LX, 2.4, 3, 2.8, 0.7)])]
    shin += xbrace(-5, 6, 11, -4)
    foot = [yloft("armor", [(0, LX, 2.8, 4.8, 3.2, 0.7), (2, LX, 2.4, 3.6, 2.6, 0.5)])]
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [yloft("armor", [(29, -11, 2.2, 3, 3, 0.6), (35, -11, 2.2, 3, 3, 0.6)])]                # shoulder block
    upper = [yloft("frame", [(25, -11, 1.3, 1.5, 1.5, 0.3), (30, -11, 1.5, 1.7, 1.7, 0.4)])]
    fore = [zloft("armor", [(-5, -11, 24, 2, 2.2, 0.6), (2, -11, 24, 2.2, 2.4, 0.7)])]
    g, m = tube(-11, 24, -5, -15, 1.12)                                      # large laser
    g.insert(1, loft("z", [(-8, ring(-11, 24, 1.7)), (-6, ring(-11, 24, 1.7))], "frame"))
    return [part("la", "LA", sh, parent="lt", pivot=(-10, 32, 0), joint="shoulder"),
            part("la_upper", "LA", upper, parent="la", pivot=(-11, 29, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11, 25, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11, 24, -6))], m, fore


def rac():
    g = [loft("z", [(-11, ring(10, 24, 1.9)), (-5, ring(10, 24, 1.9))], "gun"),
         loft("z", [(-8, ring(10, 24, 2.4)), (-7, ring(10, 24, 2.4))], "frame")]
    for x, y in [(9, 24), (10, 23), (11, 24), (10, 25)]:
        g.append(erase([x, y, -11], [x, y, -11]))                            # rotary barrels
    return part("ra_guns", "RA", g, parent="ra_fore", pivot=(10, 24, -6)), [10.5, 24.5, -11.0]


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    la, lm, fore = arm()
    ra = [mirrored(p) for p in la[:3]]
    rg, rm = rac()
    ll = leg()
    return bd + la + ra + [rg] + ll + [mirrored(p) for p in ll], {"RT": tm, "LA": lm, "RA": rm}
