"""Rebuilt classic chassis whose old models lost their defining feature
(hunch, crab claws, trash-can body, shoulder launcher).
Same generator as the record-sheet bipeds (biped.py), shaped by hand here.

    python3 tools/vx_sculpt/classic_specs.py /tmp/classic-out [chassis ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from biped_specs import biped, BOXY, CHESTY, TAPER  # noqa: E402

CAN = [(0, 0.92, 0.92, 0.92), (2, 1.0, 1.0, 1.0), (10, 1.0, 1.0, 1.0), (12, 0.88, 0.88, 0.88)]

SPECS = [
    # hunchback is sculpted by hand: tools/vx_sculpt/chassis/hunchback.py
    # urbanmech is sculpted by hand: tools/vx_sculpt/chassis/urbanmech.py
    # king_crab is sculpted by hand: tools/vx_sculpt/chassis/king_crab.py
    # summoner is sculpted by hand: tools/vx_sculpt/chassis/summoner.py
]

if __name__ == "__main__":
    from biped import write
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/classic-out")
    for f in write(out, SPECS, set(sys.argv[2:]) or None):
        print(f)
