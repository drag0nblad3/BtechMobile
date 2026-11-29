"""Marauder family voxel sculpts (Marauder, Marauder II, Marauder IIC).

Writes coarse `<id>_shape.json` (subdivide 1) and detailed `<id>.json`
(subdivide 3) recipes plus variant overlays into an editable folder, which
`pack_voxel_catalog.py replace`/`repack` then brings into the catalog.

    python3 tools/vx_sculpt/marauder_family.py /tmp/marauder-out

Silhouette (general public description, not traced art): a wide, flat,
clamshell hull slung between reverse-jointed legs, a low cockpit beak at the
front of the hull, arms ending in long box-shaped gun pods held level, and a
dorsal gun on top of the hull. Grid: x right, y up, -z front.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vx_shapes import box, shell, erase, loft, ellipse, mirror_x, surface_band  # noqa: E402

MATERIALS = [
    {"name": "armor", "color": "7a8279", "role": "armor"},
    {"name": "plate", "color": "959f92", "role": "armor"},
    {"name": "trim", "color": "b8a987", "role": "armor"},
    {"name": "recess", "color": "41494b", "role": "armor"},
    {"name": "gun", "color": "34383b", "role": "armor"},
    {"name": "glow", "color": "80d3e0", "role": "armor"},
    {"name": "frame", "color": "596268", "role": "structure"},
    {"name": "joint", "color": "70777a", "role": "structure"},
]
ART_QUALITY_BAKED = "silhouette-and-weapon-clarity-20261121"
REVISION = "marauder-family-resculpt-20261129"


# --- Hull -----------------------------------------------------------------

def hull_sections(p: dict) -> list:
    """Clamshell carapace: belly, wide seam, low dome. (x, z) ellipses."""
    w, f, r = p["hull_w"], p["hull_front"], p["hull_rear"]
    y0 = p["hip_y"]
    out = []
    for dy, sw, sf, sr in p["hull_profile"]:
        out.append((y0 + dy, ellipse(w * sw, f * sf, r * sr, p["beak"])))
    return out


def hull_part(p: dict, name: str, loc: str, keep: str) -> dict:
    """One slice of the shared carapace: CT keeps the middle, LT the left."""
    # Hollow armor skin over a smaller frame core: the silhouette is exact,
    # deep hits still uncover structure, and the fine voxel count stays low.
    skin = loft("y", hull_sections(p), "armor")
    if p.get("hollow_hull"):
        skin["hollow"] = 1
    core_secs = [(at, [(x * 0.62, z * 0.62) for x, z in poly])
                 for at, poly in hull_sections(p)[1:-1]]
    shapes = [skin, loft("y", core_secs, "frame")]
    y0, y1 = p["hip_y"], p["hip_y"] + p["hull_profile"][-1][0]
    half = p["ct_half"]
    big = 40
    if keep == "ct":
        shapes.append(erase([-big, y0 - 2, -big], [-half - 1, y1 + 2, big]))
        shapes.append(erase([half, y0 - 2, -big], [big, y1 + 2, big]))
    else:
        shapes.append(erase([-half, y0 - 2, -big], [big, y1 + 2, big]))
    seam = y0 + p["seam_dy"]
    zf, zr = -p["hull_front"] - 2, p["hull_rear"] + 2
    xs = [-p["hull_w"] - 2, p["hull_w"] + 2]
    if keep == "ct":
        xs = [-half, half - 1]
    else:
        xs = [-int(p["hull_w"]) - 2, -half - 1]
    # Horizontal clamshell seam: a dark groove cut around the widest band.
    shapes.append(_seam_ring(p, seam, xs))
    if keep == "ct":
        # Raised spine plate and rear vents.
        shapes.append(box([-2, y1 - 1, -p["hull_front"] // 2], [1, y1, p["hull_rear"] - 3], "plate"))
        for i in range(3):
            z = p["hull_rear"] - 6 + i * 2
            shapes.append(box([-3, seam + 1, z], [2, seam + 1, z], "recess"))
        shapes.append(erase([-1, y0, -2], [0, y0 + 1, 2]))
    else:
        # Side armor flank plate over the shoulder.
        sx = -p["hull_w"]
        shapes.append(box([sx + 1, seam + 1, -p["hull_front"] // 2 + 2],
                          [sx + 3, seam + 3, p["hull_rear"] // 2], "plate"))
    return {"name": name, "loc": loc, "parent": "ct" if keep != "ct" else None,
            "pivot": [0, p["hip_y"], 0], "shapes": shapes}


def _seam_ring(p: dict, y: int, xs: list) -> dict:
    """Recess-colored layer replacing the hull skin on one row (painted, not
    carved, so the hull stays one solid mass)."""
    w, f, r = p["hull_w"], p["hull_front"], p["hull_rear"]
    ring = ellipse(w * 1.02, f * 1.02, r * 1.02, p["beak"])
    inner = ellipse(w * 0.9, f * 0.9, r * 0.9, p["beak"])
    return {"ring": [y, ring, inner, xs], "mat": "recess"}


def head_parts(p: dict) -> list:
    """Low forward cockpit beak with a glowing viewport and chin fairing."""
    y = p["hip_y"]
    f = p["hull_front"]
    hw = p["head_w"]
    bk = p.get("beak_len", 6)
    secs = [
        (y, [[-hw + 1, -f + 4], [hw - 1, -f + 4], [hw - 2, -f - bk + 2], [1, -f - bk + 1], [-1, -f - bk + 1], [-hw + 2, -f - bk + 2]]),
        (y + 3, [[-hw - 1, -f + 3], [hw + 1, -f + 3], [hw, -f - bk + 2], [1, -f - bk], [-1, -f - bk], [-hw, -f - bk + 2]]),
        (y + 5, [[-hw, -f + 4], [hw, -f + 4], [hw - 1, -f - bk + 4], [1, -f - bk + 2], [-1, -f - bk + 2], [-hw + 1, -f - bk + 4]]),
    ]
    zc = -f - bk + 2
    hd = {"name": "hd", "loc": "HD", "parent": "ct", "pivot": [0, y + 3, -f + 2],
          "shapes": [
              loft("y", secs, "armor"),
              # Narrow wraparound viewport across the beak front.
              *surface_band(secs[1][1], y + 3, "glow", -f - 1),
              *surface_band(secs[2][1], y + 5, "plate", -f + 3),
          ]}
    chin = {"name": "hd_chin", "loc": "HD", "parent": "hd", "pivot": [0, y, -f - 1],
            "shapes": [box([-2, y - 1, -f - 4], [1, y, -f + 1], "plate"),
                       box([-1, y - 1, -f - 5], [0, y - 1, -f - 5], "recess")]}
    out = [hd, chin]
    if p.get("chin_guns"):
        out[1]["shapes"] += [box([-3, y - 1, -f - 3], [-3, y - 1, -f - 6], "gun"),
                             box([2, y - 1, -f - 3], [2, y - 1, -f - 6], "gun")]
    return out


# --- Arms -----------------------------------------------------------------

def arm_parts(p: dict) -> list:
    """Short upper arm under the hull edge, long level gun pod forearm."""
    w = p["hull_w"]
    sy = p["hip_y"] + p["seam_dy"] - 1
    sx = -int(w) - 1
    ua = {"name": "la", "loc": "LA", "parent": "lt", "pivot": [sx, sy, -1],
          "joint": "shoulder", "shapes": [
              box([sx - 1, sy - 1, -2], [sx, sy + 1, 0], "joint"),
              shell([sx - 4, sy - 4, -3], [sx - 2, sy + 1, 1], "armor", "frame"),
              box([sx - 5, sy - 1, -3], [sx - 5, sy + 2, 1], "plate"),
          ]}
    pl, ph = p["pod_len"], p["pod_h"]
    px1, px0 = sx - 2, sx - 2 - p["pod_w"] + 1
    py1 = sy - 3
    py0 = py1 - ph + 1
    pz1 = p.get("pod_rear", 3)
    pz0 = pz1 - pl + 1
    shapes = [
        shell([px0, py0, pz0], [px1, py1, pz1], "armor", "frame"),
        # Chamfer the pod's front lower edge and rear corners.
        erase([px0, py0, pz0], [px1, py0, pz0 + 1]),
        erase([px0, py1, pz1], [px1, py1, pz1]),
        # Raised top rail and side panel lines.
        box([px0 + 1, py1 + 1, pz0 + 2], [px1 - 1, py1 + 1, pz1 - 2], "plate"),
        box([px0 - 1, py0 + 1, pz0 + 3], [px0 - 1, py1 - 1, pz0 + 3], "recess"),
        box([px0 - 1, py0 + 1, pz1 - 3], [px0 - 1, py1 - 1, pz1 - 3], "recess"),
    ]
    muzzles = []
    for gun in p["arm_guns"]:
        shapes += _barrel(gun, px0, px1, py0, py1, pz0)
        muzzles.append(gun["muzzle"](px0, px1, py0, py1, pz0))
    pod = {"name": "la_ppc", "loc": "LA", "parent": "la",
           "pivot": [sx - 3, sy - 3, -1], "shapes": shapes}
    p["_arm_muzzles"] = muzzles
    return [ua, pod, {"name": "ra", "mirror": "la", "parent": "rt"},
            {"name": "ra_ppc", "mirror": "la_ppc", "parent": "ra"}]


def _barrel(gun: dict, px0: int, px1: int, py0: int, py1: int, pz0: int) -> list:
    x0, y0 = gun["at"](px0, px1, py0, py1)
    s = gun["size"]
    z1 = pz0 - 1
    z0 = pz0 - gun["length"]
    out = [box([x0 - 1, y0 - 1, z1 - 1], [x0 + s, y0 + s, z1], "frame"),
           box([x0, y0, z0], [x0 + s - 1, y0 + s - 1, z1], "gun")]
    if gun.get("rings"):
        for k in range(gun["rings"]):
            z = z0 + 1 + k * 2
            out.append(box([x0 - 1, y0 - 1, z], [x0 + s, y0 + s, z], gun.get("ring_mat", "glow")))
        # Emitter tip collar around the bore.
        out.append(box([x0 - 1, y0 - 1, z0], [x0 + s, y0 + s, z0], "gun"))
    if gun.get("brake"):
        out.append(box([x0 - 1, y0 - 1, z0], [x0 + s, y0 + s, z0 + 1], "gun"))
    # One-cell-deep bore keeps rings and collars face-joined to the barrel.
    out.append(erase([x0, y0, z0], [x0 + s - 1, y0 + s - 1, z0]))
    return out


# --- Dorsal gun -----------------------------------------------------------

def dorsal_part(p: dict) -> dict:
    """Turret ring and barrel on the hull's top, on the torso side carrying it."""
    d = p["dorsal"]
    top = p["hip_y"] + p["hull_profile"][-1][0]
    x0 = d["x"]
    s = d["size"]
    shapes = [
        box([x0 - 2, top - 1, -4], [x0 + s + 1, top + 1, 3], "armor"),
        box([x0 - 1, top + 2, -3], [x0 + s, top + 2, 2], "plate"),
    ]
    loc = d["loc"]
    name = "rt_cannon" if loc == "RT" else "lt_cannon"
    part = {"name": name, "loc": loc, "parent": loc.lower(),
            "pivot": [x0, top, 0], "shapes": shapes}
    if d.get("stub"):
        # Empty sensor housing: this variant carries no dorsal weapon.
        shapes.append(box([x0 - 1, top, -6], [x0 + s, top + 1, -5], "recess"))
        p["_dorsal_muzzle"] = None
        return part
    shapes += [
        box([x0 - 1, top, -6], [x0 + s, top + s, -5], "recess"),
        box([x0, top, -d["length"]], [x0 + s - 1, top + s - 1, -5], "gun"),
    ]
    zf = -d["length"]
    if d.get("rings"):
        for k in range(d["rings"]):
            shapes.append(box([x0 - 1, top - 1, zf + 1 + 2 * k], [x0 + s, top + s, zf + 1 + 2 * k], "glow"))
    if d.get("brake"):
        shapes.append(box([x0 - 1, top, zf], [x0 + s, top + s - 1, zf + 1], "gun"))
    if d.get("shroud"):
        shapes.append(shell([x0 - 1, top - 1, zf + 4], [x0 + s, top + s, -6], "armor", "gun"))
    shapes.append(erase([x0, top, zf], [x0 + s - 1, top + s - 1, zf]))
    p["_dorsal_muzzle"] = [x0 + s / 2.0, top + s / 2.0, zf]
    return part


