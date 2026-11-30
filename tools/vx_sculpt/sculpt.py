"""Per-chassis sculpts: every part of a 'Mech drawn from its own references.

Each chassis lives in tools/vx_sculpt/chassis/<id>.py and defines
  UNIT       the data/units design the model shows
  VOXEL_SIZE metres per cell (heavy 'Mechs ~0.062)
  SUBDIVIDE  fine-model split (default 3; 2 keeps a finely drawn coarse grid
             under the 200k-cell budget)
  FEATURES   what the references show, written before sculpting; the review
             sheet (tools/capture_assemblies.gd) prints them for checking
  LEGS       "plantigrade" or "digitigrade"
  REFERENCES paths of the images the sculpt was drawn from
  VARIANTS   optional unit ids drawn as overlays from their own sheets
  parts(sheet) -> (parts, muzzles)
There is no default body: the module draws torso, head, arms, legs and
weapons itself. This file only supplies helpers and writes the recipe in the
same format as biped.py, so the rig, damage and tests treat it alike.

python3 tools/vx_sculpt/sculpt.py /tmp/out war_dog
"""
from __future__ import annotations

import importlib
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from biped import ART_QUALITY_BAKED, MATERIALS, mirror_shapes, rrect  # noqa: E402
from vx_shapes import box, erase, loft  # noqa: E402,F401
from vx_weapons import load_sheet  # noqa: E402

REVISION = "chassis-sculpt-20261130"
CHASSIS = ["war_dog", "naginata", "hellstar", "fire_falcon", "grand_crusader", "o_bakemono", "bombardier", "patriot", "osiris", "komodo", "hunchback", "urbanmech", "king_crab", "summoner", "wolf_trap", "albatross", "alfar", "apollo", "arctic_wolf", "argus", "avatar", "bandersnatch", "bane", "battle_cobra", "battle_hawk", "behemoth", "black_lanner", "blade", "bombard", "brigand", "cerberus", "cestus", "champion", "cobra", "cossack", "cougar", "cronus", "daedalus", "daikyu", "daimyo", "dart", "dragon_fire", "dragoon", "duan_gung", "eagle", "ebon_jaguar", "eisenfaust", "enfield", "enforcer_iii", "eris", "excalibur", "exhumer", "falcon", "falcon_hawk", "falconer", "fireball", "galahad", "gallowglas", "garm", "gladiator", "glass_spider", "grand_dragon", "gravedigger", "griffin_iic", "grim_reaper", "gunsmith", "ha_otoko", "hammerhands", "hatamoto_hi", "hatamoto_kaze", "hatamoto_ku", "hatamoto_mizo", "hellspawn", "hercules", "hermes", "hermes_iii", "hermit_crab", "highlander_iic", "hollander", "hornet", "hound", "huntsman", "hussar", "imp", "initiate"]


def part(name, loc, shapes, parent=None, pivot=(0, 0, 0), joint=None):
    p = {"name": name, "loc": loc, "pivot": list(pivot), "shapes": shapes}
    if parent:
        p["parent"] = parent
    if joint:
        p["joint"] = joint
    return p


def mirrored(p):
    """Right-side twin of a left-side part (x -> -x-1, l -> r in names)."""
    flip = {"l": "r", "L": "R"}
    q = dict(p)
    q["name"] = flip.get(p["name"][0], p["name"][0]) + p["name"][1:]
    q["loc"] = flip.get(p["loc"][0], p["loc"][0]) + p["loc"][1:]
    if p.get("parent") and p["parent"][0] in "lL":
        q["parent"] = flip[p["parent"][0]] + p["parent"][1:]
    q["pivot"] = [-p["pivot"][0], p["pivot"][1], p["pivot"][2]]
    q["shapes"] = mirror_shapes(p["shapes"])
    return q


def circle(cx, cv, rx, rv=None, n=16):
    """Smooth n-point ellipse around (cx, cv): sections for round lofts."""
    rv = rx if rv is None else rv
    return [(cx + rx * math.sin(2 * math.pi * i / n), cv - rv * math.cos(2 * math.pi * i / n)) for i in range(n)]


def ring(cx, cy, r, rv=None):
    """Round section in (x, y) for z-lofts (barrels, cones, round pods)."""
    return circle(cx, cy, r, rv)


def disc(cx, cz, r, rv=None):
    """Round section in (x, z) for y-lofts (limbs, domes, feet)."""
    return circle(cx, cz, r, rv)


