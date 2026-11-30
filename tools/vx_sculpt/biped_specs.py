"""Silhouette styles for the record-sheet biped sculpts (biped.py).
Weapons come from each design's sheet; these numbers only shape the body."""
from __future__ import annotations

import copy

from vx_shapes import box, erase

BOXY = [(0, 0.78, 0.85, 0.85), (3, 0.95, 1.0, 1.0), (7, 1.0, 1.0, 1.0), (10, 0.96, 0.95, 0.95), (11, 0.86, 0.85, 0.85)]
CHESTY = [(0, 0.62, 0.6, 0.8), (3, 0.82, 0.85, 0.95), (6, 1.0, 1.08, 1.0), (9, 1.02, 1.05, 0.95), (11, 0.9, 0.9, 0.85)]
TAPER = [(0, 0.55, 0.6, 0.8), (3, 0.78, 0.9, 0.95), (6, 0.98, 1.05, 1.0), (8, 1.0, 1.0, 0.95), (10, 0.84, 0.85, 0.8)]


# Parts read off the miniature, authored on the left (-x) and mirrored.
BLOOD_ASP_EXTRAS = [
    # Ribbed vent panel on the outer face of each side torso.
    {"name": "lt_vents", "loc": "LT", "parent": "lt", "mirror": True, "pivot": [-9, 28, 0],
     "shapes": [box([-9, 26, -6], [-9, 29, 1], "frame")]
             + [box([-10, 26, z], [-10, 29, z + 1], "plate") for z in (-6, -3, 0)]},
    # Round breech cap closing the back of each Gauss sleeve.
    {"name": "lt_gauss_cap", "loc": "LT", "parent": "lt_barrel", "mirror": True, "pivot": [-6, 33, 2],
     "shapes": [box([-8, 32, 1], [-5, 35, 4], "armor"), box([-7, 31, 1], [-6, 36, 4], "armor"),
                erase([-8, 35, 3], [-5, 35, 4]), box([-7, 33, 5], [-6, 34, 5], "frame")]},
    # Backpack with two cooling louvres.
    {"name": "ct_pack", "loc": "CT", "parent": "ct", "pivot": [0, 25, 4],
     "shapes": [box([-3, 21, 3], [2, 28, 6], "armor"), erase([-3, 28, 6], [2, 28, 6]),
                box([-2, 23, 7], [1, 23, 7], "frame"), box([-2, 26, 7], [1, 26, 7], "frame")]},
]


FIRE_FALCON_EXTRAS = [
    # The "grin": a dark grill with armour teeth under the cockpit.
    {"name": "ct_grill", "loc": "CT", "parent": "ct", "pivot": [0, 21, -9],
     "shapes": [box([-3, 20, -9], [2, 22, -8], "frame")]
             + [box([x, 20, -10], [x, 22, -10], "plate") for x in (-3, -1, 0, 2)]},
    # Round armour cap on the outside of each thigh.
    {"name": "ll_thigh_cap", "loc": "LL", "parent": "ll", "mirror": True, "pivot": [-8, 18, 0],
     "shapes": [box([-9, 16, -2], [-8, 20, 1], "armor"), box([-10, 17, -1], [-10, 19, 0], "plate"),
                erase([-9, 16, -2], [-9, 16, 1]), erase([-9, 20, -2], [-9, 20, 1])]},
]


REGENT_EXTRAS = [
    # Crotch armour hanging in front of the narrow waist.
    {"name": "ct_skirt", "loc": "CT", "parent": "ct", "pivot": [0, 21, -2],
     "shapes": [box([-3, 18, -4], [2, 22, -1], "armor"), box([-2, 18, -5], [1, 21, -5], "plate"),
                erase([-3, 18, -4], [-3, 18, -1]), erase([2, 18, -4], [2, 18, -1])]},
    # Two chest plates either side of a centre seam.
    {"name": "ct_chest", "loc": "CT", "parent": "ct", "pivot": [0, 29, -6],
     "shapes": [box([-4, 26, -7], [-2, 31, -6], "plate"), box([1, 26, -7], [3, 31, -6], "plate"),
                box([-4, 25, -7], [-2, 25, -7], "trim"), box([1, 25, -7], [3, 25, -7], "trim")]},
]