# --- Legs -----------------------------------------------------------------

def leg_parts(p: dict) -> list:
    """Reverse-jointed leg drawn straight: thigh, shin, tarsus, foot."""
    hx, hy = -p["leg_x"], p["hip_y"]
    ky, ay = p["knee_y"], 2
    hk = p["hock_y"]
    t = p["thigh_w"]
    thigh = {"name": "ll", "loc": "LL", "pivot": [hx, hy, 0], "joint": "hip",
             "shapes": [
                 box([hx - 1, hy - 1, -1], [hx + 1, hy + 1, 1], "joint"),
                 loft("y", [
                     (ky + 1, [[hx - t + 1, -2], [hx + t - 1, -2], [hx + t - 1, 2], [hx - t + 1, 2]]),
                     (hy - 2, [[hx - t, -t + 1], [hx + t, -t + 1], [hx + t, t - 1], [hx - t, t]]),
                 ], "armor"),
                 # Outboard thigh armor plate.
                 box([hx - t - 1, ky + 3, -t + 2], [hx - t - 1, hy - 3, t - 2], "plate"),
             ]}
    shin = {"name": "ll_shin", "loc": "LL", "parent": "ll", "pivot": [hx, ky, 0], "joint": "knee",
            "shapes": [
                box([hx - 1, ky - 1, -1], [hx + 1, ky, 1], "joint"),
                shell([hx - 2, hk + 1, -2], [hx + 2, ky - 1, 2], "armor", "frame"),
                # Knee cap and shin guard facing forward.
                box([hx - 2, ky - 2, -3], [hx + 2, ky, -3], "plate"),
                box([hx - 1, hk + 2, -3], [hx + 1, ky - 3, -3], "plate"),
                box([hx - 1, hk + 3, 3], [hx + 1, ky - 3, 3], "frame"),
            ]}
    tarsus = {"name": "ll_tarsus", "loc": "LL", "parent": "ll_shin", "pivot": [hx, hk, 0],
              "joint": "hock", "shapes": [
                  box([hx - 1, ay + 1, -1], [hx + 1, hk, 1], "frame"),
                  box([hx - 1, ay + 2, -2], [hx + 1, hk - 1, -2], "armor"),
              ]}
    fl = p["foot_len"]
    foot = {"name": "ll_foot", "loc": "LL", "parent": "ll_tarsus", "pivot": [hx, ay, 0],
            "joint": "ankle", "shapes": [
                box([hx - 1, ay, -1], [hx + 1, ay, 1], "joint"),
                box([hx - 3, 0, -3], [hx + 3, 1, 2], "armor"),
                box([hx - 2, 2, -2], [hx + 2, 2, 1], "plate"),
                # Three forward toes and a rear spur.
                box([hx - 4, 0, -fl], [hx - 3, 1, -4], "armor"),
                box([hx - 1, 0, -fl - 1], [hx + 1, 1, -4], "armor"),
                box([hx + 3, 0, -fl], [hx + 4, 1, -4], "armor"),
                box([hx - 1, 0, 3], [hx + 1, 0, 5], "frame"),
            ]}
    return [thigh, shin, tarsus, foot,
            {"name": "rl", "mirror": "ll"}, {"name": "rl_shin", "mirror": "ll_shin"},
            {"name": "rl_tarsus", "mirror": "ll_tarsus"}, {"name": "rl_foot", "mirror": "ll_foot"}]


