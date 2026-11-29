"""Record-sheet-driven combat vehicle sculpts for vehicles without a model.

Size follows tonnage; tracks, wheels or a hover skirt follow the motive type;
a turret appears only when the sheet has one, and weapons are placed where
the sheet mounts them (turret, front, sides, rear). Output goes to
data/voxels/vehicles/<id>.json via pack_voxel_catalog.py repack.

    python3 tools/vx_sculpt/vehicle.py /tmp/vehicle-out [id ...]
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vx_shapes import box, shell, erase, loft  # noqa: E402
from vx_weapons import classify, ROOT  # noqa: E402
from biped import rrect, mirror_shapes  # noqa: E402

MATERIALS = [
    {"name": "armor", "color": "738d81", "role": "armor"},
    {"name": "plate", "color": "a3aaa0", "role": "armor"},
    {"name": "frame", "color": "4c5558", "role": "structure"},
    {"name": "recess", "color": "303941", "role": "structure"},
    {"name": "gun", "color": "353c40", "role": "armor"},
    {"name": "glass", "color": "659eb1", "role": "armor"},
    {"name": "trim", "color": "c0af89", "role": "armor"},
]
REVISION = "vehicle-record-sheet-sculpt-20261129"
ART_QUALITY_BAKED = "silhouette-and-weapon-clarity-20261121"


def vehicles() -> dict:
    out = {}
    for f in sorted(glob.glob(str(ROOT / "data/vehicles/*.json"))):
        for u in json.load(open(f)):
            out[u["id"]] = u
    return out


def guns_at(u: dict, loc: str) -> list:
    out = []
    for item in u.get("equipment", {}).get(loc, []):
        out += classify(item)
    missiles = [g for g in out if g["kind"] == "missile"]
    barrels = sorted([g for g in out if g["kind"] != "missile"], key=lambda g: -g["rank"])
    if missiles:
        m = dict(missiles[0])
        m["tubes"] = min(8, sum(x["tubes"] for x in missiles))
        return barrels[:2] + [m]
    return barrels[:3]


def dims(u: dict) -> dict:
    t = float(u["tonnage"])
    return {"hw": int(round(5 + t * 0.05)), "front": int(round(9 + t * 0.08)),
            "rear": int(round(8 + t * 0.07)), "h": int(round(3 + t * 0.03))}


def hull_part(u: dict, d: dict, base: int) -> dict:
    hw, f, r, h = d["hw"], d["front"], d["rear"], d["h"]
    secs = [(base, rrect(hw - 1, f - 1, r - 1, 2.0)),
            (base + 1, rrect(hw, f, r, 2.0)),
            (base + h, rrect(hw - 1, f - 3, r - 1, 2.0))]
    shapes = [loft("y", secs, "armor"),
              box([-hw + 2, base + h + 1, -f + 6], [hw - 3, base + h + 1, r - 3], "plate"),
              # Driver's vision slit on the glacis.
              box([-2, base + h - 1, -f + 1], [1, base + h - 1, -f + 2], "glass"),
              box([-hw + 2, base + 2, r - 1], [hw - 3, base + 2, r - 1], "recess")]
    return {"name": "hull", "loc": "CT", "shapes": shapes}


def running_gear(u: dict, d: dict) -> tuple[list, int]:
    """Tracks / wheels / hover skirt; returns parts and the hull's base level."""
    hw, f, r = d["hw"], d["front"], d["rear"]
    motive = u["vehicle"]["motive"]
    x0, x1 = -hw - 3, -hw - 1
    if motive == "t":
        shapes = [box([x0, 1, -f + 1], [x1, 4, r - 1], "recess"),
                  box([x0, 2, -f], [x1, 3, r], "recess"),
                  box([x0, 5, -f + 2], [x1, 5, r - 2], "frame")]
        for z in range(-f + 3, r - 1, 4):
            shapes.append(box([x0, 2, z], [x0, 3, z + 1], "trim"))
        base = 3
    elif motive == "w":
        shapes = []
        axles = 3 if d["front"] + d["rear"] > 24 else 2
        span = f + r - 8
        for i in range(axles):
            z = -f + 4 + int(i * span / max(1, axles - 1))
            shapes += [box([x0, 0, z - 2], [x1, 4, z + 1], "recess"),
                       box([x0, 2, z - 1], [x0, 2, z], "trim")]
        shapes.append(box([x1, 3, -f + 2], [x1, 3, r - 2], "frame"))
        base = 3
    else:  # hover
        shapes = [box([x0 + 1, 0, -f + 2], [x1, 2, r - 1], "recess"),
                  box([x0 + 1, 3, -f + 1], [x1, 3, r], "plate")]
        base = 2
    left = {"name": "left_gear", "loc": "CT", "shapes": shapes}
    right = {"name": "right_gear", "loc": "CT", "shapes": mirror_shapes(shapes)}
    parts = [left, right]
    if motive == "h":
        # Skirt across the bow and stern, and a lift fan grille on the deck.
        parts.append({"name": "skirt", "loc": "CT", "shapes": [
            box([-hw - 1, 0, -f - 1], [hw, 2, -f + 1], "recess"),
            box([-hw - 1, 0, r - 1], [hw, 2, r + 1], "recess")]})
    return parts, base


