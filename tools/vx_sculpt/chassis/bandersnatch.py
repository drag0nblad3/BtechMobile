"""Bandersnatch BNDR-01A, sculpted from the 3055 and 3055 Upgrade line art.

Read off the art (~42 cells tall):
  a compact torso (22-34) with a narrow raised cockpit hump running front to
  back on top, its window at the front; each side torso an angled block with
  a column of five LRM tubes down its front edge; a big swept fin rising up
  and out from each shoulder; a round drum under the pelvis; long arms into
  boxy gun forearms held forward, the LB-X bore on top of the front face and
  two laser ports under it, vents down the side; thin angled thighs into big
  banded bell shins; four-pointed star feet.
"""
from sculpt import ball, box, disc, erase, loft, mirrored, part, ring, tube, tube_box, xdrum, yloft, zloft  # noqa: F401

UNIT = "bandersnatch_bndr01a"
VOXEL_SIZE = 0.056
SUBDIVIDE = 3
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/bandersnatch/3055u_Bandersnatch.jpg",
              "/mnt/project-files/voxel/references/bandersnatch/3055_Bandersnatch.jpg"]
SIGNATURE = ("compact torso with a raised cockpit hump between LRM tube columns, big swept fins on the shoulders, "
             "boxy LB-X gun forearms, bell shins on star feet")
FEATURES = [
    "compact torso, a narrow raised cockpit hump running front to back on top",
    "column of five LRM tubes down the front edge of each side torso",
    "big swept fin rising up and out from each shoulder",
    "round drum under the pelvis",
    "boxy gun forearms held forward: LB-X bore on top, two laser ports under it, side vents",
    "thin angled thighs into big banded bell shins",
    "four-pointed star feet",
]
PROPORTIONS = {"legs": 0.48}
ASSEMBLIES = ["hd", "lt_rack", "rt_rack", "la_fin", "ra_fin", "la_guns", "ra_guns"]

LX = -5.5


def body():
    ct = [yloft("armor", [(18, 0, 3, 3, 3, 1.0), (22, 0, 3.5, 3.5, 3.5, 1.0)]),                # pelvis
          loft("y", [(16, disc(0, 0, 2.6)), (18, disc(0, 0, 3.4))], "frame"),                # drum
          yloft("armor", [(22, 0, 3, 3.5, 3.5, 1.0), (24, 0, 3.5, 4.5, 4, 1.0), (33, 0, 3.5, 4.5, 4.5, 1.0),
                          (34, 0, 3, 4, 4, 0.8)]),
          xdrum(-7, 7, 19, 0, 1.6, "joint")]
    hd = [yloft("armor", [(30, 0, 1.8, 5.5, 4.5, 0.6), (36, 0, 1.8, 5.5, 4.5, 0.6), (37, 0, 1.3, 4.5, 3.5, 0.4)]),
          box([-2, 34, -6], [1, 35, -6], "glow")]
    side = [(23, 5.5, 2.4, 4, 3.5, 0.8), (33, 6, 2.8, 5, 4, 1.0), (34, 5.6, 2.4, 4, 3.5, 0.7)]
    lt = [yloft("armor", [(y, -cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    rt = [yloft("armor", [(y, cx, hw, f, r, c) for y, cx, hw, f, r, c in side])]
    lrack, lm = tube_box(-6, 23, -6, 1, 5, 3, "frame")
    rrack, rm = tube_box(3, 23, -6, 1, 5, 3, "frame")
    return [part("ct", "CT", ct, pivot=(0, 28, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 34, -2)),
            part("lt", "LT", lt, parent="ct", pivot=(-6, 29, 0)),
            part("rt", "RT", rt, parent="ct", pivot=(6, 29, 0)),
            part("lt_rack", "LT", lrack, parent="lt", pivot=(-5, 28, -5)),
            part("rt_rack", "RT", rrack, parent="rt", pivot=(4, 28, -5))], {"LT": lm, "RT": rm}


def leg():
    thigh = [yloft("armor", [(13, LX, 1.8, 2.2, 2.2, 0.6), (19, LX, 2.2, 2.6, 2.6, 0.7)])]
    shin = [yloft("armor", [(3, LX, 3.2, 3.6, 3.6, 1.2), (8, LX, 3, 3.4, 3.4, 1.0), (13, LX, 2.4, 2.8, 2.8, 0.8)]),
            box([-7, 6, -4], [-5, 11, -4], "plate")]
    for y in (5, 9):
        shin.append(box([-7, y, -4], [-4, y, -4], "recess"))            # bands
    foot = [yloft("armor", [(0, LX, 2.4, 2.4, 2.4, 0.7), (3, LX, 2, 2, 2, 0.5)]),
            box([-7, 0, -8], [-5, 1, -2], "armor"), box([-7, 0, 2], [-5, 1, 6], "armor"),
            box([-11, 0, -1], [-8, 1, 1], "armor"), box([-3, 0, -2], [-3, 0, 0], "armor")]  # star toes
    return [part("ll", "LL", thigh, pivot=(LX, 19, 0), joint="hip"),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 13, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def arm():
    sh = [xdrum(-10, -8, 31, 0, 2, "joint")]
    fin = [box([-10, 33, -3], [-8, 33, 5], "plate")]
    for k in range(8):
        fin.append(box([-11 - k, 33 + k // 2, -3 + k // 3], [-10 - k, 34 + k // 2, 5 - k // 3], "plate"))
    upper = [yloft("armor", [(24, -11, 1.5, 1.8, 1.8, 0.5), (31, -11, 1.7, 2, 2, 0.6)])]
    fore = [zloft("armor", [(-12, -11.5, 22.5, 2.2, 3.2, 0.7), (1, -11.5, 22.5, 2.2, 3.2, 0.7)]),
            box([-14, 21, -7], [-14, 24, -2], "recess")]                # side vents
    g, m = tube(-11.5, 24.5, -10, -15, 1.6)                            # LB-X bore on top
    g.insert(1, loft("z", [(-15, ring(-11.5, 24.5, 1.9)), (-14, ring(-11.5, 24.5, 1.9))], "frame"))
    fore += [erase([-12, 21, -12], [-12, 21, -12]), erase([-12, 19, -12], [-12, 19, -12])]  # laser ports
    return [part("la", "LA", sh, parent="lt", pivot=(-9, 31, 0), joint="shoulder"),
            part("la_fin", "LA", fin, parent="la", pivot=(-12, 34, 1)),
            part("la_upper", "LA", upper, parent="la", pivot=(-11, 30, 0)),
            part("la_fore", "LA", fore, parent="la_upper", pivot=(-11, 24, 0)),
            part("la_guns", "LA", g, parent="la_fore", pivot=(-11.5, 24.5, -11))], m


def parts(sheet):
    bd, mz = body()
    la, m = arm()
    mz.update({"LA": m, "RA": [-m[0], m[1], m[2]]})
    ll = leg()
    return bd + la + [mirrored(p) for p in la] + ll + [mirrored(p) for p in ll], mz
