"""Record-sheet-driven battle armor squads for squads without a model.

One small armored trooper per member of the squad (4-6), bulk from the
suit's armor value, a claw or a manipulator, the squad's main weapon on the
right arm (missile box, barrel or emitter) and a jump pack when the suit
can jump. Output: data/voxels/battle_armor/<id>.json.

    python3 tools/vx_sculpt/battle_armor.py /tmp/ba-out [id ...]
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vx_shapes import box, shell, erase  # noqa: E402
from vx_weapons import ROOT  # noqa: E402

MATERIALS = [
    {"name": "armor", "color": "6f8076", "role": "armor"},
    {"name": "plate", "color": "9aa39a", "role": "armor"},
    {"name": "frame", "color": "4b5356", "role": "structure"},
    {"name": "visor", "color": "7fc6d6", "role": "armor"},
    {"name": "gun", "color": "33393c", "role": "armor"},
    {"name": "trim", "color": "bba985", "role": "armor"},
]
REVISION = "battle-armor-record-sheet-sculpt-20261129"
ART_QUALITY_BAKED = "silhouette-and-weapon-clarity-20261121"
# Squad formation offsets (x, z) in grid cells, up to six troopers.
SLOTS = [(-9, -6), (9, -6), (-9, 8), (9, 8), (0, -12), (0, 14)]


def squads() -> dict:
    out = {}
    for f in sorted(glob.glob(str(ROOT / "data/battle_armor/*.json"))):
        for u in json.load(open(f)):
            out[u["id"]] = u
    return out


def main_weapon(ba: dict) -> str:
    ws = ba.get("weapons", [])
    if not ws:
        return "none"
    w = ws[0]
    wid = w["id"]
    if any(k in wid for k in ("srm", "lrm", "mrr", "rocket", "mml", "narc")) or w.get("type") == "missile":
        return "missile"
    if any(k in wid for k in ("gauss", "rifle", "machine_gun", "cannon", "mortar", "ac")) or w.get("type") == "ballistic":
        return "gun"
    if "flamer" in wid:
        return "flamer"
    return "laser"


def trooper(ox: int, oz: int, ba: dict, i: int) -> dict:
    bulk = 1 if ba.get("armor", 5) >= 9 else 0
    w = 2 + bulk          # half torso width
    s = []
    # Legs and boots.
    for sx in (-1, 1):
        lx = ox + sx * (1 + bulk) - (1 if sx < 0 else 0)
        s += [box([lx, 0, oz - 2], [lx + 1, 0, oz + 1], "armor"),
              shell([lx, 1, oz - 1], [lx + 1, 6, oz + 1], "armor", "frame"),
              box([lx, 3, oz - 2], [lx + 1, 3, oz - 2], "plate")]
    # Torso, helmet and visor.
    s += [shell([ox - w, 7, oz - 2], [ox + w - 1, 12, oz + 2], "armor", "frame"),
          box([ox - w + 1, 9, oz - 3], [ox + w - 2, 11, oz - 3], "plate"),
          shell([ox - 1, 13, oz - 2], [ox, 15, oz + 1], "armor", "frame"),
          box([ox - 1, 14, oz - 3], [ox, 14, oz - 3], "visor")]
    # Arms: left claw or manipulator, right weapon arm.
    ax = ox - w - 1
    s += [box([ax - 1, 8, oz - 1], [ax, 12, oz + 1], "armor"),
          box([ax - 1, 7, oz - 2], [ax, 7, oz - 1], "trim" if ba.get("claw") else "frame")]
    bx = ox + w
    s += [box([bx, 8, oz - 1], [bx + 1, 12, oz + 1], "armor")]
    kind = main_weapon(ba)
    if kind == "missile":
        s += [shell([bx, 11, oz - 3], [bx + 2, 13, oz + 1], "armor", "frame"),
              erase([bx + 1, 12, oz - 3], [bx + 1, 12, oz - 3])]
        muzzle = [bx + 1.5, 12.5, oz - 3]
    elif kind == "none":
        muzzle = None
    else:
        L = 4 if kind == "gun" else 3
        s += [box([bx, 9, oz - 1 - L], [bx, 9, oz - 2], "gun"),
              erase([bx, 9, oz - 1 - L], [bx, 9, oz - 1 - L])]
        if kind == "laser":
            s.append(box([bx, 10, oz - 2 - L + 1], [bx, 10, oz - 2 - L + 1], "visor"))
        muzzle = [bx + 0.5, 9.5, oz - 1 - L]
    if ba.get("jump_mp", 0) > 0:
        s += [shell([ox - w + 1, 8, oz + 3], [ox + w - 2, 12, oz + 4], "armor", "frame"),
              box([ox - w + 1, 7, oz + 3], [ox - w + 1, 7, oz + 4], "gun"),
              box([ox + w - 2, 7, oz + 3], [ox + w - 2, 7, oz + 4], "gun")]
    else:
        s.append(box([ox - w + 1, 9, oz + 3], [ox + w - 2, 11, oz + 3], "plate"))
    return {"name": "soldier_%d" % i, "loc": "CT", "shapes": s}, muzzle


def recipe(u: dict) -> dict:
    ba = u["battle_armor"]
    parts, muzzles = [], []
    for i in range(min(ba.get("troopers", 4), len(SLOTS))):
        p, m = trooper(SLOTS[i][0], SLOTS[i][1], ba, i)
        parts.append(p)
        if m:
            muzzles.append(m)
    return {
        "id": u["id"], "name": u["name"] + " " + u.get("model", ""), "asset_kind": "battle_armor",
        "motive": "j" if ba.get("jump_mp", 0) > 0 else "f", "voxel_size": 0.022, "subdivide": 2,
        "voxel_cap": 50000, "official_unit": u["id"], "exclusive_parts": True,
        "art_quality_revision": ART_QUALITY_BAKED, "sculpt_revision": REVISION,
        "weapon_kind": main_weapon(ba), "weapon_muzzles": muzzles,
        "materials": MATERIALS, "parts": parts,
    }


def missing() -> list:
    sys.path.insert(0, str(ROOT / "tools"))
    import pack_voxel_catalog as pack
    root = ROOT / "data/voxels"
    have = set(pack.logical_paths(root, "battle_armor"))
    out = []
    for sid in squads():
        path = root / "battle_armor" / (sid + ".json")
        if path not in have or pack.read_recipe(root, path).get("sculpt_revision") == REVISION:
            out.append(sid)
    return out


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/ba-out")
    (out / "battle_armor").mkdir(parents=True, exist_ok=True)
    ids = sys.argv[2:] or missing()
    sq = squads()
    for sid in ids:
        p = out / "battle_armor" / (sid + ".json")
        p.write_text(json.dumps(recipe(sq[sid]), indent=1) + "\n")
        print(p)
