"""Hatamoto-Mizo HTM-27Y, on the Hatamoto body sculpted in hatamoto_hi.py
from the Hatamoto-Chi line art and the GU28 variant plates.

Read off the Mizo plate: the same samurai body and PPC forearms; an ER
large laser barrel from the right side of the chest, the left chest plain.
"""
from sculpt import loft, ring, tube  # noqa: F401
from chassis.hatamoto_hi import build

UNIT = "hatamoto_mizo_htm27y"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hatamoto_hi/Hatamoto-Mizo_HTM-27Y_GU28.jpg",
              "/mnt/project-files/voxel/references/hatamoto_hi/3050U_Hatamoto-Chi.jpg"]
SIGNATURE = ("samurai: kabuto helmet with a V crest, tall sode shoulder plates, a skirt of hanging plates, "
             "PPC forearms, an ER large laser barrel from the right chest")
FEATURES = [
    "kabuto helmet with a V crest over a dark face slot",
    "ER large laser barrel from the right side of the chest",
    "tall rectangular sode shoulder plates rising above the shoulders",
    "belted waist with a skirt of hanging plates",
    "fat forearms each wrapped round a PPC barrel, a hand under the right",
    "straight legs with round knee discs and block feet",
]
PROPORTIONS = {"legs": 0.47}
ASSEMBLIES = ["hd", "rt_gun", "la_guns", "ra_guns"]


def erll():
    g, m = tube(-5, 31, -3, -11, 1.12)                                       # ER large laser (mirrored right)
    g.insert(1, loft("z", [(-7, ring(-5, 31, 1.7)), (-5, ring(-5, 31, 1.7))], "frame"))
    return g, m


def parts(sheet):
    return build(erll, rt_only=True)
