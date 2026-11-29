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
    biped("hunchback", "hunchback_hbk4g", 50, hip_y=15, subdivide=2,
          torso={"w": 8, "front": 5, "rear": 4, "profile": CHESTY, "ct_half": 4},
          head={"style": "dome", "w": 3, "h": 3, "d": 5, "sink": 2},
          hunch={"loc": "RT", "w": 6, "h": 9, "sink": 3, "back": 4},
          arms={"upper": 5, "fore": 6},
          legs={"x": 5, "thigh": 3, "shin": 3, "foot": 5, "knee_y": 8},
          variants=["hunchback_hbk5m", "hunchback_hbk5sg"],
          signature="stocky medium with the huge AC/20 hunch over its right shoulder"),
    biped("urbanmech", "urbanmech_umr60", 30, hip_y=11, leg_scale=1.0,
          torso={"w": 7, "front": 6, "rear": 6, "profile": CAN, "ct_half": 3, "chamfer": 4.5, "vents": False},
          head={"style": "dome", "w": 5, "h": 2, "d": 9, "sink": 1, "antenna": 2, "grow": 0},
          arms={"type_r": "pod", "pod_len": 9, "pod_h": 4, "upper": 4, "fore": 4, "w": 2, "fore_w": 3,
                "pad": [3, 2, 3], "drop": 3},
          legs={"x": 3, "thigh": 2, "shin": 2, "foot": 5, "knee_y": 6},
          variants=["urbanmech_umaiv", "urbanmech_umr60l", "urbanmech_umr68", "urbanmech_umr69",
                    "urbanmech_umr70", "urbanmech_umr80", "urbanmech_umr93"],
          signature="squat round 'trash can' body on stubby legs, autocannon right arm"),
    biped("king_crab", "king_crab_kgc0000", 100, hip_y=13, leg_scale=1.05,
          torso={"w": 12, "front": 8, "rear": 7, "profile": BOXY, "ct_half": 5, "lean": 1},
          head={"style": "box", "w": 3, "h": 2, "d": 4, "sink": 3, "grow": 0},
          arms={"type": "claw", "upper": 4, "w": 3, "fore_w": 3, "claw_h": 7, "pad": [4, 3, 4], "drop": 3},
          legs={"x": 7, "thigh": 4, "shin": 3, "foot": 7, "knee_y": 8},
          variants=["king_crab_kgc000"],
          signature="wide low assault with two huge crab-claw arms around its AC/20s"),
    biped("summoner", "summoner", 70, hip_y=17,
          torso={"w": 9, "front": 6, "rear": 4, "profile": TAPER, "lean": 2, "ct_half": 4},
          head={"style": "wedge", "w": 3, "h": 3, "d": 6, "sink": 2},
          arms={"type": "pod", "pod_len": 11, "pod_h": 4, "fore_w": 3, "upper": 5},
          legs={"type": "digitigrade", "x": 5, "thigh": 3, "shin": 3, "foot": 6, "knee_y": 10},
          rack_depth=8, drum=True,
          signature="forward-leaning Clan heavy with a missile box on its left shoulder and a PPC gun arm"),
]

if __name__ == "__main__":
    from biped import write
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/classic-out")
    for f in write(out, SPECS, set(sys.argv[2:]) or None):
        print(f)