def jet_parts(p: dict) -> list:
    """Jump jet exhausts on the hull's rear flanks (Marauder II/IIC)."""
    if not p.get("jets"):
        return []
    y = p["hip_y"] + 2
    r = int(p["hull_rear"])
    x = -int(p["hull_w"]) + 4
    jet = {"name": "lt_jets", "loc": "LT", "parent": "lt", "pivot": [x, y, r],
           "shapes": [shell([x - 1, y - 1, r - 3], [x + 2, y + 3, r], "armor", "frame"),
                      erase([x, y, r], [x + 1, y + 2, r]),
                      box([x, y, r - 1], [x + 1, y + 2, r - 1], "recess")]}
    p["_jets"] = {"LT": [[x + 1, y + 1, r + 1]], "RT": [[-x - 1, y + 1, r + 1]]}
    return [jet, {"name": "rt_jets", "mirror": "lt_jets", "parent": "rt"}]


def wing_parts(p: dict) -> list:
    """Marauder II's swept shoulder armor fins over the gun arms."""
    if not p.get("wings"):
        return []
    top = p["hip_y"] + p["seam_dy"] + 3
    w = p["hull_w"]
    fin = {"name": "lt_fin", "loc": "LT", "parent": "lt", "pivot": [-w, top, 0], "shapes": [
        loft("y", [
            (top, [[-w - 1, -6], [-w + 5, -7], [-w + 5, 6], [-w - 1, 5]]),
            (top + 3, [[-w - 3, -4], [-w + 2, -6], [-w + 2, 7], [-w - 3, 6]]),
        ], "plate"),
        box([-w - 3, top + 3, -3], [-w + 1, top + 3, 5], "armor"),
    ]}
    return [fin, {"name": "rt_fin", "mirror": "lt_fin", "parent": "rt"}]


