# Voxel model format (text, no editor needed)

Claude's voxel 'Mechs are plain JSON in `data/voxels/<id>.json`. They're written by
hand (by Claude, another AI, or a person) and built into meshes when the game loads. There
are no binary files and no outside editor: every change shows up as a readable diff.
Examples: `data/voxels/hunchback.json` (normal legs) and `data/voxels/catapult.json`
(reverse-jointed legs, missile racks, jump jets). Code: `src/view/vox/`. Test scene: launcher →
**Claude Voxel Test** (`scenes/vx_showcase.tscn`).

## Collaboration with the procedural Voxel Mech Lab

Both model systems belong to this repository; **any contributor or coding
agent may modify either**. This JSON format belongs to the standalone
**Claude Voxel Test** (`src/view/vox/`), while the higher-density procedural
lab uses `src/view/units/voxel_*.gd` and
`data/graphics/voxel_chassis.json`. The pipelines are deliberately separate
until the battle-unit integration is implemented.

Shared geometry conventions:
- Prefer **real 3D openings** over decorative dark squares. The Catapult's
  LRM-15 racks now have fifteen cutout tubes and fifteen aligned muzzle
  coordinates on **each** arm, brought over from the procedural lab's
  higher-detail Catapult. `VxVolley.MISSILES` is fifteen per rack.
- Mirror paired parts rather than copying two divergent versions. Confirm
  both arrays of muzzle positions match actual open cells, with clearance
  from adjacent torso sections.
- Use `armor` and `structure` material roles. The lab's
  `VoxelPart.MATERIAL_ROLES` and `role_counts()` follow the same vocabulary;
  neither system should make official game-rule decisions from those counts.
- **Do not copy raw cell positions** between the builds: Claude's files use
  a single global authoring grid with per-file voxel size; the lab authors
  local part grids and subdivides selected parts to 37.5 or 25 mm.

**Gameplay authority stays in `src/core/`.** In this format, `VxDamage`
renders the `Unit`'s armor and structure state; in the procedural lab,
`VoxelMech.hit_part` is a visual/stress-test interaction, not a replacement
for Total Warfare damage rolls. Shared visual conventions can be edited
without changing the rules engine. To change actual combat rules, add an
isolated `src/core` change with dedicated tests and a rules-coverage update.

Test both pipelines after cross-edits:
`godot --headless -s tests/run_tests.gd` and the respective lab/showcase
smoke tests. No APK build or screenshots unless specifically requested.

## Variant-specific weapon geometry

Official variants with the same chassis use a small source recipe instead
of duplicating or replacing the large chassis geometry. Example:

```json
{
  "source": "res://data/voxels/spider.json",
  "unit": "spider_sdr10k",
  "name": "Spider SDR-10K",
  "muzzles": {"RT": [9.5, 35.5, -16]},
  "part_overlays": [{
    "part": "rt",
    "add": [{"box": [[9,34,-16],[11,36,-11]], "mat": "gun"}]
  }]
}
```

`VxVariant.resolve` deep-copies the base recipe. `part_overlays` appends
`shapes` before mirroring or `add` after mirroring to the named part.
A variant must match its `unit` ID, place the actual weapon in its
record-sheet location, preserve the base rig and all eight damageable
locations, and put visible muzzles through real openings. The source model
and other variants remain untouched.

The advanced-equipment batch provides variant sculpts for Spider SDR-10K,
Victor VTR-Cr and Black Hawk (Nova) T, plus newly authored Rook NH-3X and
Nova Cat G chassis. The Nova Cat G's unique 20/40 left/right LRM apertures
are cut out of the physical launcher pods, not painted on as black squares.
All five can be inspected in the voxel showcase; none of these art files
changes the record-sheet rules.

## The grid
- One shared grid for the whole 'Mech: **x right, y up, -z front**. A cell `[x, y, z]`
  fills the cube from `(x, y, z)` to `(x+1, y+1, z+1)`.
- `voxel_size` is world units per cell. 0.05 makes a 37-cell 'Mech about 1.85 units tall,
  just under one hex (2 units corner to corner).
- Every part is written in the same grid, so parts line up without any offsets.

