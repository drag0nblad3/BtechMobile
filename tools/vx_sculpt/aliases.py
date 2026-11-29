"""Designs that are visually an existing chassis get a small manifest that
reuses that sculpt, keyed by the design's sprite name so UnitVoxels finds it.

    python3 tools/vx_sculpt/aliases.py /tmp/alias-out
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# sprite -> (existing recipe, representative design)
ALIASES = {
    "atlas_ii": ("atlas_voxel.json", "atlas_ii_as7dh_kerensky", "Atlas II AS7-D-H (Kerensky)"),
    "phoenix_hawk_iic": ("phoenix_hawk.json", "phoenix_hawk_iic_9", "Phoenix Hawk IIC 9"),
    "warhammer_iic": ("warhammer.json", "warhammer_iic_2", "Warhammer IIC 2"),
    "rifleman_iic": ("rifleman.json", "rifleman_iic_2", "Rifleman IIC 2"),
    "katana_crockett": ("katana.json", "katana_crockett_crk50032", "Katana (Crockett) CRK-5003-2"),
}


def read(logical: str) -> dict:
    out = Path("/tmp") / ("_alias_" + logical)
    subprocess.run([sys.executable, str(ROOT / "tools/pack_voxel_catalog.py"), "extract", logical,
                    "--output", str(out)], check=True, capture_output=True, cwd=ROOT)
    return json.loads(out.read_text())


def build(sprite: str) -> dict:
    base, unit, name = ALIASES[sprite]
    src = read(base)
    if "source" in src:
        # The loader resolves one source level: copy the overlay, keep its base.
        out = dict(src)
    else:
        out = {"source": "res://data/voxels/" + base}
    out.update({"id": sprite, "unit": unit, "name": name, "alias_of": base,
                "sculpt_revision": "alias-existing-chassis-20261129"})
    return out


if __name__ == "__main__":
    d = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/alias-out")
    d.mkdir(parents=True, exist_ok=True)
    for sprite in ALIASES:
        p = d / (sprite + ".json")
        p.write_text(json.dumps(build(sprite), indent=1) + "\n")
        print(p)