def barrel(g: dict, x: int, y: int, zface: int) -> tuple[list, list]:
    s, L = g["size"], g["length"]
    z0 = zface - L
    shapes = [box([x, y, z0], [x + s - 1, y + s - 1, zface], "gun")]
    if g.get("rings"):
        shapes.append(box([x - 1, y - 1, z0 + 1], [x + s, y + s, z0 + 1], "glass"))
    if g.get("brake"):
        shapes.append(box([x - 1, y, z0], [x + s, y + s - 1, z0 + 1], "gun"))
    shapes.append(erase([x, y, z0], [x + s - 1, y + s - 1, z0]))
    return shapes, [x + s / 2.0, y + s / 2.0, z0]


def rack(n: int, x: int, y: int, zface: int) -> tuple[list, list]:
    cols = min(n, 2 if n <= 4 else 4)
    rows = (n + cols - 1) // cols
    bw, bh = cols * 2 + 1, rows * 2 + 1
    shapes = [shell([x, y, zface - 1], [x + bw - 1, y + bh - 1, zface + 3], "armor", "frame")]
    muzzle = None
    k = 0
    for rr in range(rows):
        for c in range(cols):
            if k >= n:
                break
            tx, ty = x + 1 + c * 2, y + 1 + rr * 2
            shapes.append(erase([tx, ty, zface - 1], [tx, ty, zface - 1]))
            muzzle = muzzle or [tx + 0.5, ty + 0.5, zface - 1]
            k += 1
    return shapes, muzzle


def mount_guns(guns: list, cx: int, y: int, zface: int, width: int) -> tuple[list, list]:
    """Lay guns side by side across a front face centered on cx."""
    shapes, muzzles = [], []
    total = sum((g["size"] if g["kind"] != "missile" else min(g["tubes"], 4) * 2 + 1) + 1 for g in guns)
    x = cx - total // 2
    for g in guns:
        if g["kind"] == "missile":
            s, m = rack(g["tubes"], x, y, zface)
            x += min(g["tubes"], 4) * 2 + 2
        else:
            s, m = barrel(g, x, y, zface)
            x += g["size"] + 1
        shapes += s
        muzzles.append(m)
    return shapes, muzzles