## Top level
```json
{
  "id": "hunchback", "name": "Hunchback HBK-4G", "voxel_size": 0.05,
  "materials": [{"name": "armor", "color": "6b7a55", "role": "armor"}, ...],
  "parts": [...],
  "muzzles": {"RT": [7, 33, -14], "LA": [-13, 18, -9]}
}
```
- **subdivide**: fidelity multiplier (default 1). At 2, every authored cell becomes 2×2×2
  finer cells and `voxel_size` halves, so you keep writing at the coarse scale. The loader then
  rounds the outer edges of thick blocks (3+ authored cells) and draws faint panel seams on
  armor. A part's optional `detail` list holds shapes in the **fine** grid (rivets, vents,
  slits) painted after that.
- **unit**: the `data/units` id the test scene uses for its record sheet.
- **legs**: `plantigrade` (Hunchback) or `digitigrade` (reverse-jointed, Catapult). Draw
  digitigrade legs as straight vertical segments (thigh, shin, tarsus, foot) with `hip`,
  `knee`, `hock` and `ankle` joints; the leg solver bends the knee backward and keeps the
  tarsus upright, and the toes curl down mid-step.
- **punch**: `false` for designs without fists (the Catapult's arms are missile racks).
- **weapons**: buttons in the test scene, each `{"label", "locs", "kind"}`, where kind is
  `laser`, `cannon` or `missile`.
- **jets**: jump-jet nozzles by location; they flame during a jump.
- **materials**: name, hex color and role. `armor` voxels are the plating that hits
  chip away first. `structure` voxels are the frame you see once the armor is gone.
- **muzzles**: where shots leave from, by hit location (grid coordinates). Use one point
  or a list: a list fires from every point (two chin lasers), and missiles ripple out of the
  launch tubes in turn.

## Parts
```json
{"name": "la", "loc": "LA", "parent": "lt", "pivot": [-12, 28, 0], "joint": "shoulder", "shapes": [...]}
```
| Field | Meaning |
|---|---|
| `name` | Unique part name |
| `loc` | Hit location it belongs to: `HD CT LT RT LA RA LL RL`. Several parts may share one (thigh, shin and foot are all `LL`) |
| `parent` | Part it hangs from (it moves with it). Omit for parts on the body root, such as the hips |
| `pivot` | Joint point in grid coordinates; the part rotates around it |
| `joint` | `hip`, `knee`, `hock` (digitigrade only), `ankle` or `shoulder`, so the walk cycle and punches can find the limbs |
| `shapes` | Drawing steps, applied in order (later steps paint over earlier ones) |
| `mirror` | Copy another part flipped left↔right (`"mirror": "la"` makes the right arm); `loc` swaps automatically |
| `add` | Extra shapes painted after a mirror (the Hunchback's right torso is the left torso mirrored, plus the hunch) |

Every location needs at least one part, and a parent must be listed before its children.
The game logs warnings for anything wrong, and `tests/unit/test_vx_model.gd` checks the shipped models.

## Shapes
Corners are inclusive cell coordinates.

| Shape | Effect |
|---|---|
| `{"box": [[x1,y1,z1], [x2,y2,z2]], "mat": "plate"}` | Solid block |
| `{"shell": [lo, hi], "mat": "armor", "core": "frame"}` | Block with a one-cell outer layer in `mat` and the inside in `core`, so damage shows the frame beneath the armor |
| `{"erase": [lo, hi]}` | Carve cells out (gun bores, vents) |

## How damage shows
The rules engine stays the authority. `VxDamage` gives each location a fixed, seeded order
in which its voxels go, as a series of craters: front armor, rear armor (torsos, cells with
z > 0) and then structure. The share of armor and structure the record sheet has lost
decides how far along that order the location is. The same record sheet always gives the
same picture. Destroyed arms and legs drop off and stay on the ground, and a wreck turns dark.
Hits knock armor chips loose, and locations with damaged structure leak smoke; heavier
damage makes thicker smoke.

## Tips for drawing joints
Leave the cell row at each pivot empty in the parent, and fill it with a small `joint`
block in the child, centered on the pivot. That block stays covered when the joint bends,
so no gap opens up. Never let two parts fill the same cell: overlapping faces flicker.

## New sourced silhouettes: Solitaire and Vulture Mk IV

`solitaire.json` is a separate light-mech source sculpt rather than a clone
of the Jenner or a generic biped. Its angular shoulder plates, forward
cockpit, antenna, hands, exposed arm joints, thin lower legs and asymmetric
torso emitters are authored as linked independent masses.

`vulture_mk_iv.json` is an entirely independent 3145-style chassis sculpt
with bird-legged hocks and ankles, an extended narrow cockpit beak, two
supported gun arms and shoulder launcher panels with **twelve physically
cut tubes each**. Five overlay files `vulture_mk_iv_a.json` through `_e.json`
replace barrel contours and modify launcher counts according to the
official loadouts: A ten per pod, B fifteen, C none, D twelve, E twelve.
Prime uses the base sculpt and twelve per pod.

These authored source meshes have connectivity and open-port regression
tests. The source geometry still needs multi-angle reference-aligned renders,
part by part proportion corrections and Godot device performance inspection.
The models do not determine damage or replace the record-sheet equipment.


## Further new chassis and weapon variants

Initial independent shapes now also exist for Hellhound (Conjurer),
Koshi (Standard), HawkWolf HWK-4F, Black Hawk (Standard) and Dominator.
They are stored in `data/voxels/` and derive their weapon placements from
each unit's source MTF, not generic silhouette templates. Each includes
separate moving arm, shin and foot parts. Source geometry uses explicit
open launcher tubes; the alternate weapon overlays adjust the number and
size of ports for each record sheet (for example HawkWolf 15+15 arm
launchers, Dominator 2's 20-tube LRM and Koshi 3's triple-laser arms).
A general catalog regression checks live loadability, connection masses,
part counts, every damage location and official launcher-opening counts.

Status: authored baseline **not rendered or reference-scored**. A proper
multi-angle render/contact audit, configuration-specific muzzle placement
inspection, and performance review remain required for acceptance.

## Faction paint and insignia

The force builder's **faction** picker is also the paint selector, even when
historical availability restrictions are off. The selected faction for each
side is remembered as a view-only preference in `user://settings.cfg`.
Battle states, record-sheet unit JSON and the voxel geometry source are not
changed by selecting a paint scheme.

`data/graphics/faction_liveries.json` defines the primary/secondary armor
colors, stripe/camouflage pattern, contrasting ink, and a simple **stylized**
field emblem. These markings are artistic shorthand, **not official faction
heraldry or canonical parade schemes**. Major factions have named presets;
unlisted factions use a repeatable fallback palette. Aliases give successor
factions a consistent family resemblance.

`VxMesher` stores a cosmetic paint-eligibility mask in UV2, derived from
armor roles and protected material names (gun, cockpit glass, glow, joints,
etc.). The original source roles remain unchanged for the damage system.
`VxLivery` applies the faction colors only to paintable armor in a shared
mobile-friendly spatial shader. Weapons, gun bores, joints, structure,
and the damage-removal order keep their source material and shape. Emblems are
masked onto existing front-facing torso armor, never separate floating planes.
The shader follows the articulated part through walks, falls, and limb drops;
damaged armor removes the corresponding paint automatically. Each team has a
small red/blue identification stripe so opponents choosing the same faction
are still distinguishable.

The fallback geometric `PlaceholderMech` also uses the selected palette;
authored 2D sprite artwork is not repainted. Shader materials are reused
between units on the same team, and the base voxel meshes remain shared in
`VxRenderCache` instead of regenerating per paint color.

Tests: `godot --headless -s tests/run_tests.gd -- vx_livery`, full suite and
the battle/UI smoke tests. Inspect torso markings at phone resolution with the
normal visual capture tools; no Android build unless requested.

## Marauder family (script-generated sculpts)

The Marauder MAD-3R, Marauder II and Marauder IIC were rebuilt from scratch
by `tools/vx_sculpt/marauder_family.py` (numbers in `marauder_specs.py`,
shape helpers in `vx_shapes.py`). One parameter set per chassis gives the
wide clamshell hull with a seam line, the low cockpit beak, long level gun
pods, the dorsal gun and reverse-jointed legs. The script writes
`<id>_shape.json` (subdivide 1) and `<id>.json` (subdivide 3) with
identical shapes, plus one overlay per official variant (`<unit id>.json`)
that redraws the gun pods and dorsal gun for that record sheet and adds jump
jet nozzles where the design has them. To change a Marauder, edit the specs,
run the script into a folder, copy its files into `data/voxels/`, run
`pack_voxel_catalog.py repack`, copy the staged catalog over
`data/voxels/_catalog/` and delete the loose files. Check the result with
`tools/capture_voxel_ids.gd` and `tests/unit/test_vx_marauder_family.gd`.

## Record-sheet sculpts (missing models and rebuilt classics)

Designs that had no model get one generated from their own record sheet
(`data/units`, `data/vehicles`, `data/battle_armor`), so weapons sit where
the sheet mounts them:

- `tools/vx_sculpt/biped.py` + `biped_specs.py`: 'Mechs. The spec shapes the
  body (torso profile, head style, arm type `fist`/`pod`/`claw`, legs,
  optional `hunch` housing over one shoulder); `vx_weapons.py` turns the
  sheet's equipment into barrels and missile boxes. Variants become overlays.
- `tools/vx_sculpt/classic_specs.py`: classics whose old model lost their
  defining feature (Hunchback, UrbanMech, King Crab, Summoner), same generator.
- `tools/vx_sculpt/aliases.py`: designs that look like an existing chassis
  reuse its sculpt through a small `source` manifest.
- `tools/vx_sculpt/vehicle.py` and `battle_armor.py`: combat vehicles
  (`data/voxels/vehicles/<id>.json`) and squads (`battle_armor/<id>.json`),
  regenerated only for records carrying their own `sculpt_revision`.

### Hand sculpts (one module per chassis)

The biped template gives every 'Mech the same stock body, so chassis are being
moved to hand sculpts: `tools/vx_sculpt/chassis/<id>.py` draws every part
itself (torso, head, each limb, each weapon) from that chassis's references,
with the small helpers in `tools/vx_sculpt/sculpt.py` (`part`, `mirrored`,
`circle`/`ring`/`disc` for round sections, `ball`, `barrel`). Each module
writes its `FEATURES` list (what the references show) before any shapes; the
recipe carries it and `tools/capture_assemblies.gd` prints it on the review
sheet. `python3 tools/vx_sculpt/sculpt.py /tmp/out [id...]`; a chassis moved
here is removed from `biped_specs.py`.

Check a sculpt against its reference at the reference's own camera angle:

```sh
xvfb-run -a godot --rendering-method gl_compatibility --resolution 900x1000 \
  -s tools/vx_compare.gd -- /tmp/v.png war_dog 28 22   # yaw left, pitch down
python3 tools/vx_sculpt/compare_sheet.py /tmp/cmp.png ref.jpg /tmp/v.png
```

The sheet scales both to one height with guides every tenth, so knee, hip,
shoulder and head levels can be read off side by side.

All write loose recipes into a folder; copy them into `data/voxels/`,
`repack`, copy the catalog over and delete the loose files, as above. Tests:
`test_vx_record_sheet_bipeds.gd`, `test_vx_record_sheet_support.gd`.

### Sub-assemblies and review

Generated bipeds split every weapon cluster, missile rack, dorsal barrel and
hand-drawn feature into its own named part (`la_guns`, `lt_rack`,
`lt_barrel`, `rt_hunch_gun`, spec `extras`), bolted to its housing through a
two-layer mantlet so it passes the solid-joint audit. Each recipe lists them
under `assemblies`; a spec's own `assemblies` names what its references show
and the generator fails if one is missing. Review a chassis part by part:

```sh
xvfb-run -a godot --rendering-method gl_compatibility --resolution 1600x1000 \
  -s tools/capture_assemblies.gd -- /tmp/blood_asp.png blood_asp
```

The sheet shows the whole model from front, side, eye-level three-quarter and
rear, then each sub-assembly alone. Compare against miniature photos first and
official art second; silhouette scores are only a coarse proportion check.
Torsos can be elliptical (`torso.round`, `beak`) and armless flank pods
rounded (`arms.round`, `pod_len`).
Isolated parts are tilted 30 degrees toward the camera so flat ones (toes,
vents) show their outline. Leg options `claws` (splayed three-toed
`ll_toes` with a heel spur) and `kneecap` (`ll_kneecap`) add their own
parts; `ct_rack` puts a round launcher on the chest and `racks: "flank"`
lets the side-torso launcher into the flank with tube mouths facing out.
Spec `extras` (vents, breech caps, backpacks, grills) overlap their parent
two cells deep so the joint audit passes; tube mouths must stay real holes.
Legs can hang below a visible hip joint (`legs.hip_gap`) and angle out
from a narrow pelvis (`legs.splay`). Check proportions against the
miniature with `godot --headless -s tools/voxel_proportions.gd -- <id>`:
it prints leg length, shin and forearm width (as fractions of the model
and torso) and marks each OFF when it is more than 15% from the spec's
`proportions`, which are measured off a miniature photo.

### Review notes

Tyler's corrections apply to the chassis they were given for, not to every
'Mech: always build each model from that chassis's own references. One
standing rule: weapons run along the forearm, so a gun never sticks out
sideways from a hanging hand (the default forearm is bent forward at the
elbow; follow the reference where a 'Mech's arms hang differently).
