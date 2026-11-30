"""Record-sheet-driven biped 'Mech sculpts for chassis that had no model.

Each chassis gets a style (torso, head, shoulders, legs) in biped_specs.py;
its weapons are placed from the design's own record sheet (data/units):
arm guns, missile boxes with one cut tube per launcher slot group, dorsal or
chest barrels, jump jets, hands only where the sheet has hand actuators.

    python3 tools/vx_sculpt/biped.py /tmp/biped-out [chassis ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vx_shapes import box, shell, erase, loft, surface_band, mirror_x, ellipse  # noqa: E402
from vx_weapons import classify  # noqa: E402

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
REVISION = "biped-record-sheet-sculpt-20261129"


def rrect(hw, front, rear, chamfer, cx=0.0):
    """Chamfered rectangle outline in (x, z), 8 vertices, symmetric about cx."""
    c = min(chamfer, hw * 0.9, (front + rear) * 0.45)
    return [(cx - hw + c, -front), (cx + hw - c, -front), (cx + hw, -front + c), (cx + hw, rear - c),
            (cx + hw - c, rear), (cx - hw + c, rear), (cx - hw, rear - c), (cx - hw, -front + c)]


def mirror_shapes(shapes):
    out = []
    for s in shapes:
        s = dict(s)
        for k in ("box", "shell", "erase"):
            if k in s:
                s[k] = mirror_x(s[k])
        if "loft" in s:
            s["loft"] = {"axis": s["loft"]["axis"], "sections": [
                {"at": sec["at"], "polygon": [[-u, v] for u, v in reversed(sec["polygon"])]}
                for sec in s["loft"]["sections"]]}
        out.append(s)
    return out


# --- Torso ----------------------------------------------------------------

def torso_sections(st):
    t = st["torso"]
    y0 = st["hip_y"]
    out = []
    top = t["profile"][-1][0]
    lean = t.get("lean", 0.0)
    for dy, sw, sf, sr in t["profile"]:
        shift = lean * dy / top  # forward hunch: upper sections slide toward -z
        if t.get("round"):  # egg / barrel bodies: elliptical sections
            poly = ellipse(t["w"] * sw, t["front"] * sf, t["rear"] * sr, t.get("beak", 0.0))
        else:
            poly = rrect(t["w"] * sw, t["front"] * sf, t["rear"] * sr, t.get("chamfer", 2.5))
        out.append((y0 + dy, [(x, z - shift) for x, z in poly]))
    return out


def torso_parts(st, sheet):
    t = st["torso"]
    y0 = st["hip_y"]
    y1 = y0 + t["profile"][-1][0]
    half = t["ct_half"]
    big = 60
    secs = torso_sections(st)
    core = [(at, [(x * 0.6, z * 0.6) for x, z in poly]) for at, poly in secs[1:-1]]
    body = [loft("y", secs, "armor"), loft("y", core, "frame")]
    ct = {"name": "ct", "loc": "CT", "pivot": [0, y0, 0], "shapes": body + [
        erase([-big, y0 - 2, -big], [-half - 1, y1 + 2, big]),
        erase([half, y0 - 2, -big], [big, y1 + 2, big]),
        # Chest plate and waist band.
        box([-half + 1, y0 + 2, -t["front"]], [half - 2, y1 - 2, -t["front"]], "plate"),
        box([-half, y0, -t["front"] + 1], [half - 1, y0, t["rear"] - 1], "recess"),
        # Pelvis block the hips hang from.
        shell([-st["legs"]["x"] + 1, y0 - 3, -2], [st["legs"]["x"] - 2, y0 - 1, 2], "armor", "frame"),
        # Collar plate behind the cockpit.
        box([-half + 1, y1 - 1, -1], [half - 2, y1 + 1, t["rear"] - 2], "plate"),
    ]}
    stk = st.get("stacks")
    if stk:
        for sx_ in (-half + 1, half - 3):
            ct["shapes"] += [box([sx_, y1 - 3, t["rear"] - 2], [sx_ + 1, y1 + stk["h"], t["rear"] - 1], "frame"),
                             box([sx_, y1 + stk["h"] + 1, t["rear"] - 2], [sx_ + 1, y1 + stk["h"] + 1, t["rear"] - 1], "recess")]
    if t.get("vents", True):
        for i in range(3):
            ct["shapes"].append(box([-half + 2, y0 + 3 + 2 * i, t["rear"] - 1],
                                    [half - 3, y0 + 3 + 2 * i, t["rear"] - 1], "recess"))
    lt = {"name": "lt", "loc": "LT", "parent": "ct", "pivot": [0, y0, 0], "shapes": body + [
        erase([-half, y0 - 2, -big], [big, y1 + 2, big]),
        box([-t["w"] + 1, y1 - 3, -t["front"] + 2], [-half - 2, y1 - 3, t["rear"] - 2], "plate"),
    ]}
    col = t.get("column")
    if col:  # leg housing rising up the flank to the shoulder (War Dog): arms hang outside it
        cw, cd = col["w"], col["d"]
        x0, x1 = -t["w"] - cw - 1, -t["w"] - 2  # a slot separates it from the torso
        lt["shapes"] += [shell([x0, y0 - col.get("down", 3), -cd], [x1, y1 - 1, cd - 1], "armor", "frame"),
                         erase([x0, y1 - 1, -cd], [x0, y1 - 1, cd - 1]),          # chamfered top edge
                         box([x0 - 1, y0 + 1, -cd + 1], [x0 - 1, y1 - 3, cd - 2], "plate"),
                         box([x1, y0 + 1, 0], [-t["w"] + 2, y1 - 2, cd - 1], "frame")]  # web behind the slot
        lt["shapes"] += [box([x0 + 1, y1, -cd + 1], [x1, y1 + col.get("rise", 0), cd - 2], "armor")] if col.get("rise") else []
    rt = {"name": "rt", "loc": "RT", "parent": "ct", "pivot": [0, y0, 0],
          "shapes": mirror_shapes(lt["shapes"])}
    hb = hunch_box(st)
    if hb:
        lo, hi, side = hb
        (rt if side == "RT" else lt)["shapes"] += [
            shell(lo, hi, "armor", "frame"),
            box([lo[0] + 1, hi[1] + 1, lo[2] + 3], [hi[0] - 1, hi[1] + 1, hi[2] - 2], "plate"),
            box([lo[0], lo[1] + 2, hi[2]], [hi[0], hi[1] - 2, hi[2]], "recess")]
    return [ct, lt, rt]


def hunch_box(st):
    """The housing a hunch-backed chassis carries its big gun in: a tall box
    over one shoulder, reaching back past the torso. Returns (lo, hi, loc)."""
    hn = st.get("hunch")
    if not hn:
        return None
    t = st["torso"]
    top = st["hip_y"] + t["profile"][-1][0]
    x0 = t["ct_half"] - 1
    lo = [x0, top - hn.get("sink", 4), -t["front"] + hn.get("z", 1)]
    hi = [x0 + hn["w"] - 1, top + hn["h"] - hn.get("sink", 4), t["rear"] + hn.get("back", 3)]
    if hn.get("loc", "RT") == "LT":
        lo, hi = [-hi[0] - 1, lo[1], lo[2]], [-lo[0] - 1, hi[1], hi[2]]
    return lo, hi, hn.get("loc", "RT")


# --- Head -----------------------------------------------------------------

def head_parts(st):
    h = st["head"]
    t = st["torso"]
    top = st["hip_y"] + t["profile"][-1][0]
    # Cockpit straddles the torso top and juts past the chest so the face reads.
    y0 = top - h["h"] // 2 - h.get("sink", 1) + 1 + h.get("y", 0)
    y1 = y0 + h["h"]
    zf = -t["front"] - int(t.get("lean", 0)) - 1 + h.get("z", 0)
    hw, d = h["w"] + h.get("grow", 1), h["d"] + h.get("grow", 1)
    style = h.get("style", "dome")
    f, r = -zf, zf + d  # rrect distances: front edge at z=-f, rear at z=+r
    if style == "wedge":
        nose = [(x, z - 2 if z < 0 and abs(x) < hw * 0.5 else z) for x, z in rrect(hw, f, r, 1.0)]
        secs = [(y0, nose), (y1, rrect(hw - 1, f - 1, r - 1, 1.0))]
    elif style == "box":
        secs = [(y0, rrect(hw, f, r, 0.6)), (y1, rrect(hw, f, r, 0.6))]
    elif style == "skull":
        secs = [(y0, rrect(hw - 1, f - 1, r, 1.5)), (y0 + 2, rrect(hw, f, r, 1.5)),
                (y1, rrect(hw - 1, f - 1, r - 1, 2.0))]
    else:  # dome
        secs = [(y0, rrect(hw, f, r, 1.5)), (y1 - 1, rrect(hw, f, r, 1.5)),
                (y1, rrect(hw - 1.5, f - 1, r - 1.5, 1.5))]
    if style == "wedge":
        zf -= 2
    gy = y0 + max(1, h["h"] // 2)
    shapes = [loft("y", secs, "armor")]
    band_poly = None
    for at, poly in secs:
        if at <= gy:
            band_poly = poly
    shapes += surface_band(band_poly, gy, "glow", int(zf) + max(2, d // 2))
    if style == "skull":
        shapes += surface_band(band_poly, gy - 1, "recess", int(zf))
    if h.get("antenna"):
        ax, az = hw - 2, int(zf) + d - 3
        shapes.append(box([ax, y1, az], [ax, y1 + 3, az], "frame"))
        if h["antenna"] == 2:
            shapes.append(box([-ax - 1, y1, az], [-ax - 1, y1 + 3, az], "frame"))
    return [{"name": "hd", "loc": "HD", "parent": "ct", "pivot": [0, y0, int(zf) + d // 2],
             "shapes": shapes}]


# --- Arms -----------------------------------------------------------------

def _pauldron(sx, sy, pad):
    """Rounded shoulder armour that slopes up toward the torso, not a cube."""
    hw = pad[0] / 2.0 + 0.5
    cx = sx - 1 - hw + 0.5
    f, r = pad[2] + 0.5, pad[2] - 0.5
    y0, y1 = sy - 1, sy + pad[1] - 1
    secs = [(y0, rrect(hw, f, r, 1.2, cx)), (y1, rrect(hw - 1.0, f - 1.0, r - 1.0, 1.2, cx + 0.8))]
    if pad[1] >= 3:
        secs.insert(1, (y0 + 1, rrect(hw, f, r, 1.2, cx)))
    return [loft("y", secs, "plate"), box([sx - 2, sy - 1, -1], [sx - 1, sy, 0], "frame")]


def arm_parts(st, sheet, side):
    """Shoulder pad, upper arm, forearm with fist or guns, for one side."""
    a = {**st["arms"], **st["arms"].get("side_" + side, {})}  # per-side overrides
    t = st["torso"]
    y_top = st["hip_y"] + t["profile"][-1][0]
    sy = y_top - a.get("drop", 2)
    sx = -int(t["w"]) - 1 - max(0, t.get("column", {}).get("w", 0) - 1)  # shoulder sunk into a leg housing
    loc = "LA" if side == "l" else "RA"
    guns = sheet["arms"][loc]
    if a.get("gun_len"):  # barrels reaching well past the housing
        guns = [{**g, "length": g["length"] + a["gun_len"]} for g in guns]
    hand = sheet["hands"][loc]
    uw = a.get("w", 2)
    ul = a.get("upper", 6)
    fl = a.get("fore", 7)
    pad = a.get("pad", [4, 3, 4])
    if a.get("type_" + side, a.get("type")) == "none":
        return _flank_pod(st, sheet, side, sx, sy, guns)
    up = {"name": "la", "loc": "LA", "parent": "lt", "pivot": [sx, sy, 0], "joint": "shoulder",
          "shapes": [
              box([sx - 1, sy - 1, -1], [sx, sy + 1, 1], "joint"),
              *_pauldron(sx, sy, pad),
              shell([sx - 1 - uw * 2 + 1, sy - ul, -uw], [sx - 2, sy - 1, uw - 1], "armor", "frame"),
          ]}
    reach = a.get("reach", 0)
    if reach:
        # Upper arm angled forward: stepped slabs, each one cell further out
        # front, so the elbow (and the weapon) sits ahead of the shoulder.
        up["shapes"].pop()
        n = reach + 1
        for i in range(n):
            ya, yb = sy - 1 - (ul * i) // n, sy - (ul * (i + 1)) // n
            up["shapes"].append(box([sx - 1 - uw * 2 + 1, yb, -uw - i], [sx - 2, ya, uw - 1 - i], "armor"))
    ex = sx - uw - 1
    ey = sy - ul
    fore_shapes = [box([ex - 1, ey - 1, -1], [ex + 1, ey, 1], "joint")]
    fw = a.get("fore_w", uw + 1)
    kind = a.get("type_" + side, a.get("type", "auto"))
    if kind == "auto":
        kind = "fist" if hand else ("pod" if guns else "fist")
    muzzle = None
    gun_shapes = []
    if kind == "pod":
        # Forearm swings forward: a long horizontal weapon housing.
        pl = a.get("pod_len", 10)
        y1 = ey - 1 + a.get("pod_rise", 0)  # a raised launcher box reaches above the elbow
        y0 = y1 - a.get("pod_h", 4) + 1
        x1, x0 = ex + fw - 1, ex - fw + 1
        if a.get("round_pod"):
            # Cylindrical housing (Clan gun arms): octagonal loft along z,
            # flared into a collar at the muzzle end.
            hw, hh = (x1 - x0 + 1) / 2.0, (y1 - y0 + 1) / 2.0
            cx, cy = (x0 + x1 + 1) / 2.0, (y0 + y1 + 1) / 2.0
            def ring(d):
                return [(u, v + cy) for u, v in rrect(hw + d, hh + d, hh + d, min(hw, hh) * 0.7, cx)]
            zf = -pl + 3
            fore_shapes += [loft("z", [(zf, ring(0.1)), (zf + 2, ring(0.1)), (zf + 3, ring(-0.4)),
                                       (2, ring(-0.4)), (3, ring(-1.0))], "armor"),
                            box([x0 + 1, y0 + 1, zf + 1], [x1 - 1, y1 - 1, 2], "frame"),
                            box([x0 + 1, y1 + 1, zf + 4], [x1 - 1, y1 + 1, 0], "plate")]
        else:
            fore_shapes += [shell([x0, y0, -pl + 3], [x1, y1, 3], "armor", "frame"),
                            box([x0 + 1, y1 + 1, -pl + 5], [x1 - 1, y1 + 1, 1], "plate")]
        if a.get("cluster"):
            gun_shapes, muzzle = cluster_face(x0, x1, y0, y1, -pl + 3, a.get("cluster_len", 3),
                                              a.get("cluster_mat", "gun"), a.get("cluster_n"))
        else:
            gun_shapes, muzzle = gun_face(guns, x0, x1, y0, y1, -pl + 3)
        mount = _mount(x0, x1, y0, y1, -pl + 3)
        if a.get("round_pod"):  # round the mantlet's corners to match
            for ex_ in (x0, x1):
                for ey_ in (y0, y1):
                    mount.append(erase([ex_, ey_, -pl + 3], [ex_, ey_, -pl + 3]))
        gun_shapes = mount + gun_shapes
    elif kind == "claw":
        # Crab claw: a heavy wrist and two jaws reaching forward, the gun
        # sitting in the gap between them.
        ch = a.get("claw_h", 7)
        y1, y0 = ey - 1, ey - ch
        x1, x0 = ex + fw - 1, ex - fw + 1
        gl = max([g.get("length", 3) for g in guns] or [3])
        cl = a.get("claw_len", gl + 3)
        gy0, gy1 = y0 + 2, y1 - 2
        fore_shapes += [shell([x0, y0, -4], [x1, y1, 3], "armor", "frame"),
                        box([x0, gy1 + 1, -4 - cl], [x1, y1, -5], "armor"),
                        box([x0, y0, -4 - cl], [x1, gy0 - 1, -5], "armor"),
                        box([x0 + 1, y1 + 1, -cl], [x1 - 1, y1 + 1, -6], "plate"),
                        box([x0, gy1, -4 - cl], [x1, gy1, -3 - cl], "trim"),
                        box([x0, gy0, -4 - cl], [x1, gy0, -3 - cl], "trim")]
        if guns:
            g, muzzle = gun_face(guns, x0, x1, gy0 + 1 if gy1 - gy0 > 3 else gy0, gy1, -4)
            gun_shapes = _mount(x0, x1, gy0, gy1, -4) + g
    else:
        if a.get("hang"):  # arms hanging straight (reference shows it): weapons point down the arm
            return _hanging_arm(a, side, loc, up, fore_shapes, guns, kind, ex, ey, fw, fl)
        # Elbow always bent (Tyler): the forearm points forward from the
        # elbow, so weapons run along it instead of jutting off a hanging arm.
        fh = a.get("fore_h", 2 * fw)
        y1, y0 = ey - 1, ey - fh
        x1, x0 = ex + fw - 1, ex - fw + 1
        zf = -fl  # front face of the forearm
        fore_shapes += [shell([x0, y0, zf], [x1, y1, fw - 1], "armor", "frame"),
                        box([x0 - 1, y0 + 1, zf + 1], [x1 + 1, y0 + 1, fw - 2], "plate")]
        if kind == "fist":  # hand on the end of the forearm
            fore_shapes += [box([x0, y0, zf - 2], [x1, y1 - 1, zf - 1], "frame"),
                            box([x0, y0, zf - 3], [x1, y0 + 1, zf - 3], "joint")]
        if guns and kind == "fist":
            # Weapon strapped along the outside of the forearm, firing past the hand.
            gx1, gx0 = x0 - 1, x0 - 3
            gy0, gy1 = y0 + 1, y1
            gun_shapes = [shell([gx0, gy0, zf + 1], [gx1, gy1, fw - 2], "armor", "frame")]
            g, muzzle = gun_face(guns, gx0, gx1, gy0, gy1, zf + 1)
            gun_shapes += g
        elif guns:
            g, muzzle = gun_face(guns, x0, x1, y0, y1, zf)
            gun_shapes = _mount(x0, x1, y0, y1, zf) + g
    melee = sheet["melee"].get(loc)
    if melee and kind not in ("pod", "claw"):
        mx = (x0 + x1) // 2
        hz = zf - 2  # the hand
        if melee == "sword" and a.get("sword") == "up":  # held upright in the fist
            fore_shapes += [box([mx, y0 + 1, hz - 2], [mx, y1 - 1, hz - 1], "frame"),
                            box([mx - 1, y1, hz - 2], [mx + 1, y1, hz - 1], "plate"),     # guard
                            box([mx, y1 + 1, hz - 2], [mx, y1 + 13, hz - 2], "trim"),     # blade
                            box([mx, y1 + 1, hz - 1], [mx, y1 + 12, hz - 1], "plate")]
        elif melee == "sword":
            fore_shapes += [box([mx, y0 + 1, hz - 2], [mx, y1 - 1, hz - 1], "frame"),
                            box([mx, y0 + 1, hz - 14], [mx, y0 + 2, hz - 3], "trim"),
                            box([mx, y0 + 3, hz - 13], [mx, y0 + 3, hz - 3], "plate")]
        else:  # hatchet / club / mace: a head held out in front of the fist
            fore_shapes += [box([mx, y0, hz - 3], [mx, y1 + 2, hz - 1], "frame"),
                            box([mx, y1 - 1, hz - 6], [mx, y1 + 3, hz - 3], "trim")]
    elif melee:
        mx = (x0 + x1) // 2
        if melee == "sword":
            fore_shapes += [box([mx, y0 - 3, -fw - 1], [mx, y0 - 2, fw - 2], "frame"),
                            box([mx, y0 - 2, -fw - 14], [mx, y0 - 2, -fw - 2], "trim"),
                            box([mx, y0 - 3, -fw - 13], [mx, y0 - 3, -fw - 2], "plate")]
        else:
            fore_shapes += [box([mx, y0 - 3, -fw - 1], [mx, y1 - 1, -fw - 1], "frame"),
                            box([mx, y0 - 3, -fw - 5], [mx, y0 + 1, -fw - 2], "trim")]
    if reach:
        fore_shapes, gun_shapes = _shift_z(fore_shapes, -reach), _shift_z(gun_shapes, -reach)
        if muzzle:
            muzzle = [muzzle[0], muzzle[1], muzzle[2] - reach]
    fore = {"name": "la_fore", "loc": "LA", "parent": "la", "pivot": [ex, ey, -reach], "shapes": fore_shapes}
    parts = [up, fore]
    if gun_shapes:  # the weapon cluster is its own sub-assembly
        parts.append({"name": "la_guns", "loc": "LA", "parent": "la_fore", "pivot": [ex, ey, -reach],
                      "shapes": gun_shapes})
    if side == "r":
        parts = [{"name": "ra", "loc": "RA", "parent": "rt", "pivot": [-up["pivot"][0], sy, 0],
                  "joint": "shoulder", "shapes": mirror_shapes(up["shapes"])},
                 {"name": "ra_fore", "loc": "RA", "parent": "ra", "pivot": [-ex, ey, -reach],
                  "shapes": mirror_shapes(fore_shapes)}]
        if gun_shapes:
            parts.append({"name": "ra_guns", "loc": "RA", "parent": "ra_fore", "pivot": [-ex, ey, -reach],
                          "shapes": mirror_shapes(gun_shapes)})
        if muzzle:
            muzzle = [-muzzle[0], muzzle[1], muzzle[2]]
    return parts, muzzle


def _hanging_arm(a, side, loc, up, fore_shapes, guns, kind, ex, ey, fw, fl):
    """Straight hanging forearm with its weapons running down it and muzzles
    (or launcher tubes) opening at the bottom (Anvil miniature)."""
    y1, y0 = ey - 1, ey - fl
    x1, x0 = ex + fw - 1, ex - fw + 1
    zb, zr = -fw, fw - 1
    fore_shapes += [shell([x0, y0, zb], [x1, y1, zr], "armor", "frame")]
    gun_shapes, muzzle = [], None
    gx = x0
    for g in guns[:2]:
        if g["kind"] == "missile":  # launcher block under the forearm, tubes facing down
            gun_shapes.append(box([x0, y0 - 3, zb], [x1, y0 - 1, zr], "armor"))
            t = 2 if g.get("big") else 1
            for tx in range(x0 + 1, x1 - t + 1, t + 1):
                gun_shapes.append(erase([tx, y0 - 3, zb + 1], [tx + t - 1, y0 - 3, zb + t]))
                muzzle = muzzle or [tx + t / 2.0, y0 - 3, zb + 1 + t / 2.0]
            continue
        sz, L = g["size"], g["length"]
        gx0 = gx - sz  # strapped along the outside of the forearm
        gun_shapes += [box([gx0, y0 - L + 3, zb + 1], [gx - 1, y1 - 1, zb + sz], "gun"),
                       erase([gx0, y0 - L + 3, zb + 1], [gx - 1, y0 - L + 3, zb + sz])]
        muzzle = muzzle or [gx0 + sz / 2.0, y0 - L + 3, zb + 1 + sz / 2.0]
        gx = gx0 - 1
    if kind == "fist":
        fore_shapes += [box([x0, y0 - 2, zb + 1], [x1, y0 - 1, zr - 1], "frame"),
                        box([x0, y0 - 3, zb + 1], [x1, y0 - 3, zb + 2], "joint")]
    fore = {"name": "la_fore", "loc": "LA", "parent": "la", "pivot": [ex, ey, 0], "shapes": fore_shapes}
    parts = [up, fore]
    if gun_shapes:
        parts.append({"name": "la_guns", "loc": "LA", "parent": "la_fore", "pivot": [ex, ey, 0],
                      "shapes": gun_shapes})
    if side == "r":
        parts = [{"name": "ra", "loc": "RA", "parent": "rt", "pivot": [-up["pivot"][0], up["pivot"][1], 0],
                  "joint": "shoulder", "shapes": mirror_shapes(up["shapes"])},
                 {"name": "ra_fore", "loc": "RA", "parent": "ra", "pivot": [-ex, ey, 0],
                  "shapes": mirror_shapes(fore_shapes)}]
        if gun_shapes:
            parts.append({"name": "ra_guns", "loc": "RA", "parent": "ra_fore", "pivot": [-ex, ey, 0],
                          "shapes": mirror_shapes(gun_shapes)})
        if muzzle:
            muzzle = [-muzzle[0], muzzle[1], muzzle[2]]
    return parts, muzzle


def _shift_z(shapes, dz):
    """Move shapes fore (-z) or aft along z."""
    out = []
    for s in shapes:
        s = dict(s)
        for k in ("box", "shell", "erase"):
            if k in s:
                s[k] = [[c[0], c[1], c[2] + dz] for c in s[k]]
        if "loft" in s:
            ax = s["loft"]["axis"]
            s["loft"] = {"axis": ax, "sections": [
                {"at": sec["at"] + (dz if ax == "z" else 0),
                 "polygon": [[u, v + dz] if ax == "y" else [u, v] for u, v in sec["polygon"]]}
                for sec in s["loft"]["sections"]]}
        out.append(s)
    return out


def _mount(x0, x1, y0, y1, zface):
    """Mantlet a weapon cluster is bolted through: the housing's whole front
    wall plus a raised flange, so the cluster joins its housing solidly."""
    fx0, fx1 = (x0 + 1, x1 - 1) if x1 - x0 >= 3 else (x0, x1)
    fy0, fy1 = (y0 + 1, y1 - 1) if y1 - y0 >= 3 else (y0, y1)
    return [box([x0, y0, zface], [x1, y1, zface], "frame"),
            box([fx0, fy0, zface - 1], [fx1, fy1, zface - 1], "plate")]


def _flank_pod(st, sheet, side, sx, sy, guns):
    """Armless chassis: the arm location is a weapon pod on the torso flank."""
    a, t = st["arms"], st["torso"]
    ph, pw = a.get("pod_h", 4), a.get("pod_w", 3)
    y1 = sy + a.get("pod_y", 1)
    y0 = y1 - ph + 1
    x1, x0 = sx + 1, sx - pw + 2
    z0 = -t["front"] - a.get("pod_fwd", 1)
    zr = z0 + a["pod_len"] if "pod_len" in a else t["rear"] - 1
    if a.get("round"):  # rounded weapon nacelle, chamfered at both ends
        hw, hh = (x1 - x0 + 1) / 2.0, (y1 - y0 + 1) / 2.0
        cx, cy = (x0 + x1 + 1) / 2.0, (y0 + y1 + 1) / 2.0
        def ring(dw):
            return [(u, v + cy) for u, v in rrect(hw - dw, hh - dw, hh - dw, min(hw, hh) * 0.6, cx)]
        body = [loft("z", [(z0, ring(0.5)), (z0 + 1, ring(0)), (zr - 1, ring(0)), (zr, ring(1.0))], "armor"),
                box([x0 + 1, y0 + 1, z0 + 1], [x1 - 1, y1 - 1, zr - 1], "frame")]
    else:
        body = [shell([x0, y0, z0], [x1, y1, zr], "armor", "frame")]
    up = {"name": "la", "loc": "LA", "parent": "lt", "pivot": [sx, sy, 0], "joint": "shoulder",
          "shapes": body + [box([x0 - 1, y0 + 1, z0 + 2], [x0 - 1, y1 - 1, zr - 1], "plate")]}
    if a.get("cluster_" + side, a.get("cluster")):  # per-side: pods may differ
        g, muzzle = cluster_face(x0, x1, y0, y1, z0, a.get("cluster_len", 3), a.get("cluster_mat", "gun"))
    else:
        g, muzzle = gun_face(guns, x0 + 1, x1 - 1, y0 + 1, y1 - 1, z0)
    fore = {"name": "la_fore", "loc": "LA", "parent": "la", "pivot": [sx, sy, 0],
            "shapes": [box([x0 + 1, y0 - 1, z0 - 1], [x1 - 1, y1 - 1, z0 + 1], "plate")] + g
            + [box([x0, y0 - 1, z0 + 1], [x1, y0 - 1, z0 + 3], "recess")]}
    if side == "l":
        return [up, fore], muzzle
    parts = [{"name": "ra", "loc": "RA", "parent": "rt", "pivot": [-sx, sy, 0], "joint": "shoulder",
              "shapes": mirror_shapes(up["shapes"])},
             {"name": "ra_fore", "loc": "RA", "parent": "ra", "pivot": [-sx, sy, 0],
              "shapes": mirror_shapes(fore["shapes"])}]
    return parts, ([-muzzle[0], muzzle[1], muzzle[2]] if muzzle else None)


def cluster_face(x0, x1, y0, y1, zface, length=3, mat="gun", n=None):
    """A face packed with 2x2 barrels (Clan multi-gun pods); returns shapes
    and the first muzzle point. Each bore is drilled two cells deep."""
    shapes, muzzle = [], None
    cols, rows = max(1, (x1 - x0 + 2) // 3), max(1, (y1 - y0 + 2) // 3)
    ox = x0 + (x1 - x0 + 1 - (cols * 3 - 1)) // 2
    oy = y0 + (y1 - y0 + 1 - (rows * 3 - 1)) // 2
    slots = [(ox + c * 3, oy + r * 3, c, r) for r in range(rows) for c in range(cols)]
    if n == 3 and cols == 2 and rows == 2:  # triangle: two below, one centred above
        slots = slots[:2] + [(ox + 1, oy + 3, 1, 1)]
    for bx, by, c, r in slots:
        # Bore on the barrel's outer corner so the cluster reads as a ring.
        cx = bx + (1 if c * 2 >= cols else 0) if cols > 1 else bx
        cy = by + (1 if r * 2 >= rows else 0) if rows > 1 else by
        shapes += [box([bx, by, zface - length], [bx + 1, by + 1, zface - 1], mat),
                   erase([cx, cy, zface - length], [cx, cy, zface - length + max(0, min(1, length - 2))])]
        if muzzle is None:
            muzzle = [cx + 0.5, cy + 0.5, zface - length]
    return shapes, muzzle


def gun_face(guns, x0, x1, y0, y1, zface, under=False):
    """Up to three barrels / launchers on a front face; returns shapes and
    the first muzzle point (continuous grid)."""
    shapes = []
    muzzle = None
    slots = []
    w = x1 - x0 + 1
    h = y1 - y0 + 1
    cx = x0
    for g in guns[:3]:
        s = g["size"]
        if g["kind"] == "missile":
            n = min(g["tubes"], 15)
            t = 2 if g.get("big") else 1  # Arrow IV: big square tubes
            cols = 2 if n <= 4 else 3
            rows = (n + cols - 1) // cols
            bw, bh = cols * (t + 1) + 1, rows * (t + 1) + 1
            bx0 = max(x0, min(cx, x1 - bw + 1))
            by0 = y0 if under else max(y0, y1 - bh + 1)
            z = zface - 2
            shapes.append(shell([bx0, by0, z], [bx0 + bw - 1, by0 + bh - 1, zface - 1], "armor", "frame"))
            k = 0
            for r in range(rows):
                for c in range(cols):
                    if k >= n:
                        break
                    tx, ty = bx0 + 1 + c * (t + 1), by0 + 1 + r * (t + 1)
                    shapes.append(erase([tx, ty, z], [tx + t - 1, ty + t - 1, z]))
                    if muzzle is None:
                        muzzle = [tx + t / 2.0, ty + t / 2.0, z]
                    k += 1
            cx = bx0 + bw
            continue
        bx = max(x0, min(cx, x1 - s + 1)) if s <= w else x0
        by = (y0 if under else y1 - s) if s < h else y0
        if under:
            by = y0 - s if g["kind"] != "laser_small" else y0 - 1
        L = g["length"]
        z0 = zface - L
        shapes.append(box([bx, by, z0], [bx + s - 1, by + s - 1, zface - 1], "gun"))
        if g.get("rings"):
            for k in range(g["rings"]):  # coil collars near the base, not at the tip
                rz = zface - 2 - 2 * k
                shapes.append(box([bx - 1, by - 1, rz], [bx + s, by + s, rz], "glow"))
        if g.get("brake"):  # full collar, so the bore leaves a ring, not a fork
            shapes.append(box([bx - 1, by - 1, z0], [bx + s, by + s, z0 + 1], "plate"))
        shapes.append(erase([bx, by, z0], [bx + s - 1, by + s - 1, z0 + (2 if g.get("brake") else 0)]))
        if muzzle is None:
            muzzle = [bx + s / 2.0, by + s / 2.0, z0]
        cx = bx + s + 1
    return shapes, muzzle


# --- Torso weapons --------------------------------------------------------

def _flank_rack(st, n):
    """Left-side launcher let into the flank of the torso: two rows of round
    tube mouths running fore and aft on the outer face (Fire Falcon)."""
    t, fl = st["torso"], st.get("flank_rack", {})
    w = int(t["w"])
    cols = (n + 1) // 2
    y0 = st["hip_y"] + fl.get("y", 1)
    z0 = -t["front"] + fl.get("z", 2)
    x0 = -w - fl.get("out", 2)
    zl = z0 + cols * 2
    shapes = [box([x0 + 1, y0, z0], [-w + 1, y0 + 4, zl], "armor"),
              box([x0, y0 + 1, z0 + 1], [x0, y0 + 3, zl - 1], "armor")]
    m = None
    for r in range(2):
        for c in range(cols):
            tz, ty = z0 + 1 + c * 2, y0 + 1 + r * 2
            shapes.append(erase([x0, ty, tz], [x0, ty, tz]))
            if m is None:
                m = [x0 + 0.5, ty + 0.5, tz + 0.5]
    return shapes, m


def torso_mount_parts(st, sheet):
    """Shoulder missile boxes and dorsal/chest barrels from the sheet."""
    t = st["torso"]
    top = st["hip_y"] + t["profile"][-1][0]
    parts = []
    muzzles = {}
    for loc in ("LT", "RT", "CT"):
        guns = sheet["torso"].get(loc, [])
        if not guns:
            continue
        missiles = [g for g in guns if g["kind"] == "missile"]
        barrels = [g for g in guns if g["kind"] != "missile"]
        sign = -1 if loc == "LT" else 1
        shapes = []
        rack = []
        m = None
        rows = 0
        hb = hunch_box(st)
        if hb and hb[2] == loc:
            lo, hi, _ = hb
            g, m = gun_face(guns, lo[0] + 1, hi[0] - 1, lo[1] + 1, hi[1] - 1, lo[2])
            parts.append({"name": loc.lower() + "_hunch_gun", "loc": loc, "parent": loc.lower(),
                          "pivot": [0, top, 0], "shapes": _mount(lo[0], hi[0], lo[1], hi[1], lo[2]) + g})
            muzzles[loc] = m
            continue
        if missiles and loc == "CT" and st.get("ct_rack"):
            # Round chest launcher under the cockpit.
            n = min(8, sum(g["tubes"] for g in missiles))
            yc = st["hip_y"] + st["ct_rack"].get("y", 4)
            zf = -int(t["front"] + t.get("lean", 0) * st["ct_rack"].get("y", 4) / t["profile"][-1][0]) \
                + st["ct_rack"].get("z", 0)
            rack += [box([-3, yc - 2, zf - 1], [2, yc + 3, zf + 3], "armor"),
                     erase([-3, yc - 2, zf - 1], [-3, yc - 2, zf + 3]), erase([2, yc - 2, zf - 1], [2, yc - 2, zf + 3]),
                     erase([-3, yc + 3, zf - 1], [-3, yc + 3, zf + 3]), erase([2, yc + 3, zf - 1], [2, yc + 3, zf + 3])]
            ring = [(-2, yc - 1), (0, yc - 1), (1, yc + 1), (0, yc + 2), (-2, yc + 2), (-3 + 1, yc + 1)][:max(n, 1)]
            for tx, ty in ring:
                rack.append(erase([tx, ty, zf - 1], [tx, ty, zf - 1]))
            m = [ring[0][0] + 0.5, ring[0][1] + 0.5, zf - 1]
        if missiles and loc != "CT":
            # Ports stand for the launcher's tubes: up to 8, in a low wide box.
            n = min(st.get("rack_tubes", 8), sum(g["tubes"] for g in missiles))  # ports stand for tubes
            style = st.get("racks", "shoulder")
        if missiles and loc != "CT" and style == "flank":
            fr, m = _flank_rack(st, n)
            if sign > 0:
                fr, m = mirror_shapes(fr), [-m[0], m[1], m[2]]
            rack += fr
        elif missiles and loc != "CT":
            cols = st.get("rack_cols") or min(n, 2 if n <= 4 else 3 if n <= 6 else 4)
            rows = max(1, (n + cols - 1) // cols)
            bw, bh = cols * 2 + 1, rows * 2 + 1
            if style == "pad":  # sitting on the shoulder, straddling the arm joint
                bx0, by0 = -int(t["w"]) - bw // 2 - 1, top + 1 + st.get("rack_y", 0)
                zf = -bw // 2 + st.get("rack_z", 0)
            elif style == "top":  # one launcher centred on the torso roof
                bx0, by0 = -(bw // 2), top + 1
                zf = -t["front"] - int(t.get("lean", 0)) + st.get("rack_z", 2)
            elif style == "shoulder":
                bx0 = min(-int(t["w"]) - 2, -bw - 1)  # never cross the centerline
                by0, zf = top + 1, -t["front"] - int(t.get("lean", 0)) + 2
            else:  # chest / side-torso face
                bx0 = -t["ct_half"] - bw - 1
                by0, zf = top - bh - 2, -t["front"] - int(t.get("lean", 0))
            if sign > 0 and style != "top":  # exact mirror of the left-side box
                bx0 = -(bx0 + bw - 1) - 1
            depth = st.get("rack_depth", 6)
            rack.append(shell([bx0, by0, zf - 1], [bx0 + bw - 1, by0 + bh - 1, zf + depth], "armor", "frame"))
            if st.get("rack_slope"):  # top edge falls away toward the outer side
                for c in range(1, bw):
                    drop = (c * st["rack_slope"] + bw // 2) // bw
                    if drop:
                        cx_ = bx0 + c if sign > 0 else bx0 + bw - 1 - c  # inner edge stays full height
                        rack += [erase([cx_, by0 + bh - drop, zf - 1], [cx_, by0 + bh - 1, zf + depth]),
                                 box([cx_, by0 + bh - drop - 1, zf - 1], [cx_, by0 + bh - drop - 1, zf + depth], "armor")]
            if st.get("drum"):  # round launcher: knock the long edges off
                for ex_ in (bx0, bx0 + bw - 1):
                    for ey_ in (by0, by0 + bh - 1):
                        rack.append(erase([ex_, ey_, zf - 1], [ex_, ey_, zf + depth]))
            k = 0
            for r in range(rows):
                for c in range(cols):
                    if k >= n:
                        break
                    tx, ty = bx0 + 1 + c * 2, by0 + 1 + r * 2
                    rack.append(erase([tx, ty, zf - 1], [tx, ty, zf - 1]))
                    if m is None:
                        m = [tx + 0.5, ty + 0.5, zf - 1]
                    k += 1
        if barrels:
            g = barrels[0]
            s, L = g["size"], g["length"]
            if loc == "CT":
                bx, by, zf = -1, st["hip_y"] + 3, -t["front"]
            elif st.get("barrels") == "dorsal":
                # Long barrels riding on top of the shoulders, over any rack.
                inner = t["ct_half"] + 1
                if st.get("barrel_x") == "outer":  # over the shoulder joint
                    inner = int(t["w"]) - s - 2
                bx = inner if sign > 0 else -inner - s
                raise_ = (rows * 2 + 1) if missiles and st.get("racks", "shoulder") == "shoulder" else 0
                by = top + 2 + raise_ + st.get("barrel_raise", 0)
                zf = -t["front"] + 4
                shapes.append(box([bx, top, zf - 1], [bx + s - 1, by - 1, zf + 3], "frame"))
                sl = st.get("sleeve", 0)
                if sl:  # armoured housing round the rear of the barrel
                    shapes.append(shell([bx - 1, by - 1, zf - sl], [bx + s, by + s, zf + 4], "plate", "frame"))
            elif st.get("barrels") == "turret":
                # Ball mount low on the outer corner of the side torso.
                tt = st.get("turret", {})
                inner = int(t["w"]) - s - tt.get("in", 3)
                bx = inner if sign > 0 else -inner - s
                by = st["hip_y"] + tt.get("y", 2)
                zf = -t["front"] + tt.get("z", 2)
                ln = tt.get("len", 2)  # longer = a round housing, not a ball
                r = tt.get("r", 1)     # wall round the barrel
                shapes.append(box([bx - r, by - r, zf - ln], [bx + s + r - 1, by + s + r - 1, zf + 1], "plate"))
                for ex_ in (bx - r, bx + s + r - 1):
                    for ey_ in (by - r, by + s + r - 1):
                        shapes.append(erase([ex_, ey_, zf - ln], [ex_, ey_, zf - (ln if ln <= 2 else 0)]))
                if r > 1:  # dark muzzle face recessed into the housing
                    shapes.append(box([bx - r + 1, by - r + 1, zf - ln], [bx + s + r - 2, by + s + r - 2, zf - ln], "recess"))
                zf -= ln
            else:
                inner = t["ct_half"] + 1
                bx = inner if sign > 0 else -inner - s
                by = top - s - 2 - (6 if missiles and st.get("racks", "shoulder") != "shoulder" else 0)
                zf = -t["front"] - int(t.get("lean", 0) * 0.7)
            if st.get("barrels") == "dorsal" and loc != "CT":
                L += 4 + st.get("barrel_len", 0)
            z0 = zf - L
            turret = st.get("barrels") == "turret" and loc != "CT"
            if not turret:  # a ball mount is its own collar
                shapes.append(box([bx - 1, by - 1, zf - 1], [bx + s, by + s, zf], "recess"))
            shapes.append(box([bx, by, z0], [bx + s - 1, by + s - 1, zf], "gun"))
            if g.get("rings") and not turret:
                shapes.append(box([bx - 1, by - 1, z0 + 1], [bx + s, by + s, z0 + 1], "glow"))
            if g.get("brake"):  # full collar, so the bore leaves a ring, not a fork
                shapes.append(box([bx - 1, by - 1, z0], [bx + s, by + s, z0 + 1], "plate"))
            shapes.append(erase([bx, by, z0], [bx + s - 1, by + s - 1, z0 + (2 if g.get("brake") else 0)]))
            if m is None:
                m = [bx + s / 2.0, by + s / 2.0, z0]
        if rack:
            parts.append({"name": loc.lower() + "_rack", "loc": loc, "parent": loc.lower(),
                          "pivot": [0, top, 0], "shapes": rack})
        if shapes:
            parts.append({"name": loc.lower() + "_barrel", "loc": loc, "parent": loc.lower(),
                          "pivot": [0, top, 0], "shapes": shapes})
        if rack or shapes:
            muzzles[loc] = m
    return parts, muzzles


def jet_parts(st, sheet):
    if not sheet["jets"]:
        return [], {}
    t = st["torso"]
    y = st["hip_y"] + 2
    r = int(t["rear"])
    x = -t["ct_half"] - 2
    shapes = [shell([x - 2, y, r - 1], [x, y + 4, r + 1], "armor", "frame"),
              erase([x - 1, y, r + 1], [x - 1, y + 1, r + 1])]
    return ([{"name": "lt_jets", "loc": "LT", "parent": "lt", "pivot": [x, y, r], "shapes": shapes},
             {"name": "rt_jets", "loc": "RT", "parent": "rt", "pivot": [-x, y, r],
              "shapes": mirror_shapes(shapes)}],
            {"LT": [[x - 0.5, y + 0.5, r + 2]], "RT": [[-x + 0.5, y + 0.5, r + 2]]})


# --- Legs -----------------------------------------------------------------

def leg_parts(st):
    lg = st["legs"]
    hy = st["hip_y"]
    # splay: hips close under a narrow pelvis, thighs angling out so knees
    # and feet sit wider (an A-frame stance, as on many Clan miniatures).
    px = -lg["x"]
    hx = px - lg.get("splay", 0)
    ky = lg.get("knee_y", hy // 2 + 1)
    t = lg["thigh"]
    s = lg["shin"]
    fl = lg.get("foot", 5)
    digi = lg.get("type") == "digitigrade"
    # hip_gap: the thigh hangs below a visible hip joint instead of running
    # up into the torso (most miniatures show a ball joint under the hip).
    gap = lg.get("hip_gap", 0)
    ty = hy - 2 - gap
    thigh = {"name": "ll", "loc": "LL", "pivot": [px, hy, 0], "joint": "hip", "shapes": [
        box([px - 1, ty if gap else hy - 1, -1], [px + 1, hy + 1, 1], "joint"),
        loft("y", [(min(ky + 1, ty - 2), rrect(t - 1, t - 1, t - 1, 1.0, hx)),  # never a flat loft
                   (ty, rrect(t, t, t, 1.2, px))], "armor"),
        box([hx - t - 1, ky + 3, -t + 2], [hx - t - 1, (ky + ty) // 2 if px != hx else ty - 1, t - 2], "plate"),
    ]}
    if gap:  # ball at the top of the thigh, wider than the stem
        thigh["shapes"].insert(1, box([px - 2, ty - 1, -2], [px + 1, ty + 2, 1], "joint"))
    hk = lg.get("hock_y", 5) if digi else 3
    shin = {"name": "ll_shin", "loc": "LL", "parent": "ll", "pivot": [hx, ky, 0], "joint": "knee", "shapes": [
        box([hx - 1, ky - 1, -1], [hx + 1, ky, 1], "joint"),
        loft("y", [(hk + 1, rrect(s - 1, s - 1, s - 1, 0.8, hx)),
                   (ky - 1, rrect(s, s, s, 1.0, hx))], "armor"),
        box([hx - s + 1, ky - 2, -s - 1], [hx + s - 1, ky, -s - 1], "plate"),
        box([hx - s + 2, hk + 2, -s - 1], [hx + s - 2, ky - 3, -s - 1], "plate"),
    ]}
    parts = [thigh, shin]
    parent, py = "ll_shin", hk
    if digi:
        parts.append({"name": "ll_tarsus", "loc": "LL", "parent": "ll_shin", "pivot": [hx, hk, 0],
                      "joint": "hock", "shapes": [box([hx - 1, 3, -1], [hx + 1, hk, 1], "frame"),
                                                  box([hx - 1, 4, -2], [hx + 1, hk - 1, -2], "armor")]})
        parent, py = "ll_tarsus", 2
    foot = {"name": "ll_foot", "loc": "LL", "parent": parent, "pivot": [hx, py, 0], "joint": "ankle", "shapes": [
        box([hx - 1, py, -1], [hx + 1, py, 1], "joint"),
        # Rounded sole that tapers up into the ankle, split into two toes.
        loft("y", [(0, rrect(s + 1, fl + 1, s, 1.5, hx)), (1, rrect(s + 1, fl + 1, s, 1.5, hx)),
                   (2, rrect(s, fl - 1, s - 1, 1.5, hx))], "armor"),
        box([hx - s + 1, 3, -2], [hx + s - 1, 3, s - 2], "plate"),
        erase([hx, 0, -fl - 1], [hx, 1, -fl + 1]),
    ]}
    if digi:
        foot["shapes"] += [box([hx - s - 2, 0, -fl - 2], [hx - s, 1, -fl + 1], "armor"),
                           box([hx + s - 1, 0, -fl - 2], [hx + s, 1, -fl + 1], "armor"),
                           box([hx - 1, 0, s + 1], [hx + 1, 0, s + 3], "frame")]
    if lg.get("claws"):
        # Splayed three-toed claw with a rear spur: heel pad on the foot,
        # toes as their own sub-assembly bolted into its front.
        foot["shapes"] = [box([hx - 1, py, -1], [hx + 1, py, 1], "joint"),
                          loft("y", [(0, rrect(s + 1, 2, s + 1, 1.2, hx)),
                                     (2, rrect(s, 1, s, 1.2, hx))], "armor"),
                          box([hx - 1, 0, s + 1], [hx, 1, s + 3], "frame")]
        # Root block, a long centre toe, then side toes that step out on the
        # diagonal (outer toe longer, inner one short so the feet never meet).
        toes = [box([hx - 2, 0, -3], [hx + 1, 1, -1], "armor"),
                box([hx - 1, 0, -fl - 1], [hx, 1, -3], "armor"),
                box([hx - 1, 0, -fl - 2], [hx, 0, -fl - 2], "trim")]
        for d, n in ((-1, 3), (1, 2 if abs(hx) >= 5 else 1)):
            base = hx - 2 if d < 0 else hx + 1
            for k in range(n):
                xk, z = base + d * (k + 1), -3 - k
                toes.append(box([min(xk, xk - d), 0, z - 1], [max(xk, xk - d), 1, z], "armor"))
            toes.append(box([xk, 0, z - 2], [xk, 0, z - 2], "trim"))
        parts.append(foot)
        parts.append({"name": "ll_toes", "loc": "LL", "parent": "ll_foot", "pivot": [hx, py, 0],
                      "shapes": toes})
    else:
        parts.append(foot)
    if lg.get("kneecap"):
        parts.append({"name": "ll_kneecap", "loc": "LL", "parent": "ll_shin", "pivot": [hx, ky, 0],
                      "shapes": [box([hx - s, ky - 3, -s - 2], [hx + s - 1, ky, -s - 1], "plate"),
                                 box([hx - s + 1, ky + 1, -s - 2], [hx + s - 2, ky + 1, -s - 1], "plate"),
                                 box([hx - s + 1, ky - 4, -s - 2], [hx + s - 2, ky - 4, -s - 1], "trim")]})
    right = []
    for p in parts:
        q = {"name": p["name"].replace("ll", "rl", 1), "loc": "RL",
             "pivot": [-p["pivot"][0], p["pivot"][1], p["pivot"][2]], "shapes": mirror_shapes(p["shapes"])}
        if "parent" in p:
            q["parent"] = p["parent"].replace("ll", "rl", 1)
        if "joint" in p:
            q["joint"] = p["joint"]
        right.append(q)
    return parts + right


# --- Assembly -------------------------------------------------------------

SUB_SUFFIXES = ("_guns", "_rack", "_barrel", "_hunch_gun", "_jets", "_toes", "_kneecap")


def extra_parts(st):
    """Hand-drawn components a chassis is known by (fins, crests, sleeves),
    written in the spec as ready shapes. `mirror` adds the right-side twin."""
    out = []
    for e in st.get("extras", []):
        p = {"name": e["name"], "loc": e["loc"], "parent": e["parent"],
             "pivot": e.get("pivot", [0, st["hip_y"], 0]), "shapes": e["shapes"]}
        out.append(p)
        if e.get("mirror"):
            out.append({"name": "r" + e["name"][1:], "loc": "R" + e["loc"][1:],
                        "parent": "r" + e["parent"][1:],
                        "pivot": [-p["pivot"][0], p["pivot"][1], p["pivot"][2]],
                        "shapes": mirror_shapes(e["shapes"])})
    return out


def assembly_names(st, parts):
    """Named sub-assemblies for review: weapon clusters, racks, barrels,
    flank pods, extras, and whatever the spec says the references show."""
    extras = {p["name"] for p in extra_parts(st)}
    names = [p["name"] for p in parts
             if p["name"].endswith(SUB_SUFFIXES) or p["name"] in extras]
    if st["arms"].get("type") == "none":
        names += [n for n in ("la", "ra") if n not in names]
    names += [n for n in st.get("assemblies", []) if n not in names]
    return names

def recipe(st, sheet, high):
    parts = torso_parts(st, sheet)
    parts += head_parts(st)
    la, ml = arm_parts(st, sheet, "l")
    ra, mr = arm_parts(st, sheet, "r")
    tm, mt = torso_mount_parts(st, sheet)
    jp, jets = jet_parts(st, sheet)
    parts += la + ra + tm + jp + leg_parts(st) + extra_parts(st)
    names = {p["name"] for p in parts}
    missing = [n for n in st.get("assemblies", []) if n not in names]
    if missing:
        raise ValueError("%s lacks sub-assemblies %s" % (st["id"], missing))
    muzzles = dict(mt)
    if ml:
        muzzles["LA"] = ml
    if mr:
        muzzles["RA"] = mr
    out = {
        "id": st["id"] if high else st["id"] + "_shape",
        "name": sheet["name"] if high else sheet["name"] + " - silhouette",
        "unit": sheet["unit"],
        "voxel_size": st["voxel_size"],
        "subdivide": st.get("subdivide", 3) if high else 1,
        "legs": st["legs"].get("type", "plantigrade"),
        "punch": bool(sheet["hands"]["LA"] or sheet["hands"]["RA"]),
        "exclusive_parts": True,
        "art_quality_revision": ART_QUALITY_BAKED,
        "sculpt_revision": REVISION,
        "signature": st["signature"],
        "materials": MATERIALS,
        "muzzles": muzzles,
        "weapons": sheet["weapons"],
        "assemblies": assembly_names(st, parts),
        "parts": parts,
    }
    if jets:
        out["jets"] = jets
    if st.get("proportions"):  # targets read off miniature photos
        out["proportions"] = st["proportions"]
    return out


def lint(st):
    """Reminders printed while generating: every model needs measured proportions."""
    out = []
    if not st.get("proportions"):
        out.append("no proportions measured off a reference")
    return out


def write(out_dir, specs, only=None):
    from vx_weapons import load_sheet
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for st in specs:
        if only and st["id"] not in only:
            continue
        sheet = load_sheet(st["unit"])
        for w in lint(st):
            print("lint %s: %s" % (st["id"], w), file=sys.stderr)
        for high in (False, True):
            r = recipe(st, sheet, high)
            path = out_dir / ((st["id"] if high else st["id"] + "_shape") + ".json")
            path.write_text(json.dumps(r, indent=1) + "\n")
            written.append(path)
        for unit in st.get("variants", []):
            vs = load_sheet(unit)
            path = out_dir / (unit + ".json")
            path.write_text(json.dumps(variant(st, sheet, vs), indent=1) + "\n")
            written.append(path)
    return written


ERASE_ALL = erase([-80, -10, -80], [80, 90, 80])


def variant(st, base_sheet, sheet):
    """Overlay that redraws weapon-bearing parts from a variant's own sheet."""
    base = {p["name"]: p for p in recipe(st, base_sheet, True)["parts"]}
    var = recipe(st, sheet, True)
    overlays = []
    for p in var["parts"]:
        if p["name"] in base and p["shapes"] != base[p["name"]]["shapes"]:
            overlays.append({"part": p["name"], "shapes": [ERASE_ALL] + p["shapes"]})
    missing = [p["name"] for p in var["parts"] if p["name"] not in base]
    extra = [n for n in base if n not in {p["name"] for p in var["parts"]}]
    # Parts can't be added by overlays: draw new mounts into their torso side
    # and clear mounts this variant lacks.
    for name in missing:
        p = next(x for x in var["parts"] if x["name"] == name)
        overlays.append({"part": p["parent"], "add": p["shapes"]})
    for name in extra:
        b = base[name]
        if name.endswith(SUB_SUFFIXES):
            overlays.append({"part": name, "shapes": [ERASE_ALL, box(b["pivot"], b["pivot"], "frame")]})
    out = {"source": "res://data/voxels/%s.json" % st["id"], "unit": sheet["unit"], "id": sheet["unit"],
           "name": sheet["name"], "sculpt_revision": REVISION, "muzzles": var["muzzles"],
           "weapons": sheet["weapons"], "punch": var["punch"], "part_overlays": overlays}
    if "jets" in var:
        out["jets"] = var["jets"]
    return out


if __name__ == "__main__":
    from biped_specs import SPECS
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/biped-out")
    for f in write(out, SPECS, set(sys.argv[2:]) or None):
        print(f)