def ball(cx, cy, cz, r, mat="armor", squash=1.0):
    """Sphere (or squashed ellipsoid) as a y-loft, one section per layer."""
    lo, hi = int(math.floor(cy - r * squash)), int(math.ceil(cy + r * squash))
    secs = []
    for y in range(lo, hi + 1):
        t = min(1.0, abs(y + 0.5 - cy) / (r * squash))
        rr = r * math.sqrt(max(0.0, 1 - t * t))
        if rr >= 1.2:  # thinner caps only leave a nub
            secs.append((y, disc(cx, cz, rr)))
    return loft("y", secs, mat)


def yloft(mat, secs):
    """secs: (y, cx, hw, front, rear, chamfer) -> y-loft of chamfered outlines."""
    return loft("y", [(y, rrect(hw, f, r, c, cx)) for y, cx, hw, f, r, c in secs], mat)


def zloft(mat, secs):
    """secs: (z, cx, cy, hw, hh, chamfer) -> z-loft of chamfered outlines in (x, y)."""
    return loft("z", [(z, [(u, v + cy) for u, v in rrect(hw, hh, hh, c, cx)])
                      for z, cx, cy, hw, hh, c in secs], mat)


def tube(cx, cy, z_back, z_front, r, mat="gun", bore=1):
    """Round barrel along -z with an open bore at the muzzle; (shapes, muzzle).
    The bore is the cell column at the centre, `bore` cells deep."""
    shapes = [loft("z", [(z_front, ring(cx, cy, r)), (z_back, ring(cx, cy, r))], mat)]
    bx, by = int(math.floor(cx)), int(math.floor(cy))
    shapes.append(erase([bx, by, z_front], [bx, by, z_front + bore - 1]))
    return shapes, [bx + 0.5, by + 0.5, float(z_front)]