# --- Assembly -------------------------------------------------------------

def recipe(p: dict, high: bool) -> dict:
    parts = [hull_part(p, "ct", "CT", "ct")]
    parts[0].pop("parent")
    parts += head_parts(p)
    lt = hull_part(p, "lt", "LT", "lt")
    parts.append(lt)
    parts.append({"name": "rt", "mirror": "lt", "parent": "ct"})
    parts += arm_parts(p)
    parts.append(dorsal_part(p))
    parts += wing_parts(p)
    parts += jet_parts(p)
    parts += leg_parts(p)
    parts = [_expand(x) for x in parts]
    # Mirrors must follow their sources; dorsal gun parent must exist first.
    am = p["_arm_muzzles"]
    # The primary (first) arm gun is the visual firing origin for the arm.
    muzzles = {"LA": am[0], "RA": [-am[0][0], am[0][1], am[0][2]]}
    if p["_dorsal_muzzle"]:
        muzzles[p["dorsal"]["loc"]] = p["_dorsal_muzzle"]
    out = {
        "id": p["id"] if high else p["id"] + "_shape",
        "name": p["name"] if high else p["name"] + " - silhouette",
        "unit": p["unit"],
        "voxel_size": p["voxel_size"],
        "subdivide": 3 if high else 1,
        "legs": "digitigrade",
        "punch": False,
        "exclusive_parts": True,
        "art_quality_revision": ART_QUALITY_BAKED,
        "sculpt_revision": REVISION,
        "signature": p["signature"],
        "materials": MATERIALS,
        "muzzles": muzzles,
        "weapons": p["weapons"],
        "parts": parts,
    }
    if p.get("_jets"):
        out["jets"] = p["_jets"]
    if high:
        _add_details(out, p)
    return out


