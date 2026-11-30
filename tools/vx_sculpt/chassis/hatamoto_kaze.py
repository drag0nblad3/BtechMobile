"""Hatamoto-Kaze HTM-27V, on the Hatamoto body sculpted in hatamoto_hi.py
from the Hatamoto-Chi line art and the GU28 variant plates.

Read off the Kaze plate: the same samurai body and PPC forearms; an LRM 5
box with its tubes in the front of each side of the chest.
"""
from sculpt import box, erase, tube_box  # noqa: F401
from chassis.hatamoto_hi import build

UNIT = "hatamoto_kaze_htm27v"
VOXEL_SIZE = 0.062
SUBDIVIDE = 2
LEGS = "plantigrade"
REFERENCES = ["/mnt/project-files/voxel/references/hatamoto_hi/Hatamoto-Kaze_HTM-27V_GU28.jpg",
              "/mnt/project-files/voxel/references/hatamoto_hi/3050U_Hatamoto-Chi.jpg"]
SIGNATURE = ("samurai: kabuto helmet with a V crest, tall sode shoulder plates, a skirt of hanging plates, "
             "PPC forearms, an LRM 5 box in each side of the chest")
FEATURES = [
    "kabuto helmet with a V crest over a dark face slot",
    "LRM 5 box with its tubes in the front of each side of the chest",
    "tall rectangular sode shoulder plates rising above the shoulders",
    "belted waist with a skirt of hanging plates",
    "fat forearms each wrapped round a PPC barrel, a hand under the right",
    "straight legs with round knee discs and block feet",
]
PROPORTIONS = {"legs": 0.47}
ASSEMBLIES = ["hd", "lt_gun", "rt_gun", "la_guns", "ra_guns"]


def lrm5():
    return tube_box(-8, 29, -6, 2, 1, 3)                                    # LRM 5


def parts(sheet):
    return build(lrm5)
