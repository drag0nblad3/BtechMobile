"""Gallowglas GAL-1GLS, sculpted from the 3058 line art and a painted miniature.

Read off the art (~40 cells tall):
  a tall upright knight: a round helmet (35-39) with a dark visor and two
  antennae behind; a tapered chest (24-34) with a belted waist; broad
  angular pauldrons that rise above the shoulders; the right side torso
  holds the two large lasers, the right forearm is a long ER PPC rifle held
  down and forward, the left forearm carries twin pulse lasers over a fist;
  long legs with knee plates, flared shins and long pointed feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "gallowglas_gal1gls"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/gallowglas/GAL-Gallowglas.png",
              "/mnt/project-files/voxel/references/gallowglas/Gal_1gls_command_lance_wd_savage_coyote_cso.jpg"]
SIGNATURE = ("tall upright knight with a round antenna helmet, broad angular pauldrons, a long ER PPC rifle "
             "forearm on the right, twin pulse lasers over a left fist, flared shins on pointed feet")
FEATURES = [
    "round helmet with a dark visor and two antennae",
    "tapered chest over a belted waist",
    "broad angular pauldrons rising above the shoulders",
    "two large lasers in the right side torso front",
    "right forearm a long ER PPC rifle",
    "left forearm twin pulse lasers over a fist",
    "long legs with knee plates, flared shins and long pointed feet",
]
PROPORTIONS = {"legs": 0.5}
ASSEMBLIES = ["hd", "rt_gun", "la_guns", "ra_guns"]

LX = -3.5


def body():
    ct = [yloft("armor", [(18, 0, 2.4, 2.6, 2.6, 0.8), (22, 0, 2.6, 3, 3, 0.9)]),                   # pelvis
          yloft("frame", [(22, 0, 2.2, 2.4, 2.4, 0.6), (24, 0, 2.2, 2.4, 2.4, 0.6)]),             # belted waist
          yloft("armor", [(24, 0, 2.6, 3.2, 3, 1.0), (30, 0, 3.4, 4, 3.6, 1.3), (34, 0, 3, 3.4, 3.2, 1.0)]),
          xdrum(-5, 5, 20, 0, 1.4, "joint")]
    for x in (-1, 0):
        ct.append(box([x, 25, -4], [x, 32, -4], "plate"))                    # chest ridge
    hd = [loft("y", [(34, disc(-0.5, -1, 2.8)), (37, disc(-0.5, -1, 3.1)), (39, disc(-0.5, -1, 2.3))], "armor"),
          box([-2, 37, -4], [1, 37, -4], "glow")]
    for x in (-2, 1):
        hd.append(box([x, 39, 1], [x, 43, 1], "frame"))                      # antennae
    side = [(25, 4, 1.6, 2.8, 2.8, 0.8), (31, 4.4, 1.9, 3.4, 3.2, 1.1), (34, 4.2, 1.8, 3, 3, 1.0)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    g = [box([3, 27, -4], [6, 31, -3], "plate")]
    for y in (28, 30):
        g.append(erase([5, y, -4], [5, y, -4]))                              # large laser ports
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 35, -0.5)),
            part("lt", "LT", lt, parent="ct", pivot=(-4.5, 29, 0)),
            part("rt_gun", "RT", g, parent="rt", pivot=(4.5, 29, -3.5))], [5.5, 29.5, -4.0]


def pauldron(cx, s):
    out = [yloft("armor", [(30, cx, 2, 2.6, 2.6, 0.6), (34, cx, 2, 2.6, 2.6, 0.6)])]
    for k in range(2):
        x0 = int(cx - s * (2 + k))
        out.append(box([min(x0, x0 + s * 2), 34 + k, -2], [max(x0, x0 + s * 2), 34 + k, 2], "armor"))  # raised outer edge
    return out


def leg():
    thigh = [yloft("armor", [(13, LX, 1.6, 2, 2, 0.5), (20, LX, 2, 2.4, 2.4, 0.6)])]
    shin = [yloft("armor", [(3, LX, 2, 2.6, 2.4, 0.6), (8, LX, 1.6, 2, 2, 0.5), (13, LX, 1.6, 2.2, 2.2, 0.5)]),
            box([-5, 11, -3], [-3, 14, -3], "plate")]                                            # knee plate
    foot = [yloft("armor", [(0, LX, 2, 6, 2.6, 0.6), (2, LX, 1.6, 3.6, 2.2, 0.4)])]
    return [part("ll", "LL", thigh, pivot=(LX, 20, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arms():
    la = [part("la", "LA", pauldron(-8.5, 1), parent="lt", pivot=(-7, 32, 0), joint="shoulder"),
          part("la_upper", "LA", [yloft("frame", [(23, -9.5, 1.2, 1.4, 1.4, 0.3), (30, -9.5, 1.3, 1.5, 1.5, 0.3)])],
               parent="la", pivot=(-9.5, 30, 0))]
    fore = [zloft("armor", [(-4, -9.5, 21.5, 1.5, 1.7, 0.5), (2, -9.5, 21.5, 1.7, 1.9, 0.6)])]
    for x in (-11, -10, -9):
        fore.append(box([x, 18, -4], [x, 19, -3], "joint"))                  # fist
    g, lm = tube(-10.5, 23.5, -3, -7, 1.12)                                   # medium pulse lasers
    g2, _ = tube(-8.5, 23.5, -3, -7, 1.12)
    g += g2
    la += [part("la_fore", "LA", fore, parent="la_upper", pivot=(-9.5, 23, 0)),
           part("la_guns", "LA", g, parent="la_fore", pivot=(-9.5, 23.5, -5))]
    ra = [mirrored(p) for p in la[:2]]
    ra.append(mirrored(part("la_fore", "LA", fore[:1], parent="la_upper", pivot=(-9.5, 23, 0))))
    rg, rm = tube(9, 20, -4, -15, 1.3)                                       # ER PPC rifle
    rg.insert(1, loft("z", [(-8, ring(9, 20, 1.9)), (-5, ring(9, 20, 1.9))], "frame"))
    ra.append(part("ra_guns", "RA", rg, parent="ra_fore", pivot=(9, 20, -5)))
    return la + ra, lm, rm


def parts(sheet):
    bd, tm = body()
    bd.insert(3, mirrored(bd[2]))
    ar, lm, rm = arms()
    ll = leg()
    return bd + ar + ll + [mirrored(p) for p in ll], {"RT": tm, "LA": lm, "RA": rm}