def _expand(part: dict) -> dict:
    """Turn helper 'ring' shapes into plain boxes; drop None parents."""
    if part.get("parent", "") is None:
        part.pop("parent")
    shapes = []
    for s in part.get("shapes", []):
        if "ring" in s:
            shapes += _ring_boxes(s)
        else:
            shapes.append(s)
    if "shapes" in part:
        part["shapes"] = shapes
    return part


def _ring_boxes(s: dict) -> list:
    y, outer, inner, xs = s["ring"]
    from vx_shapes import inside
    cells = []
    for x in range(xs[0], xs[1] + 1):
        for z in range(-40, 41):
            c = (x + 0.5, z + 0.5)
            if inside(c, outer) and not inside(c, inner):
                cells.append((x, z))
    out = []
    for x, z in cells:
        out.append(box([x, y, z], [x, y, z], s["mat"]))
    return _merge_runs(out)


def _merge_runs(boxes: list) -> list:
    """Merge single-cell boxes along z into runs to keep JSON short."""
    by = {}
    for b in boxes:
        (x, y, z), _ = b["box"]
        by.setdefault((x, y, b["mat"]), []).append(z)
    out = []
    for (x, y, mat), zs in sorted(by.items()):
        zs.sort()
        start = prev = zs[0]
        for z in zs[1:] + [None]:
            if z is not None and z == prev + 1:
                prev = z
                continue
            out.append(box([x, y, start], [x, y, prev], mat))
            if z is not None:
                start = prev = z
    return out


