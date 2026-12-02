"""Read a design's record sheet (data/units) into sculpt-ready weapon mounts."""
from __future__ import annotations

import glob
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_UNITS: dict | None = None
_NAMES: dict | None = None

MISSILE = ("lrm", "srm", "mrm", "atm", "mml", "arrow_iv", "thunderbolt", "rl1", "rl2", "narc", "nlrm")
SKIP = ("ams", "tag", "ecm", "c3", "probe", "laser_ams")


def _units() -> dict:
    global _UNITS, _NAMES
    if _UNITS is None:
        _UNITS = {}
        for f in sorted(glob.glob(str(ROOT / "data/units/*.json"))):
            for u in json.load(open(f)):
                _UNITS[u["id"]] = u
        _NAMES = {w["id"]: w["name"] for w in json.load(open(ROOT / "data/weapons.json"))["weapons"]}
    return _UNITS


def classify(item: str) -> list:
    """One equipment string -> zero or more gun dicts (biggest first)."""
    if item.startswith("ammo:") or "@rear" in item:
        return []
    m = re.match(r"([a-z0-9_]+)", item)
    base = m.group(1) if m else item
    count = 1
    cm = re.search(r"\*(\d+)", item)
    if cm:
        count = int(cm.group(1))
    _units()
    if base not in _NAMES:
        return []
    wid = base[2:] if base.startswith("c_") else base
    if any(s == wid or wid.endswith("_" + s) or wid == s for s in SKIP):
        return []
    g = {"id": base, "name": _NAMES[base]}
    if any(k in wid for k in MISSILE):
        nm = re.search(r"(\d+)$", wid)
        g.update(kind="missile", size=1, tubes=int(nm.group(1)) if nm else (4 if "arrow" in wid else 1))
        if "arrow" in wid:
            g["tubes"] = 4
            g["big"] = True
    elif "gauss" in wid or "hag" in wid:
        g.update(kind="cannon", size=2, length=9, brake=True, rank=9)
    elif re.search(r"(^|_)(ac|lb|ultra|rotary|hvac|proto|light_ac|improved_ac)", wid) or wid.startswith("ac"):
        cal = re.search(r"(\d+)", wid)
        c = int(cal.group(1)) if cal else 5
        g.update(kind="cannon", size=3 if c >= 20 else 2, length=8 if c >= 10 else 6, brake=c >= 10, rank=8)
    elif "ppc" in wid or "plasma" in wid or "binary" in wid:
        g.update(kind="laser", size=2, length=4 if "snub" in wid else 6,
                 rings=2 if wid.startswith(("er_", "heavy", "enhanced")) else 1, rank=7)
    elif "large" in wid:
        g.update(kind="laser", size=2, length=5, rings=1, rank=6)
    elif "rifle" in wid:
        g.update(kind="cannon", size=2, length=6, rank=5)
    elif "medium" in wid:
        g.update(kind="laser", size=1, length=3, rank=3)
    else:  # small, micro, machine guns, flamers
        g.update(kind="laser_small", size=1, length=2, rank=1)
    return [dict(g) for _ in range(count)]


def _equipment(u: dict) -> dict:
    eq = {k: list(v) for k, v in u.get("equipment", {}).items()}
    if u.get("configs"):
        for loc, items in u["configs"][0].get("equipment", {}).items():
            eq.setdefault(loc, []).extend(items)
    return eq


def _merge(guns: list) -> list:
    """Missiles of one location share a launcher box; barrels by size."""
    missiles = [g for g in guns if g["kind"] == "missile"]
    barrels = sorted([g for g in guns if g["kind"] != "missile"], key=lambda g: -g["rank"])
    out = []
    if missiles:
        m = dict(missiles[0])
        m["tubes"] = sum(x["tubes"] for x in missiles)
        out.append(m)
    # Many small lasers read as one cluster: keep at most three barrels.
    return (barrels[:2] + out) if missiles else barrels[:3]


def load_sheet(unit_id: str) -> dict:
    u = _units()[unit_id]
    eq = _equipment(u)
    guns = {loc: [] for loc in ("LA", "RA", "LT", "RT", "CT", "HD")}
    melee = {}
    jets = int(u.get("jump_mp", 0) or 0) > 0
    for loc, items in eq.items():
        for item in items:
            if item.startswith("jump_jet") or item.startswith("improved_jump_jet"):
                jets = True
            for name in ("sword", "hatchet", "mace", "claw", "retractable_blade"):
                if item.startswith(name) and loc in ("LA", "RA"):
                    melee[loc] = "sword" if name in ("sword", "retractable_blade") else "hatchet"
            if loc in guns:
                guns[loc] += classify(item)
    missing = u.get("missing_actuators") or {}
    hands = {loc: "hand" not in missing.get(loc, []) for loc in ("LA", "RA")}
    name = u["name"] + (" " + u["model"] if u.get("model") else "")
    if u.get("configs") and not u.get("model"):
        name += " " + u["configs"][0].get("model", "")
    weapons = []
    for loc in ("LA", "RA", "LT", "RT", "CT"):
        if guns[loc]:
            top = sorted(guns[loc], key=lambda g: -g.get("rank", 4))[0]
            kind = {"missile": "missile", "cannon": "cannon"}.get(top["kind"], "laser")
            weapons.append({"kind": kind, "label": top["name"], "locs": [loc]})
    return {
        "unit": unit_id, "name": name.strip(),
        "arms": {"LA": _merge(guns["LA"]), "RA": _merge(guns["RA"])},
        "torso": {loc: _merge(guns[loc]) for loc in ("LT", "RT", "CT")},
        "hands": hands, "melee": melee, "jets": jets, "weapons": weapons,
    }