def tube_box(x0, y0, z_face, cols, rows, depth, mat="armor"):
    """Launcher box with cols x rows open tubes on its front face, one-cell
    walls between; (shapes, muzzle at the middle tube)."""
    w, h = 2 * cols + 1, 2 * rows + 1
    shapes = [box([x0, y0, z_face], [x0 + w - 1, y0 + h - 1, z_face + depth - 1], mat)]
    for c in range(cols):
        for r in range(rows):
            x, y = x0 + 1 + 2 * c, y0 + 1 + 2 * r
            shapes.append(erase([x, y, z_face], [x, y, z_face]))
    return shapes, [x0 + 1.5 + 2 * (cols // 2), y0 + 1.5 + 2 * (rows // 2), float(z_face)]


def xdrum(x0, x1, cy, cz, r, mat="armor"):
    """Cylinder lying along x (hip drums, axles) from x0 to x1 (continuous)."""
    lo, hi = int(math.floor(cy - r)), int(math.ceil(cy + r))
    secs = []
    for y in range(lo, hi + 1):
        t = min(1.0, abs(y + 0.5 - cy) / r)
        h = r * math.sqrt(max(0.0, 1 - t * t))
        if h >= 0.8:
            secs.append((y, [(x0, cz - h), (x1, cz - h), (x1, cz + h), (x0, cz + h)]))
    return loft("y", secs, mat)


def barrel(x0, y0, z_back, z_front, size, mat="gun"):
    """Straight barrel along -z with its bore drilled open at the muzzle;
    returns (shapes, muzzle point)."""
    shapes = [box([x0, y0, z_front], [x0 + size - 1, y0 + size - 1, z_back], mat),
              erase([x0, y0, z_front], [x0 + size - 1, y0 + size - 1, z_front + (1 if size > 1 else 0)])]
    if size > 1:  # keep a ring wall: drill only the centre of big barrels
        shapes[-1] = erase([x0, y0, z_front], [x0 + size - 2, y0 + size - 2, z_front + 1])
    return shapes, [x0 + size / 2.0, y0 + size / 2.0, float(z_front)]


def _strict(shape):
    """Lofts with strictly ascending stations: a repeated station starts a
    new loft, and a one-layer slab closes onto a point one layer up."""
    if "loft" not in shape:
        return [shape]
    secs = sorted(shape["loft"]["sections"], key=lambda s: s["at"])
    runs, cur = [], [secs[0]]
    for sec in secs[1:]:
        if sec["at"] == cur[-1]["at"]:
            runs.append(cur)
            cur = [sec]
        else:
            cur.append(sec)
    runs.append(cur)
    out = []
    for run in runs:
        if len(run) == 1:
            poly = run[0]["polygon"]
            cu = round(sum(q[0] for q in poly) / len(poly)) * 1.0
            cv = round(sum(q[1] for q in poly) / len(poly)) * 1.0
            run = run + [{"at": run[0]["at"] + 1, "polygon": [[cu, cv]] * len(poly)}]
        out.append({**shape, "loft": {**shape["loft"], "sections": run}})
    return out


def strict_parts(parts):
    for p in parts:
        p["shapes"] = [q for s in p["shapes"] for q in _strict(s)]
    return parts


def lift(parts, dy, muzzles=None):
    """Move whole parts (and their muzzles) up by dy cells (dy an int)."""
    for p in parts:
        p["pivot"] = [p["pivot"][0], p["pivot"][1] + dy, p["pivot"][2]]
        for sh in p["shapes"]:
            for k in ("box", "erase", "shell"):
                if k in sh:
                    sh[k] = [[a[0], a[1] + dy, a[2]] for a in sh[k]]
            if "loft" in sh:
                for sec in sh["loft"]["sections"]:
                    if sh["loft"]["axis"] == "y":
                        sec["at"] += dy
                    else:
                        sec["polygon"] = [[u, round(v + dy, 3)] for u, v in sec["polygon"]]
    for k, m in (muzzles or {}).items():
        if m:
            muzzles[k] = [m[0], m[1] + dy, m[2]]
    return parts


def recipe(mod, sheet, high):
    parts, muzzles = mod.parts(sheet)
    parts = strict_parts(parts)
    sid = mod.__name__.split(".")[-1]
    names = [p["name"] for p in parts]
    assemblies = [n for n in getattr(mod, "ASSEMBLIES", []) if n in names]
    return {
        "id": sid if high else sid + "_shape",
        "name": sheet["name"] if high else sheet["name"] + " - silhouette",
        "unit": sheet["unit"],
        "voxel_size": mod.VOXEL_SIZE,
        "subdivide": getattr(mod, "SUBDIVIDE", 3) if high else 1,
        "legs": mod.LEGS,
        "punch": bool(sheet["hands"]["LA"] or sheet["hands"]["RA"]),
        "exclusive_parts": True,
        "art_quality_revision": ART_QUALITY_BAKED,
        "sculpt_revision": REVISION,
        "signature": mod.SIGNATURE,
        "features": mod.FEATURES,
        "proportions": getattr(mod, "PROPORTIONS", {}),
        "materials": MATERIALS,
        "muzzles": muzzles,
        "weapons": sheet["weapons"],
        "assemblies": assemblies,
        "parts": parts,
    }


ERASE_ALL = erase([-80, -10, -80], [80, 90, 80])


def variant(mod, base_sheet, sheet):
    """Overlay that redraws the parts a variant's own sheet changes. The
    module's parts(sheet) draws each weapon from the sheet it is given."""
    base = {p["name"]: p for p in recipe(mod, base_sheet, True)["parts"]}
    var = recipe(mod, sheet, True)
    overlays = [{"part": p["name"], "shapes": [ERASE_ALL] + p["shapes"]}
                for p in var["parts"] if p["name"] in base and p["shapes"] != base[p["name"]]["shapes"]]
    names = {p["name"] for p in var["parts"]}
    if names != set(base):
        raise ValueError("%s: variant %s changes the part list" % (mod.__name__, sheet["unit"]))
    sid = mod.__name__.split(".")[-1]
    return {"source": "res://data/voxels/%s.json" % sid, "unit": sheet["unit"], "id": sheet["unit"],
            "name": sheet["name"], "sculpt_revision": REVISION, "muzzles": var["muzzles"],
            "weapons": sheet["weapons"], "punch": var["punch"], "part_overlays": overlays}


def write(out_dir, only=None):
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for sid in CHASSIS:
        if only and sid not in only:
            continue
        mod = importlib.import_module("chassis." + sid)
        sheet = load_sheet(mod.UNIT)
        for high in (False, True):
            r = recipe(mod, sheet, high)
            path = out_dir / ((sid if high else sid + "_shape") + ".json")
            path.write_text(json.dumps(r, indent=1) + "\n")
            written.append(path)
        for unit in getattr(mod, "VARIANTS", []):
            path = out_dir / (unit + ".json")
            path.write_text(json.dumps(variant(mod, sheet, load_sheet(unit)), indent=1) + "\n")
            written.append(path)
    return written


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/sculpt-out")
    for f in write(out, set(sys.argv[2:]) or None):
        print(f)
