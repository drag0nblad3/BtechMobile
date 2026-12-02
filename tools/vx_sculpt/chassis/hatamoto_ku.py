"""Hatamoto-Ku HTM-27W, on the Hatamoto body sculpted in hatamoto_hi.py
from the Hatamoto-Chi line art and the XTRO Hatamoto-Ku plate.

Read off the Ku plate: the same samurai body and PPC forearms; an AC/5
barrel jutting from the right side of the chest, the left chest plain.
"""
from sculpt import loft, ring, tube  # noqa: F401
from chassis.hatamoto_hi import build

UNIT = "hatamoto_ku_htm27w"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hatamoto_hi/Hatamoto-Ku_HTM-27W2_XTRORepv2.jpg",
              "/mnt/project-files/voxel/references/hatamoto_hi/3050U_Hatamoto-Chi.jpg"]
SIGNATURE = ("samurai: kabuto helmet with a V crest, tall sode shoulder plates, a skirt of hanging plates, "
             "PPC forearms, an autocannon barrel from the right chest")
FEATURES = [
    "kabuto helmet with a V crest over a dark face slot",
    "AC/5 barrel jutting from the right side of the chest",
    "tall rectangular sode shoulder plates rising above the shoulders",
    "belted waist with a skirt of hanging plates",
    "fat forearms each wrapped round a PPC barrel, a hand under the right",
    "straight legs with round knee discs and block feet",
]
PROPORTIONS = {"legs": 0.47}
ASSEMBLIES = ["hd", "rt_gun", "la_guns", "ra_guns"]


def ac5():
    g, m = tube(-5, 31, -3, -9, 1.3)                                         # AC/5 (mirrored to the right)
    g.insert(1, loft("z", [(-6, ring(-5, 31, 1.9)), (-5, ring(-5, 31, 1.9))], "frame"))
    return g, m


def parts(sheet):
    return build(ac5, rt_only=True)
