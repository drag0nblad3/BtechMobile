"""Chassis numbers for the Marauder family sculpts (marauder_family.py).
Weapons follow each design's record sheet in data/units."""


def gun(kind: str, where: str) -> dict:
    """Arm pod barrel presets. `where` places it on the pod's front face."""
    presets = {
        "ppc": {"size": 2, "length": 6, "rings": 1},
        "er_ppc": {"size": 2, "length": 7, "rings": 2},
        "gauss": {"size": 2, "length": 9, "brake": True},
        "laser": {"size": 1, "length": 3},
        "large_laser": {"size": 2, "length": 5, "rings": 1, "ring_mat": "recess"},
        "large_pulse": {"size": 2, "length": 4, "rings": 2, "ring_mat": "recess"},
        "heavy_large": {"size": 2, "length": 6, "rings": 2, "ring_mat": "recess"},
        "snub_ppc": {"size": 2, "length": 3, "rings": 1},
        "lb10x": {"size": 2, "length": 7, "brake": True},
    }
    g = dict(presets[kind])
    s = g["size"]
    if where == "top":      # upper outboard corner
        g["at"] = lambda x0, x1, y0, y1, s=s: (x0 + 1, y1 - s)
    elif where == "low":    # lower inboard corner
        g["at"] = lambda x0, x1, y0, y1, s=s: (x1 - s, y0 + 1)
    else:                   # centered
        g["at"] = lambda x0, x1, y0, y1, s=s: ((x0 + x1) // 2, (y0 + y1) // 2)
    g["muzzle"] = lambda x0, x1, y0, y1, z0, g=g, s=s: [
        g["at"](x0, x1, y0, y1)[0] + s / 2.0, g["at"](x0, x1, y0, y1)[1] + s / 2.0, z0 - g["length"]]
    return g


HULL_PROFILE = [(0, 0.6, 0.52, 0.58), (2, 0.86, 0.82, 0.84), (4, 0.98, 0.97, 0.97),
                (5, 1.0, 1.0, 1.0), (7, 0.96, 0.97, 0.94), (9, 0.82, 0.86, 0.78),
                (10, 0.66, 0.72, 0.6), (11, 0.42, 0.48, 0.38)]

MARAUDER = {
    "id": "marauder", "name": "Marauder MAD-3R", "unit": "marauder_mad3r",
    "voxel_size": 0.045, "hip_y": 23,
    "hull_w": 11.5, "hull_front": 12, "hull_rear": 8.5, "beak": 0.35,
    "hull_profile": HULL_PROFILE, "seam_dy": 5, "ct_half": 5, "head_w": 4, "beak_len": 8,
    "pod_len": 17, "pod_h": 6, "pod_w": 6,
    "arm_guns": [gun("ppc", "top"), gun("laser", "low")],
    "dorsal": {"loc": "RT", "x": 4, "size": 2, "length": 21, "brake": True},
    "leg_x": 7, "knee_y": 14, "hock_y": 5, "thigh_w": 3, "foot_len": 7,
    "signature": "flat clamshell hull, low cockpit beak, level PPC gun-pod arms, dorsal AC/5, reverse-jointed legs",
    "weapons": [{"kind": "laser", "label": "PPCs", "locs": ["LA", "RA"]},
                {"kind": "cannon", "label": "AC/5", "locs": ["RT"]}],
}

MARAUDER_II = {
    "id": "marauder_ii", "name": "Marauder II MAD-4L", "unit": "marauder_ii_mad4l",
    "voxel_size": 0.05, "hip_y": 24,
    "hull_w": 12, "hull_front": 12, "hull_rear": 9.5, "beak": 0.3,
    "hull_profile": [(0, 0.62, 0.55, 0.6), (2, 0.88, 0.85, 0.86), (5, 1.0, 1.0, 1.0),
                     (8, 0.94, 0.95, 0.92), (10, 0.78, 0.82, 0.74), (11, 0.6, 0.66, 0.56),
                     (12, 0.4, 0.46, 0.38)],
    "seam_dy": 5, "ct_half": 5, "head_w": 4,
    "pod_len": 18, "pod_h": 6, "pod_w": 6,
    "arm_guns": [gun("gauss", "center")],
    "dorsal": {"loc": "RT", "x": 4, "size": 2, "length": 19, "rings": 3},
    "wings": True, "jets": True,
    "leg_x": 7, "knee_y": 14, "hock_y": 5, "thigh_w": 3, "foot_len": 7,
    "signature": "broader clamshell hull with swept shoulder fins, rear jump jets, Gauss gun-pod arms, dorsal ER PPC",
    "weapons": [{"kind": "cannon", "label": "Gauss Rifles", "locs": ["LA", "RA"]},
                {"kind": "laser", "label": "ER PPC", "locs": ["RT"]}],
}

MARAUDER_IIC = {
    "id": "marauder_iic", "name": "Marauder IIC", "unit": "marauder_iic",
    "voxel_size": 0.047, "hip_y": 23,
    "hull_w": 11.5, "hull_front": 12, "hull_rear": 8.5, "beak": 0.5,
    "hull_profile": HULL_PROFILE, "seam_dy": 5, "ct_half": 5, "head_w": 4, "beak_len": 7,
    "pod_len": 18, "pod_h": 6, "pod_w": 6,
    "arm_guns": [gun("er_ppc", "top"), gun("laser", "low")],
    "dorsal": {"loc": "LT", "x": -6, "size": 2, "length": 20, "rings": 3},
    "chin_guns": True,
    "leg_x": 7, "knee_y": 14, "hock_y": 5, "thigh_w": 3, "foot_len": 7,
    "signature": "sharper Clan clamshell hull, pointed beak with chin lasers, ER PPC gun-pod arms, left dorsal ER PPC",
    "weapons": [{"kind": "laser", "label": "ER PPCs", "locs": ["LA", "RA"]},
                {"kind": "laser", "label": "ER PPC", "locs": ["LT"]}],
}

# Dorsal gun presets (barrel cells, length from the turret).
DORSAL = {
    "ac5": {"size": 2, "length": 21, "brake": True},
    "uac10": {"size": 3, "length": 19, "brake": True},
    "gauss": {"size": 2, "length": 20, "brake": True, "shroud": True},
    "lb10x": {"size": 2, "length": 18, "brake": True, "shroud": True},
    "ppc": {"size": 2, "length": 15, "rings": 2},
    "er_ppc": {"size": 2, "length": 19, "rings": 3},
    "large_laser": {"size": 2, "length": 12, "rings": 1},
    "large_pulse": {"size": 2, "length": 10, "rings": 2},
    "heavy_large": {"size": 2, "length": 13, "rings": 2},
}


def dorsal(kind: str, loc: str, x: int) -> dict:
    d = dict(DORSAL[kind])
    d.update({"loc": loc, "x": x})
    return d


def stub(loc: str, x: int) -> dict:
    return {"loc": loc, "x": x, "size": 2, "length": 0, "stub": True}


def weapons(arm_kind: str, arm_label: str, *rest) -> list:
    out = [{"kind": arm_kind, "label": arm_label, "locs": ["LA", "RA"]}]
    for kind, label, loc in rest:
        out.append({"kind": kind, "label": label, "locs": [loc]})
    return out


MARAUDER["variants"] = [
    {"unit": "marauder_mad5d", "name": "Marauder MAD-5D",
     "changes": {"arm_guns": [gun("er_ppc", "top"), gun("laser", "low")],
                 "dorsal": dorsal("large_pulse", "RT", 4), "jets": True},
     "weapons": weapons("laser", "ER PPCs", ("laser", "Large Pulse Laser", "RT"))},
    {"unit": "marauder_bounty_hunter3015", "name": "Marauder (Bounty Hunter 3015)",
     "changes": {"dorsal": dorsal("ppc", "RT", 4), "jets": True},
     "weapons": weapons("laser", "PPCs", ("laser", "PPC", "RT"))},
    {"unit": "marauder_bounty_hunter3138", "name": "Marauder (Bounty Hunter 3138)",
     "changes": {"arm_guns": [gun("er_ppc", "top"), gun("laser", "low")],
                 "dorsal": dorsal("gauss", "RT", 4), "jets": True},
     "weapons": weapons("laser", "ER PPCs", ("cannon", "Gauss Rifle", "RT"))},
    {"unit": "marauder_red_hunter3146", "name": "Marauder (Red Hunter 3146)",
     "changes": {"arm_guns": [gun("snub_ppc", "top"), gun("laser", "low")],
                 "dorsal": dorsal("uac10", "RT", 4)},
     "weapons": weapons("laser", "Snub-Nose PPCs", ("cannon", "Ultra AC/10", "RT"))},
]

MARAUDER_II["variants"] = [
    {"unit": "marauder_ii_mad4a", "name": "Marauder II MAD-4A",
     "changes": {"arm_guns": [gun("ppc", "top"), gun("laser", "low")],
                 "dorsal": dorsal("large_laser", "RT", 4)},
     "weapons": weapons("laser", "PPCs", ("laser", "Large Laser", "RT"))},
    {"unit": "marauder_ii_mad5a", "name": "Marauder II MAD-5A",
     "changes": {"arm_guns": [gun("er_ppc", "top"), gun("laser", "low")],
                 "dorsal": dorsal("lb10x", "RT", 4)},
     "weapons": weapons("laser", "ER PPCs", ("cannon", "LB 10-X AC", "RT"))},
    {"unit": "marauder_ii_mad8k", "name": "Marauder II MAD-8K",
     "changes": {"arm_guns": [gun("ppc", "top"), gun("laser", "low")],
                 "dorsal": dorsal("gauss", "RT", 4)},
     "weapons": weapons("laser", "PPCs", ("cannon", "Gauss Rifle", "RT"))},
    {"unit": "marauder_ii_bounty_hunter", "name": "Marauder II (Bounty Hunter)",
     "changes": {"arm_guns": [gun("er_ppc", "top"), gun("laser", "low")],
                 "dorsal": dorsal("gauss", "RT", 4)},
     "weapons": weapons("laser", "ER PPCs", ("cannon", "Gauss Rifle", "RT"))},
]

MARAUDER_IIC["variants"] = [
    {"unit": "marauder_iic_10", "name": "Marauder IIC 10",
     "changes": {"arm_guns": [gun("large_pulse", "top"), gun("laser", "low")], "jets": True},
     "weapons": weapons("laser", "Large Pulse Lasers", ("laser", "ER PPC", "LT"))},
    {"unit": "marauder_iic_2", "name": "Marauder IIC 2",
     "changes": {"arm_guns": [gun("heavy_large", "top"), gun("laser", "low")],
                 "dorsal": stub("LT", -6), "jets": True},
     "weapons": weapons("laser", "Heavy Large Lasers")},
    {"unit": "marauder_iic_6", "name": "Marauder IIC 6",
     "changes": {"arm_guns": [gun("lb10x", "top"), gun("laser", "low")],
                 "dorsal": stub("LT", -6), "jets": True},
     "ra_guns": [gun("gauss", "top"), gun("laser", "low")],
     "extra_dorsal": dorsal("heavy_large", "RT", 4),
     "weapons": [{"kind": "cannon", "label": "LB 10-X AC", "locs": ["LA"]},
                 {"kind": "cannon", "label": "Gauss Rifle", "locs": ["RA"]},
                 {"kind": "laser", "label": "Heavy Large Laser", "locs": ["RT"]}]},
]

FAMILY = [MARAUDER, MARAUDER_II, MARAUDER_IIC]