FLAMBERGE_EXTRAS = [
    # Swept wing blades rising out from behind each shoulder, with a fin.
    {"name": "lt_wing", "loc": "LT", "parent": "lt", "mirror": True, "pivot": [-6, 33, 1],
     "shapes": [box([-8, 31, -1], [-5, 34, 2], "armor"), box([-6, 35, 1], [-6, 38, 2], "plate")]
             # Tyler: the wings are flat blades, one plate thick, swept back.
             + [box([-9 - 2 * k, 34, -2 + k // 2], [-7 - 2 * k, 34, 2], "plate") for k in range(7)]},
]


def _crown(top, z0, z1, r=8):
    """Radial cooling fins ringed round the back of the head (Huron Warrior):
    separate one-cell blades, tallest at the centre, outer ones further forward."""
    shapes = [box([-6, top - 1, z0], [5, top, z1], "armor")]
    for x in (-7, -5, -3, -1):
        h = round((r * r - (x + 0.5) ** 2) ** 0.5 * 0.6)
        zf = z0 - abs(x + 0.5) // 2
        for bx in (x, -x - 1):
            shapes.append(box([bx, top, zf], [bx, top + h, zf + 2], "plate"))
    return shapes


HURON_EXTRAS = [{"name": "ct_crown", "loc": "CT", "parent": "ct", "pivot": [0, 33, 1],
                 "shapes": _crown(33, 0, 3, 7)}]

NAGINATA_EXTRAS = [
    # Flat swept fin rising behind each shoulder (newer art), one plate thick.
    {"name": "lt_fin", "loc": "LT", "parent": "lt", "mirror": True, "pivot": [-6, 26, 3],
     "shapes": [box([-8, 24, 2], [-5, 27, 5], "armor")]
             + [box([-7, 28, 1], [-7, 35, 7], "plate"),       # broad flat panel, no steps
                erase([-7, 34, 1], [-7, 35, 3]), erase([-7, 35, 4], [-7, 35, 5])]},
]


def _ball(cx, y0, cz, r):
    """Rough sphere as a y-loft of rounded squares (War Dog's shoulder dome)."""
    from biped import rrect
    from vx_shapes import loft
    secs = [(y0, 0.5), (y0 + 1, 0.8), (y0 + r - 1, 1.0), (y0 + r + 1, 1.0), (y0 + 2 * r - 1, 0.8), (y0 + 2 * r, 0.45)]
    return loft("y", [(y, [(u, v + cz) for u, v in rrect(r * k, r * k, r * k, r * k * 0.7, cx)])
                      for y, k in secs], "armor")


WAR_DOG_EXTRAS = [
    # Big sphere housing on the outside of the left shoulder.
    {"name": "la_dome", "loc": "LA", "parent": "la", "pivot": [-9, 28, 0],
     "shapes": [_ball(-12.5, 27, 0, 4)]},
    # Fins standing on top of both leg housings.
    {"name": "lt_fin", "loc": "LT", "parent": "lt", "mirror": True, "pivot": [-8, 32, 0],
     "shapes": [box([-9, 31, -1], [-7, 32, 2], "armor"), box([-8, 33, 0], [-8, 36, 1], "plate"),
                box([-8, 33, 2], [-8, 34, 2], "plate")]},
]

ANVIL_EXTRAS = [
    # Horn-shaped vents rising from the top of each side torso, angled outward.
    {"name": "lt_horn", "loc": "LT", "parent": "lt", "mirror": True, "pivot": [-4, 34, 0],
     "shapes": [box([-5, 32, -1], [-3, 34, 1], "armor"), box([-5, 35, -1], [-4, 36, 0], "plate"),
                box([-6, 37, -1], [-5, 38, 0], "plate"), erase([-6, 38, -1], [-6, 38, -1])]},
]


def _cone(cx, cy, z0, z1, r):
    """Tapered nose cone along -z from a round base (Bowman's head)."""
    from biped import rrect
    from vx_shapes import loft
    secs = [(z1, 0.5), ((z0 + z1) // 2, 0.6 * r), (z0 - 1, r), (z0, r)]
    return loft("z", [(z, [(u, v + cy) for u, v in rrect(k, k, k, k * 0.6, cx)]) for z, k in secs], "armor")

BOWMAN_EXTRAS = [
    # Tyler: the head has a nose, a short cone jutting out under the visor.
    {"name": "hd_nose", "loc": "HD", "parent": "hd", "pivot": [0, 25, -7], "shapes": [_cone(-0.5, 25, -5, -13, 3.0)]},
    # Round pad on the outside of each knee.
    {"name": "ll_kneepad", "loc": "LL", "parent": "ll_shin", "mirror": True, "pivot": [-8, 11, 0],
     "shapes": [box([-9, 10, -2], [-7, 13, 1], "armor"),
                erase([-9, 10, -2], [-9, 10, -2]), erase([-9, 10, 1], [-9, 10, 1]),
                erase([-9, 13, -2], [-9, 13, -2]), erase([-9, 13, 1], [-9, 13, 1]),
                box([-10, 11, -1], [-10, 12, 0], "trim")]},
]

MEN_SHEN_EXTRAS = [
    # The painted "shark mouth": dark slot with armour teeth under the nose.
    {"name": "ct_teeth", "loc": "CT", "parent": "ct", "pivot": [0, 22, -7],
     "shapes": [box([-3, 21, -7], [2, 23, -7], "frame")]
             + [box([x, 22, -8], [x, 23, -8], "plate") for x in (-3, -1, 0, 2)]
             + [box([x, 21, -8], [x, 21, -8], "plate") for x in (-2, 1)]},
]


def biped(id_, unit, tons, **kw):
    """Defaults scale with weight class; keyword overrides are merged per key."""
    light, medium, heavy = tons <= 35, tons <= 55, tons <= 75
    vs = 0.05 if light else 0.056 if medium else 0.062 if heavy else 0.066
    st = {
        "id": id_, "unit": unit, "voxel_size": vs, "hip_y": 17,
        "torso": {"w": 9, "front": 5, "rear": 4, "profile": CHESTY, "ct_half": 4, "chamfer": 2.0},
        "head": {"style": "dome", "w": 3, "h": 4, "d": 5, "sink": 1},
        "arms": {"upper": 6, "fore": 7, "w": 2, "fore_w": 3, "pad": [4, 3, 4], "drop": 2},
        "legs": {"x": 5, "thigh": 3, "shin": 2, "foot": 5, "knee_y": 9},
        "racks": "shoulder", "signature": "",
    }
    for k, v in kw.items():
        if isinstance(v, dict) and isinstance(st.get(k), dict):
            st[k] = {**st[k], **v}
        else:
            st[k] = v
    # Record-sheet art shows long legs; stretch hip and knee heights together.
    ls = st.pop("leg_scale", 1.2)
    lg = st["legs"] = dict(st["legs"])
    st["hip_y"] = round(st["hip_y"] * ls)
    for key in ("knee_y", "hock_y"):
        if key in lg:
            lg[key] = round(lg[key] * ls)
    return copy.deepcopy(st)


SPECS = [
    biped("blood_asp", "blood_asp_prime", 90, barrels="dorsal", barrel_x="outer", barrel_raise=1, sleeve=10, barrel_len=3,
          assemblies=["lt_barrel", "rt_barrel", "la_fore", "la_guns", "ra_guns"],
          torso={"w": 9, "front": 6, "rear": 5, "profile": CHESTY, "ct_half": 4, "lean": 2},
          head={"style": "skull", "w": 3, "h": 4, "d": 5, "sink": 4, "z": -2},
          arms={"type": "pod", "pod_len": 11, "pod_h": 5, "fore_w": 3, "upper": 7, "cluster": True, "w": 2, "pad": [3, 3, 4], "drop": 1, "reach": 3, "cluster_len": 2, "cluster_mat": "plate", "round_pod": True, "cluster_n": 3},
          legs={"type": "digitigrade", "thigh": 3, "shin": 2, "foot": 7, "knee_y": 12, "hock_y": 6, "claws": True, "kneecap": True,
                "hip_gap": 3, "splay": 2, "x": 4}, leg_scale=1.25,
          # Measured off the Jaded Falconer front three-quarter photo.
          proportions={"legs": 0.5, "shin": 0.23, "forearm": 0.26},
          ct_rack={"y": 4, "z": -2}, extras=BLOOD_ASP_EXTRAS,
          signature="hunched Clan assault: Gauss rifles in sleeves over each shoulder, low snouted cockpit, "
                    "long arms ending in twin-barrel clusters"),
    biped("hellstar", "hellstar", 95, leg_scale=1.35, proportions={"legs": 0.55},  # TRO art
          torso={"w": 10, "front": 6, "rear": 5, "profile": BOXY, "lean": 2},
          head={"style": "box", "w": 3, "h": 3, "d": 5, "sink": 1, "z": -2},
          arms={"type": "pod", "pod_len": 12, "pod_h": 4, "fore_w": 3, "reach": 3, "gun_len": 5},
          legs={"x": 5, "thigh": 3, "shin": 3, "foot": 6, "kneecap": True},
          signature="broad PPC carrier: ER PPC gun-pod arms and two chest PPC barrels"),
    biped("naga", "naga", 80, hip_y=15, racks="chest",
          torso={"w": 9, "front": 6, "rear": 5, "lean": 1, "ct_half": 3,
                 "profile": [(0, 0.55, 0.7, 0.8), (4, 0.8, 0.9, 0.95), (7, 1.05, 1.0, 1.0),
                             (10, 1.3, 0.95, 0.9), (12, 1.2, 0.8, 0.75)]},
          head={"style": "wedge", "w": 2, "h": 3, "d": 6, "sink": 3},
          arms={"type": "none", "pod_h": 8, "pod_w": 5, "pod_y": 2, "pod_fwd": 2},
          legs={"x": 5, "thigh": 3, "shin": 3, "foot": 6, "knee_y": 8},
          signature="armless artillery 'Mech: cobra-hood torso flaring out over two huge Arrow IV flank launchers"),
    biped("regent", "regent_prime", 90, hip_y=18, proportions={"legs": 0.55, "shin": 0.2, "forearm": 0.27}, barrels="turret", turret={"in": 1, "y": 3}, extras=REGENT_EXTRAS,
          torso={"w": 10, "front": 6, "rear": 5, "profile": BOXY, "ct_half": 4},
          head={"style": "dome", "w": 3, "h": 3, "d": 4, "sink": 1},
          arms={"type": "pod", "pod_len": 10, "pod_h": 6, "fore_w": 3, "upper": 5, "pad": [4, 5, 5],
                "reach": 3, "side_l": {"pod_h": 4, "fore_w": 2, "pod_len": 8}},
          legs={"x": 5, "thigh": 3, "shin": 2, "foot": 6, "knee_y": 10, "kneecap": True},
          signature="tall Awesome-like block of a 'Mech: big boxy gun-pod right arm, left hand, slab torso"),
    biped("stone_rhino", "stone_rhino", 100, hip_y=13, proportions={"legs": 0.36}, barrels="dorsal", barrel_len=6,
          leg_scale=0.85,
          torso={"w": 10, "front": 7, "rear": 6, "profile": CHESTY, "ct_half": 4, "lean": 4},
          head={"style": "wedge", "w": 3, "h": 3, "d": 5, "sink": 1, "y": 1},
          arms={"type": "pod", "pod_len": 15, "pod_h": 5, "fore_w": 3, "upper": 4, "pad": [4, 3, 4], "reach": 2,
                "gun_len": 8},
          legs={"x": 6, "thigh": 4, "shin": 3, "foot": 6, "knee_y": 7, "claws": True, "kneecap": True},
          signature="hunched Behemoth on short legs: long cowled gun arms and two Gauss barrels over the shoulders"),
    biped("bowman", "bowman", 70, extras=BOWMAN_EXTRAS, assemblies=["ll_shin"], racks="pad", rack_y=-6, rack_tubes=10, rack_cols=5, rack_depth=4, leg_scale=1.15,
          proportions={"legs": 0.55},  # Tyler: not too short
          torso={"w": 8, "front": 6, "rear": 6, "round": True, "ct_half": 3,
                 "profile": [(0, 0.7, 0.75, 0.8), (3, 0.95, 1.0, 1.0), (7, 1.05, 1.1, 1.05), (10, 0.95, 1.0, 0.95), (12, 0.6, 0.65, 0.6)]},
          head={"style": "box", "w": 3, "h": 2, "d": 3, "sink": 4},
          arms={"type_r": "pod", "upper": 4, "fore": 6, "w": 2, "fore_w": 3, "drop": 4,
                "side_r": {"pod_len": 9, "pod_h": 11, "fore_w": 5, "pod_rise": 6, "upper": 4}},
          legs={"x": 5, "thigh": 4, "shin": 3, "foot": 7, "knee_y": 11},
          signature="domed missile boat: huge Arrow IV box raised on the right arm, LRM 20 box on the left shoulder, triple-laser left hand",
          variants=["bowman_4"]),
    biped("flamberge", "flamberge", 70, hip_y=18, racks="chest", rack_tubes=4, rack_depth=4, leg_scale=1.1, extras=FLAMBERGE_EXTRAS,
          proportions={"legs": 0.55},  # measured off the TRO line art
          torso={"w": 8, "front": 6, "rear": 4, "profile": TAPER, "lean": 2},
          head={"style": "wedge", "w": 2, "h": 3, "d": 6, "sink": 2},
          arms={"type": "claw", "upper": 6, "fore_w": 3, "claw_h": 8, "claw_len": 9, "reach": 2},  # Tyler: big claws
          legs={"x": 4, "thigh": 3, "shin": 2, "foot": 6, "knee_y": 10},
          signature="forward-leaning Clan omni: forward-leaning, beaked cockpit, missile racks on the shoulders"),
    biped("fire_falcon", "fire_falcon_prime", 25, hip_y=17, proportions={"legs": 0.57, "shin": 0.18},
          assemblies=["la", "ra", "la_fore", "ra_fore", "lt_rack"],
          torso={"w": 8, "front": 9, "rear": 5, "ct_half": 3, "lean": 4, "round": True, "beak": 0.3,
                 "profile": [(0, 0.5, 0.55, 0.6), (2, 0.85, 0.9, 0.9), (5, 1.0, 1.0, 1.0),
                             (9, 0.95, 0.9, 0.95), (11, 0.6, 0.6, 0.7)]},
          head={"style": "wedge", "w": 3, "h": 3, "d": 5, "sink": 8, "z": -2},
          arms={"type": "none", "pod_h": 6, "pod_w": 6, "pod_y": 3, "pod_fwd": 4, "pod_len": 9,
                "round": True, "cluster": True, "cluster_l": False, "cluster_mat": "armor"}, racks="flank", extras=FIRE_FALCON_EXTRAS,
          legs={"type": "digitigrade", "x": 4, "thigh": 3, "shin": 2, "foot": 6, "knee_y": 12, "hock_y": 7,
                "claws": True, "kneecap": True},
          signature="egg-bodied Clan scout leaning forward on long bird legs: grinning cockpit low on the nose, "
                    "big multi-barrel pods high on each flank"),
    biped("fafnir", "fafnir_fnr5", 100, hip_y=14, barrels="turret", turret={"in": 4, "y": 7, "len": 7, "r": 2},
          torso={"w": 11, "front": 7, "rear": 6, "profile": BOXY, "ct_half": 4},
          head={"style": "box", "w": 3, "h": 3, "d": 4, "sink": 2},
          # Tyler: no arms, just weapon mounts: round laser pods on the shoulder flanks.
          arms={"type": "none", "pod_h": 5, "pod_w": 4, "pod_y": 1, "pod_fwd": 1, "pod_len": 8, "round": True},
          legs={"x": 6, "thigh": 4, "shin": 3, "foot": 7, "knee_y": 8},
          signature="squat armless assault: two heavy Gauss rifles in the chest and laser mounts on the flanks"),
    biped("grand_crusader", "grand_crusader_grnd01", 80, stacks={"h": 7}, leg_scale=1.0,
          proportions={"legs": 0.4},  # TRO art: barrel body on short legs
          torso={"w": 10, "front": 7, "rear": 5, "profile": CHESTY, "ct_half": 4, "round": True},
          head={"style": "dome", "w": 3, "h": 3, "d": 5, "antenna": True},
          arms={"type": "pod", "pod_len": 10, "pod_h": 4},
          signature="barrel-chested heavy with smokestack sensor pylons on its back and LRM 20 racks on the shoulders",
          variants=["grand_crusader_grnd02", "grand_crusader_grnd02b"]),
    biped("naginata", "naginata_ngc3a", 95, hip_y=18, leg_scale=0.85, racks="chest", rack_cols=3, rack_depth=2,
          extras=NAGINATA_EXTRAS, assemblies=["lt_fin", "ll_shin"],
          proportions={"legs": 0.45},  # newer PLOG art: blocky, short thick legs
          torso={"w": 9, "front": 6, "rear": 5, "profile": BOXY, "ct_half": 3},
          head={"style": "dome", "w": 3, "h": 3, "d": 4, "sink": 2},
          arms={"type": "pod", "pod_len": 9, "pod_h": 6, "fore_w": 4, "upper": 6, "pad": [5, 4, 5], "drop": 1},
          # Tyler: the lower legs were squashed; the art has tall straight shin pillars.
          legs={"type": "plantigrade", "x": 6, "thigh": 4, "shin": 3, "foot": 7, "knee_y": 12},
          signature="blocky assault: LRM boxes on both shoulders and the right forearm, ER PPC left arm, swept back fins"),
    biped("o_bakemono", "o_bakemono_obkm10", 80, hip_y=15,
          torso={"w": 9, "front": 6, "rear": 5, "lean": 1, "ct_half": 3,
                 "profile": [(0, 0.55, 0.7, 0.8), (4, 0.8, 0.9, 0.95), (7, 1.05, 1.0, 1.0),
                             (10, 1.25, 0.95, 0.9), (12, 1.1, 0.8, 0.75)]},
          head={"style": "box", "w": 3, "h": 3, "d": 4, "sink": 2},
          arms={"type": "none", "pod_h": 8, "pod_w": 5, "pod_y": 2, "pod_fwd": 2},
          legs={"x": 5, "thigh": 3, "shin": 3, "foot": 6, "knee_y": 8},
          signature="armless Naga-based artillery 'Mech with two Arrow IV flank launchers and chest lasers"),
    biped("viking", "viking_vkg3a", 90, proportions={"legs": 0.57, "shin": 0.27}, barrels="turret", turret={"in": 4, "y": 4},
          torso={"w": 9, "front": 7, "rear": 5, "round": True, "beak": 0.2,
                 "profile": [(0, 0.6, 0.6, 0.7), (3, 0.9, 0.9, 0.9), (6, 1.0, 1.0, 1.0),
                             (9, 0.95, 0.95, 0.95), (11, 0.7, 0.7, 0.75)]},
          head={"style": "wedge", "w": 3, "h": 3, "d": 6, "sink": 2},
          arms={"type": "none", "pod_h": 9, "pod_w": 7, "pod_y": 3, "pod_fwd": 1, "pod_len": 7},
          legs={"type": "digitigrade", "x": 5, "thigh": 4, "shin": 2, "foot": 7, "knee_y": 10, "hock_y": 6},
          signature="armless missile assault: launcher pods on both flanks and a rack on the left shoulder"),
    biped("anvil", "anvil_anv8m", 60, extras=ANVIL_EXTRAS, leg_scale=1.25,
          proportions={"legs": 0.5},  # Tyler's miniature photo: egg body, long hanging arms
          torso={"w": 9, "front": 6, "rear": 6, "round": True, "ct_half": 3,
                 "profile": [(0, 0.6, 0.6, 0.7), (3, 0.9, 0.95, 0.95), (6, 1.05, 1.05, 1.0), (9, 1.0, 1.0, 0.95), (11, 0.7, 0.75, 0.7)]},
          head={"style": "dome", "w": 2, "h": 2, "d": 3, "sink": 2},
          arms={"type": "auto", "hang": True, "upper": 8, "fore": 9, "w": 2, "fore_w": 2, "drop": 3},
          legs={"x": 4, "thigh": 2, "shin": 3, "foot": 5, "knee_y": 10},
          signature="egg-bodied heavy with two horn vents on top and long hanging arms: laser hand and Arrow IV arm"),
    biped("bombardier", "bombardier_bmb05a", 65, leg_scale=1.35, proportions={"legs": 0.6},  # TRO art
          torso={"w": 9, "front": 5, "rear": 5, "profile": BOXY},
          head={"style": "box", "w": 3, "h": 3, "d": 4},
          arms={"type": "pod", "pod_len": 10, "pod_h": 6, "fore_w": 4},
          signature="boxy support 'Mech carrying an Arrow IV arm and a rocket-launcher arm"),
    biped("no_dachi", "no_dachi_nda1k", 70, hip_y=18, leg_scale=0.85, racks="pad", rack_tubes=6, rack_depth=3,
          proportions={"legs": 0.48},  # Tyler: proportioned like a human
          torso={"w": 7, "front": 5, "rear": 4, "profile": TAPER, "ct_half": 3},
          head={"style": "wedge", "w": 2, "h": 4, "d": 4, "sink": 1},
          arms={"type_l": "pod", "pod_len": 9, "pod_h": 4, "upper": 7, "fore": 6, "w": 2, "fore_w": 2,
                "sword": "up"},  # Tyler: sword held in the hand, not pointing forward
          legs={"x": 4, "thigh": 2, "shin": 2, "foot": 5, "knee_y": 10},
          signature="human-proportioned duelist: sword held upright in the right hand, ER PPC arm, MRM racks on the shoulders"),
    biped("patriot", "patriot_pkm2c", 65,
          torso={"w": 9, "front": 5, "rear": 4},
          head={"style": "dome", "w": 3, "h": 4, "d": 4},
          arms={"type": "pod", "pod_len": 10, "pod_h": 5},
          signature="heavy with an Arrow IV launcher arm and a heavy PPC gun arm"),
    biped("war_dog", "war_dog_wrdg02fc", 75, leg_scale=1.1, extras=WAR_DOG_EXTRAS,
          barrels="turret", turret={"in": -2, "y": 7, "z": 1},  # LT laser in the leg housing
          proportions={"legs": 0.5},  # Tyler's TRO art
          # Tyler: the legs run up to the shoulders, mounted between the torso and the arms.
          torso={"w": 5, "front": 6, "rear": 5, "lean": 2, "ct_half": 3, "round": True,
                 "column": {"w": 4, "d": 5, "down": 5, "rise": 2},
                 "profile": [(0, 0.8, 0.8, 0.8), (4, 1.0, 1.0, 1.0), (9, 1.0, 1.0, 0.95), (12, 0.8, 0.85, 0.8)]},
          head={"style": "dome", "w": 3, "h": 4, "d": 4, "sink": 2, "antenna": True},
          arms={"type_r": "pod", "pod_len": 12, "pod_h": 5, "fore_w": 3, "round_pod": True, "gun_len": 3,
                "upper": 7, "fore": 6, "w": 2, "pad": [3, 3, 3], "drop": 3},
          legs={"x": 7, "thigh": 2, "shin": 3, "foot": 7, "knee_y": 10, "kneecap": True},
          signature="narrow torso between leg housings that rise to the shoulders, arms outside them: sphere on the left arm, long Gauss arm"),
    biped("anubis", "anubis_abs3l", 30, hip_y=17, rack_cols=2, rack_slope=3, leg_scale=1.4,
          proportions={"legs": 0.6},  # measured off the TRO line art
          torso={"w": 6, "front": 5, "rear": 3, "ct_half": 3, "round": True,  # Tyler: shorter torso
                 "profile": [(0, 0.6, 0.65, 0.8), (2, 0.85, 0.95, 0.95), (5, 1.0, 1.0, 0.95), (7, 0.85, 0.85, 0.8)]},
          head={"style": "dome", "w": 2, "h": 3, "d": 4},
          arms={"type": "pod", "pod_len": 10, "pod_h": 5, "upper": 5, "fore_w": 3, "pad": [3, 2, 3], "reach": 2,
                "gun_len": 2},  # Tyler: longer gun pods
          legs={"type": "digitigrade", "x": 4, "thigh": 2, "shin": 2, "foot": 6, "knee_y": 10, "hock_y": 6},
          signature="slim stealthy light 'Mech with two LRM 5 shoulder boxes and a pointed head"),
    biped("osiris", "osiris_osr3d", 30, hip_y=17, racks="chest",
          torso={"w": 6, "front": 5, "rear": 3, "profile": TAPER, "ct_half": 3, "lean": 2},
          head={"style": "dome", "w": 2, "h": 3, "d": 4},
          arms={"type": "pod", "pod_len": 7, "pod_h": 3, "upper": 5, "fore_w": 2, "pad": [3, 2, 3]},
          legs={"type": "digitigrade", "x": 4, "thigh": 2, "shin": 2, "foot": 5, "knee_y": 10, "hock_y": 6},
          signature="fast jumping light 'Mech on bird legs with an SRM arm, a laser arm and chest lasers",
          variants=["osiris_osr4d", "osiris_osr5d"]),
    biped("huron_warrior", "huron_warrior_hurwor4l", 50, extras=HURON_EXTRAS, leg_scale=1.3,
          proportions={"legs": 0.55},  # Tyler: taller and thinner than the hunched TRO pose
          torso={"w": 6, "front": 5, "rear": 4, "lean": 1, "round": True, "ct_half": 3},
          head={"style": "dome", "w": 2, "h": 3, "d": 4, "sink": 2},
          arms={"type_l": "pod", "pod_len": 9, "pod_h": 4, "upper": 6, "fore": 6, "w": 2, "fore_w": 2},
          legs={"x": 4, "thigh": 2, "shin": 2, "foot": 6, "knee_y": 10, "kneecap": True},
          signature="tall medium with a radial cooling crown, a Gauss rifle along the right forearm and an ER large laser arm"),
    biped("komodo", "komodo_kim2", 45,
          torso={"w": 8, "front": 6, "rear": 4, "profile": TAPER, "lean": 3},
          head={"style": "wedge", "w": 2, "h": 3, "d": 6, "z": -2, "sink": 2},
          arms={"fore": 8, "fore_w": 3},
          signature="hunched, reptilian laser boat with five-laser forearms and a long low head",
          variants=["komodo_kim2a", "komodo_kim2c", "komodo_kim3c"]),
    biped("men_shen", "men_shen_ms1o", 55, hip_y=17, leg_scale=1.25, racks="top", rack_cols=4,
          rack_depth=4, rack_z=4, extras=MEN_SHEN_EXTRAS,
          proportions={"legs": 0.58, "depth": 1.1},  # TRO art: pod body on long bird legs
          torso={"w": 7, "front": 7, "rear": 6, "lean": 1, "ct_half": 3,
                 "profile": [(0, 0.65, 0.7, 0.8), (3, 0.95, 1.0, 1.0), (7, 1.0, 1.0, 0.95), (10, 0.85, 0.85, 0.8)]},
          head={"style": "wedge", "w": 2, "h": 2, "d": 5, "sink": 2},
          arms={"type": "none", "pod_h": 5, "pod_w": 4, "pod_y": -1, "pod_fwd": 0, "pod_len": 8,
                "round": True, "cluster": True, "cluster_len": 5},
          legs={"type": "digitigrade", "x": 3, "thigh": 2, "shin": 1, "foot": 6, "knee_y": 11, "hock_y": 6},
          signature="armless pod body on long bird legs: twin-barrel gun pods on the flanks, LRM box on the roof"),
]

SPECS[4]["variants"] = ["stone_rhino_%d" % i for i in range(2, 8)]