def turret_part(u: dict, d: dict, top: int) -> tuple[dict | None, list]:
    guns = guns_at(u, "TU")
    if not u["vehicle"].get("turret"):
        return None, []
    tw = max(3, int(d["hw"] * 0.6))
    tf, tr = max(4, int(d["front"] * 0.45)), max(3, int(d["rear"] * 0.4))
    th = 3 + (1 if u["tonnage"] >= 60 else 0)
    secs = [(top, rrect(tw, tf, tr, 1.5)), (top + th - 1, rrect(tw, tf, tr, 1.5)),
            (top + th, rrect(tw - 1, tf - 1, tr - 1, 1.5))]
    shapes = [loft("y", secs, "armor"), box([-1, top + th + 1, 0], [0, top + th + 1, 1], "frame")]
    g, muzzles = mount_guns(guns, 0, top + 1, -tf, tw * 2)
    shapes += g
    return {"name": "turret", "loc": "CT", "shapes": shapes}, muzzles


def recipe(u: dict) -> dict:
    d = dims(u)
    gear, base = running_gear(u, d)
    hull = hull_part(u, d, base)
    top = base + d["h"] + 1
    parts = [hull] + gear
    muzzles = []
    tur, tm = turret_part(u, d, top)
    if tur:
        parts.append(tur)
        muzzles += tm
    fr = guns_at(u, "FR")
    racks = [g for g in fr if g["kind"] == "missile"]
    fr = [g for g in fr if g["kind"] != "missile"]
    if fr:
        s, m = mount_guns(fr, 0, base + 1, -d["front"] + 1, d["hw"] * 2)
        hull["shapes"] += s
        muzzles += m
    if racks:
        if tur:
            # Launcher box jutting from the bow below the turret.
            s, m = mount_guns(racks, 0, base + 1, -d["front"] - 2, d["hw"] * 2)
        else:
            # No turret: a launcher box standing on the deck.
            s, m = mount_guns(racks, 0, top + 1, -d["front"] // 2, d["hw"] * 2)
            n = racks[0]["tubes"]
            bw = min(n, 2 if n <= 4 else 4) * 2 + 1
            x0 = -(bw + 1) // 2
            s.append(box([x0 + 1, top, -d["front"] // 2 + 1], [x0 + bw - 2, top, -d["front"] // 2 + 2], "frame"))
        hull["shapes"] += s
        muzzles += m
    for loc, sign in (("LS", -1), ("RS", 1)):
        g = guns_at(u, loc)
        if g:
            # Sponson barrel near the bow, pointing forward.
            s, m = barrel(g[0] if g[0]["kind"] != "missile" else {"size": 1, "length": 2},
                          sign * (d["hw"] - 1) - (1 if sign < 0 else 0), base + d["h"] - 1, -d["front"] + 4)
            hull["shapes"] += s
            muzzles.append(m)
    return {
        "id": u["id"], "name": u["name"], "asset_kind": "combat_vehicle",
        "motive": u["vehicle"]["motive"], "voxel_size": 0.028, "subdivide": 2, "voxel_cap": 50000,
        "official_unit": u["id"], "exclusive_parts": True,
        "art_quality_revision": ART_QUALITY_BAKED, "sculpt_revision": REVISION,
        "weapon_muzzles": [m for m in muzzles if m],
        "materials": MATERIALS, "parts": parts,
    }


def missing() -> list:
    """Vehicles with no hand-made model (ours are regenerated each run)."""
    sys.path.insert(0, str(ROOT / "tools"))
    import pack_voxel_catalog as pack
    root = ROOT / "data/voxels"
    have = set(pack.logical_paths(root, "vehicles"))
    out = []
    for vid in vehicles():
        path = root / "vehicles" / (vid + ".json")
        if path not in have or pack.read_recipe(root, path).get("sculpt_revision") == REVISION:
            out.append(vid)
    return out


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/vehicle-out")
    (out / "vehicles").mkdir(parents=True, exist_ok=True)
    ids = sys.argv[2:] or missing()
    v = vehicles()
    for vid in ids:
        p = out / "vehicles" / (vid + ".json")
        p.write_text(json.dumps(recipe(v[vid]), indent=1) + "\n")
        print(p)
