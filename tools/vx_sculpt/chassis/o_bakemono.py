"""O-Bakemono OBK-M10, sculpted from its TRO line art.

Read off the art (~870 px ~ 46 cells, 19 px per cell):
  a wide hood-shaped torso (27-37) with a slanted dark canopy wedge on its
  front and a round duct on its roof, two medium laser ports low on the
  front; an Arrow IV launcher pod on each side of the torso instead of arms,
  each a rounded dome nose with four slots in a vertical row and a ribbed box
  behind; the torso sits on a huge ribbed waist drum (16-27); short thick
  legs with round hip discs, knee pistons and wide toed feet.
"""
import math

from sculpt import box, disc, erase, loft, mirrored, part, ring, tube, xdrum, yloft  # noqa: F401

UNIT = "o_bakemono_obkm10"
VOXEL_SIZE = 0.052
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/o_bakemono/OBakemono.jpg"]
SIGNATURE = ("armless artillery 'Mech: wide hood torso with a slanted canopy on a huge ribbed waist drum, "
             "dome-nosed Arrow IV pods on both sides, short thick legs")
FEATURES = [
    "wide hood-shaped torso with a slanted dark canopy wedge on the front",
    "round duct on the torso roof",
    "two medium laser ports low on the torso front",
    "no arms: an Arrow IV pod on each side, dome nose with four slots in a row",
    "ribbed box behind each launcher dome",
    "huge ribbed waist drum under the torso",
    "short thick legs with round hip discs and wide toed feet",
]
PROPORTIONS = {"legs": 0.36}
ASSEMBLIES = ["hd", "ct_duct", "la_guns", "ra_guns", "ll_disc", "rl_disc"]

LX = -6


def hood(mat="armor"):
    secs = [(27, 6.5, 7.5), (29, 8.5, 9.5), (34, 8.5, 10), (36, 7, 8.5), (37, 5, 6)]  # long lozenge
    return loft("y", [(y, disc(0, -2.5, rx, rz)) for y, rx, rz in secs], mat)


def body(sheet):
    drum = []
    for y in range(16, 28):
        t = abs(y + 0.5 - 21.5) / 6.5
        r = 7.0 * (1 - 0.25 * t * t)
        drum.append((y, disc(0, 0, r, r * 0.85)))
    ct = [loft("y", drum, "armor"), hood()]
    for y in (18, 21, 24):
        ct.append(loft("y", [(y, disc(0, 0, 7.2, 6.2)), (y, disc(0, 0, 7.2, 6.2))], "frame"))  # drum ribs
    lasers = []
    m = []
    for cx in (-3.5, 2.5):
        g, mz = tube(cx, 28.5, -11, -13, 0.9)
        lasers += g
        m.append(mz)
    ct += lasers + [erase([-3, 36, -12], [2, 37, -10])]               # sliver ahead of the canopy
    hd = [yloft("armor", [(29, 0, 3.5, 13, -6, 1.0), (33, 0, 3.5, 13, -6, 1.0), (36, 0, 2.5, 10, -6, 0.8)]),
          box([-3, 31, -13], [2, 33, -13], "recess"), box([-2, 34, -12], [1, 35, -11], "recess"),
          box([-1, 32, -13], [0, 32, -13], "glow")]
    duct = [loft("y", [(37, disc(0, 2.5, 2.2)), (39, disc(0, 2.5, 2.2))], "plate"),
            erase([-1, 38, 2], [0, 39, 3])]
    return [part("ct", "CT", ct, pivot=(0, 24, 0)),
            part("hd", "HD", hd, parent="ct", pivot=(0, 32, -10)),
            part("ct_duct", "CT", duct, parent="ct", pivot=(0, 37, 2))], m


def sides():
    lt = [hood(), erase([-5, 20, -12], [12, 45, 12])]                  # left lobe of the hood
    return [part("lt", "LT", lt, parent="ct", pivot=(-6, 32, 0))]


def pod():
    sh = [xdrum(-11, -8, 32, 0, 2.5, "joint")]                         # mount into the hood side
    secs = [(-8, 1.2, 2.0), (-7, 2.5, 4.0), (-5, 3.3, 5.2), (-2, 3.5, 5.5), (5, 3.5, 5.5)]
    guns = [loft("z", [(z, ring(-14.5, 32, rx, ry)) for z, rx, ry in secs], "armor")]
    for y in (28, 30, 32, 34):
        guns += [box([-15, y, -7], [-14, y, -6], "recess"), erase([-15, y, -7], [-15, y, -6])]
    for z in range(-1, 6, 2):
        guns.append(box([-18, 29, z], [-18, 35, z], "frame"))          # ribbed box behind
    return ([part("la", "LA", sh, parent="lt", pivot=(-9, 32, 0), joint="shoulder"),
             part("la_guns", "LA", guns, parent="la", pivot=(-14, 32, 0))],
            [-14.5, 32.5, -7.0])


def left_leg():
    disc_ = [xdrum(-11, -8, 15, 0, 3.0, "plate"), box([-11, 14, -1], [-11, 16, 1], "recess")]
    thigh = [yloft("joint", [(9, LX, 2.5, 3, 3, 1.0), (15, LX, 3, 3.5, 3, 1.0)])]
    shin = [yloft("armor", [(2, LX, 3.2, 4, 3.5, 1.2), (8, LX, 3, 3.5, 3.5, 1.0)]),
            box([-7, 4, 4], [-6, 8, 4], "frame")]                      # knee piston
    foot = [yloft("armor", [(0, LX, 4, 7, 4.5, 1.2), (1, LX, 3.8, 6.5, 4.5, 1.0)]),
            erase([-7, 0, -7], [-7, 1, -5]), erase([-4, 0, -7], [-4, 1, -5])]
    return [part("ll", "LL", thigh, pivot=(LX, 15, 0), joint="hip"),
            part("ll_disc", "LL", disc_, parent="ll", pivot=(-9, 15, 0)),
            part("ll_shin", "LL", shin, parent="ll", pivot=(LX, 9, 0), joint="knee"),
            part("ll_foot", "LL", foot, parent="ll_shin", pivot=(LX, 2, 0), joint="ankle")]


def parts(sheet):
    b, ct_m = body(sheet)
    lt = sides()
    rt = [mirrored(p) for p in lt]
    la, la_m = pod()
    ra = [mirrored(p) for p in la]
    ll = left_leg()
    rl = [mirrored(p) for p in ll]
    return (b + lt + rt + la + ra + ll + rl,
            {"CT": ct_m, "LA": la_m, "RA": [-la_m[0], la_m[1], la_m[2]]})