def _add_details(out: dict, p: dict) -> None:
    """Fine-grid (x3) touches: canopy frame, vents, PPC coil glints."""
    by = {x["name"]: x for x in out["parts"]}
    y = p["hip_y"]
    seam = (y + p["seam_dy"]) * 3
    rr = p["hull_rear"] * 3
    by["ct"]["detail"] = [
        {"box": [[-6, seam + 4, rr - 1], [5, seam + 4, rr - 1]], "mat": "recess"},
        {"box": [[-6, seam + 7, rr - 2], [5, seam + 7, rr - 2]], "mat": "recess"},
    ]


def write(out_dir: Path, family: list) -> list:
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for p in family:
        for high in (False, True):
            r = recipe(dict(p), high)
            path = out_dir / ((p["id"] if high else p["id"] + "_shape") + ".json")
            path.write_text(json.dumps(r, indent=1) + "\n")
            written.append(path)
        for v in p.get("variants", []):
            path = out_dir / (v["unit"] + ".json")
            path.write_text(json.dumps(variant(p, v), indent=1) + "\n")
            written.append(path)
    return written


ERASE_ALL = erase([-80, -10, -80], [80, 90, 80])


def variant(p: dict, v: dict) -> dict:
    """Overlay recipe for an official variant on the chassis' detailed model.
    Changed gun pods and dorsal guns are cleared and redrawn inside their own
    part; jump jet nozzles are added to the side torso (mirrored to RT)."""
    q = dict(p)
    q.update(v.get("changes", {}))
    base = {x["name"]: x for x in recipe(dict(p), True)["parts"]}
    var = recipe(q, True)
    new = {x["name"]: x for x in var["parts"]}
    overlays = []
    for name in ("la_ppc", "rt_cannon", "lt_cannon"):
        if name in new and name in base and new[name]["shapes"] != base[name]["shapes"]:
            overlays.append({"part": name, "shapes": [ERASE_ALL] + new[name]["shapes"]})
    if q.get("jets") and not p.get("jets"):
        nozzles = new["lt_jets"]["shapes"]
        overlays.append({"part": "lt", "shapes": nozzles})
    muzzles = dict(var["muzzles"])
    if "ra_guns" in v:
        r = dict(q)
        r["arm_guns"] = v["ra_guns"]
        pod = next(x for x in recipe(r, True)["parts"] if x["name"] == "la_ppc")
        overlays.append({"part": "ra_ppc", "add": [ERASE_ALL] + [mirror_shape(x) for x in pod["shapes"]]})
        m = r["_arm_muzzles"][0]
        muzzles["RA"] = [-m[0], m[1], m[2]]
    if "extra_dorsal" in v:
        r = dict(q)
        r["dorsal"] = v["extra_dorsal"]
        part = dorsal_part(r)
        target = "rt" if v["extra_dorsal"]["loc"] == "RT" else "lt"
        overlays.append({"part": target, "add": part["shapes"]})
        muzzles[v["extra_dorsal"]["loc"]] = r["_dorsal_muzzle"]
    out = {"source": "res://data/voxels/%s.json" % p["id"], "unit": v["unit"],
           "id": v["unit"], "name": v["name"], "sculpt_revision": REVISION,
           "muzzles": muzzles, "weapons": v["weapons"], "part_overlays": overlays}
    if var.get("jets"):
        out["jets"] = var["jets"]
    return out


def mirror_shape(shape: dict) -> dict:
    """Reflect a box/shell/erase left to right (cell x -> -x - 1)."""
    out = dict(shape)
    for k in ("box", "shell", "erase"):
        if k in shape:
            out[k] = mirror_x(shape[k])
    return out


if __name__ == "__main__":
    from marauder_specs import FAMILY
    for f in write(Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/marauder-out"), FAMILY):
        print(f)
