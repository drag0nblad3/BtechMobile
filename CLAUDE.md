# BtechMobile — agent guide

Rules-complete BattleTech (Total Warfare) for Android phones. Godot 4.5+, typed GDScript.
Battle mode first; campaign layer later.

## Working efficiently (read this first)
- **Don't read the whole repo.** Use the file map below, open only the files a change touches.
- One class per file, `class_name` = PascalCase of the file name. Target < 150 lines per file;
  split before a file passes ~200.
- New rule = new file under `src/core/rules/<area>/` + a test in `tests/unit/test_<area>.gd`
  + a line in `docs/rules-coverage.md`. Don't grow existing rule files sideways.
- Content (units, terrain, maps, scenarios) is JSON in `data/`, never hard-coded.
- **'Mech designs are official only** (Tyler's rule): loadouts come from MegaMek's unit files
  (`source.megamek`), BV from the free official record sheets (`source.bv: "sheet"`) or, when a
  design has no free sheet, MegaMek's BV calculator (`"megamek"`). No made-up refits or BV
  formulas; a loadout that exercises one rule goes in `tests/fixtures/units/`. See `docs/data-sources.md`.
- Prefer `Edit` over rewriting files. Keep comments short; `##` doc comment on each class.

## Layers (strict)
- `src/core/` — pure rules. `RefCounted` only, **no Nodes, no rendering, no input**.
  Only `GameController` mutates `GameState`; it emits `GameEvent`s.
- `src/view/` — Godot nodes. Reads state, animates events, turns input into controller calls.
  Never changes `GameState` directly.
- Dependencies point view → core, never core → view.

## Shared voxel work across Claude and ChatGPT
- **Both agents may edit both implementations.** Claude's JSON/rig/record-sheet
  pipeline lives in `data/voxels/`, `src/view/vox/`, and
  `docs/graphics/voxel-model-format.md`; the procedural high-resolution lab
  lives in `src/view/units/voxel_*.gd`,
  `data/graphics/voxel_chassis.json`, and
  `docs/voxel-mech-prototype.md`. Don't treat either set as read-only or
  assume the two use interchangeable coordinate systems or mesh formats.
- Voxel JSON is packed per chassis in `data/voxels/_catalog/`. Read, compare and edit individual records or named parts with `tools/pack_voxel_catalog.py` (`list`, `parts`, `extract`, `diff`, `replace`, `verify`); use `repack` for new recipes and changed source links. Do not commit loose duplicate recipes. See `docs/graphics/voxel-catalog-consolidation.md`.
- Before changing an existing chassis, read **both** versions (if available),
  the relevant tests, and the integration plan in
  `docs/graphics/voxel-integration-plan.md`. Bring improvements across by
  adapting coordinates and voxel pitch, not by copying raw cell coordinates.
  Keep bilateral weapon racks, mirrored pivots, muzzles and physical openings
  aligned; never create coincident surfaces in parent/child parts.
- **Two shared visual rules:** material roles are `armor` and `structure`;
  cosmetic voxels may disappear but only the **real `Unit` record sheet and
  `GameEvent`s** decide game damage, criticals, limb loss and victory.
  Claude's `VxDamage` maps record-sheet state to visuals, whereas the
  procedural lab's `VoxelMech.hit_part` is a **sandbox** for art/stress testing.
  Do not change `src/core/` or infer combat outcomes from voxel counts in
  order to reconcile these visual systems.
- Cross-edit tests: `tests/unit/test_vx_model.gd` (JSON recipes, role-driven
  damage, mirrored launcher geometry), `tests/unit/test_voxel_detail.gd`
  and `tests/unit/test_voxel_chassis_fidelity.gd` (procedural density and
  damage), and `tools/voxel_count_report.gd`. Run the Godot unit and smoke
  tests, including both isolated lab scenes. Open a PR rather than changing
  someone else's working branch; inspect `main` before merging.
- **No Android APK build unless the user explicitly requests it.** Do not
  generate unsolicited model renders.

## File map
| Path | What |
|---|---|
| `src/core/hex/hex.gd` | Axial hex math, facings (0=N clockwise), mapsheet labels (XXYY, odd-q) |
| `src/core/map/` | `TerrainType`/`TerrainDb`, `MapTile` (level, depth, building), `BattleMap`, `MapLoader`, `BuildingType`/`Building` (threshold, destroy check, height), `Bridge` (deck level, span) |
| `src/core/map/gen/` | `MapGenerator` (theme + mapsheets + seed → map JSON), `MapTheme` (`data/map_themes.json`), `GenGrid`, `GenNoise`, `GenElevation` (levels, lakes), `GenRiver`, `GenRoads`, `GenPath`, `GenTown` (streets, buildings), `GenBridges`, `GenCover` (woods, rough), `MapStats` (terrain mix), `MapTactics` (layout penalty, sight lines) with `MapMobility` (walking costs) and `MapBands` (separate approaches) |
| `src/core/units/` | `UnitDef`/`UnitDb` (designs; `clan_part` for mixed tech), `WeaponDef`/`WeaponDb`, `Unit` (live record sheet), `Location`, `StructureTable`, `CritLayout`/`CritSlot`, `MountedWeapon`, `AmmoBin`, `Pilot`, `DesignWeight` (tonnage check), `ClanTech` (Clan construction sizes), `OmniConfig` (OmniMech configurations), `DesignItems` (equipment strings), `InertGear` (A-pods: carried, no effect yet; TAG gear sizes), `AssetCard`/`AssetState` (Battlefield Support Asset card + its live state; Assets are `Unit`s with `unit.asset`), `VehicleSpec`/`VehicleLoc`/`VehicleState` (classic combat vehicle record sheets, `data/vehicles/`, live damage), `BaSpec`/`BaState` (battle armor squads, `data/battle_armor/`, live troopers) |
| `src/core/state/` | `GameState`, `GameController` (turn flow, initiative, actions), `GameEvent`, `Phase`, `ScenarioLoader`, `BattleFields`/`BattleCodec` (save allowlist and typed snapshots), `BattleSave` (versioned compressed save/RNG restoration), `BattleRecorder` (snapshots plus compact forensic event ledger), `MoveUndo` (training: take back a dice-free move) |
| `src/core/rules/movement/` | `MoveMode` (walk/run/jump costs), `MoveCost` (per-hex MP), `MovePlanner` (Dijkstra over hex+facing, backward steps), `JumpPlanner`, `MoveOptions`, `ProneMoves` (dropping prone, prone turning), `Masc` (MASC bursts, escalating failure), `JumpJets` (improved jump jets), `Quad` (four-legged 'Mechs: MP, piloting, prone fire), `LateralShift` (quad sideways steps), `Tsm` (triple-strength myomer), `Supercharger` (running bursts, engine damage), `MoveExecutor` (carries out a move for the controller) |
| `src/core/rules/combat/` | `LineOfSight`, `FiringArc`, `ToHit`/`ToHitCalc`, `IndirectFire` (spotters), `WaterCombat` (water line, underwater ranges), `HullBreach`, `ProneFire`, `FireOptions`, `WeaponFire`, `HitTable`, `ClusterTable`, `Damage`, `AmmoExplosion` (caps, CASE), `ComponentExplosion` (Gauss), `GaussWeapons` (HAG clusters), `Plasma` (heat on hit), `Thunderbolt` (large missiles vs AMS), `XlEngine` (side-torso engine slots), `AimedShot` (immobile targets), `AntiMissile` (AMS), `TargetingComputer`, `Ecm` (Guardian ECM vs Artemis), `C3` (Master/Slave networks, range sharing), `C3Boosted` (ECM-proof C3), `C3i` (improved C3, no Master), `EcmTypes` (Guardian, Angel, Watchdog), `ActiveProbe` (sees through smoke, fog, murk), `WeaponModes` (Ultra/LB-X/Streak/Artemis), `RotaryAc` (rapid fire, jams), `Narc` (homing pods), `NarcPods` (explosive, haywire, ECM, Nemesis pods), `Tag` (TAG designation for indirect fire), `Apollo` (MRM fire control), `ApolloSaturation` (area-effect MRM fire at a hex), `ArrowIv` (artillery missiles, close and distant), `ArrowHoming` (TAG-guided Arrow IV), `ArrowSmoke` (smoke Arrow IV), `ArrowInferno` (inferno Arrow IV), `AreaEffect` (AE blasts, scatter), `PpcCapacitor` (charge for +5 damage), `ArmorTypes`/`StructureTypes` (special armor and structure), `Stealth` (stealth armor), `ReactiveCrit` (critical hits on reactive slots), `Atm` (ATM and MML munitions), `CriticalHits`, `CritEffects`, `HeadHit` |
| `src/core/rules/heat/` | `HeatScale` (effects by heat level), `HeatPhase`, `HeatShutdown`, `VoluntaryShutdown` (shut down/restart by choice), `InfernoAmmo` (inferno ammo cook-off), `HeatSinkSwitch` (heat sinks off/on) |
| `src/core/rules/piloting/` | `Psr` (piloting rolls, standing up), `MovePsr` (rolls a move costs: on entering a hex or after the move), `Skid` (unused optional rule), `Fall`, `PilotDamage`, `Gyro` (gyro types, heavy-duty), `Cockpit` (small cockpit) |
| `src/core/rules/physical/` | `PhysicalOptions` (punch/kick/push, levels table), `PhysicalMods` (shared checks + modifiers), `Charge` (charge, DFA options), `ChargeResolve` (rolls, damage, displacement), `Displacement` (domino effect, ledges, off-map), `MeleeWeapons` (hatchet, sword, clubs), `QuadKick` (front and mule kicks), `PhysicalPhase` |
| `src/core/rules/assets/` | Battlefield Support Assets (vehicles, infantry): `AssetDamage`, `DestroyCheck`, `InfantryCover`, `AssetMove`/`AssetMoveCost`, `AssetStacking`, `AssetFire`, `AssetTransport` (APC, Mechanized), `AssetSpecials` (AMS, ECM, probe, swarm, Narc), `AssetIndirect` (IF X, Assets as spotters), `VtolFlight` (flight levels) |
| `src/core/rules/buildings/` | `BuildingRules` (entering, inside modifiers, destroy checks, collapse), `BuildingDamage` (per-attacker damage, end-of-phase collapse), `BuildingFire` (shooting buildings), `BuildingMelee` (punching/kicking buildings), `Roofs` (roof landing/moves, support limit), `Bridges` (deck or underneath, road cost, support, collapse) |
| `src/core/rules/conditions/` | `Conditions` (weather, temperature, gravity for the whole map), `ExtremeTemp`, `Gravity`, `ConditionsTable`, `Wind`, `LowVisibility` (sensor checks) |
| `src/core/rules/missions/` | `Mission` (data), `MissionState` (score, crippled, exited), `MissionFlow` (controller hooks), `Objective`/`ObjectiveControl`, `VictoryPoints`, `Crippled`, `ForcedWithdrawal`, `RandomDuration`, `MapEdges`, `StandardMissions` + `MissionLayouts` (the book's missions, `data/missions/standard.json`), `Complications`, `HiddenUnits`, `PointBlank`, `Scanning`, `UrbanSweep` (intel counters), `ObjectiveRaid`, `MobileObjectives`, `FragileObjectives`, `CombatDrop`, `SteelRain`, `EcmInterference`, `Waves` |
| `src/core/rules/terrain/` | `Fire` (burning hexes, smoke, lighting buildings), `WoodsFire` (flamers lighting woods), `Obscurant` (smoke/fog math), `Minefields` (mines, Thunder IV), `Surfaces` (ice/mud/snow, conditions → map), `Avalanche` |
| `src/core/rules/vehicles/` | Combat vehicles (record sheets, TW-style, `TODO(rules)`): `VehicleHitTable`, `VehicleDamage`, `MotiveDamage`, `VehicleCrits`, `VehicleMoveCost`, `VehicleFire` (arcs, crew/sensor mods) |
| `src/core/rules/infantry/` | Battle armor (record sheets, TW-style, `TODO(rules)`): `BaDamage` (one trooper per hit), `BaFire` (squad attacks, +1 to hit), `BaLegAttack` (claws vs 'Mech legs), `BaRiders` (squads riding OmniMechs, with `AssetTransport`), `BaSwarm` (swarm attacks, letting go) + `BaBrushOff` (swatting swarmers off) + `BaShakeOff` (falls, dropping prone, jumps), `BaStealth` (stealth and mimetic armor), `BaMoveCost` |
| `src/core/rules/abilities/` | Special Pilot Abilities (`data/pilot_abilities.json`): `Spa` (has/grant/info), `SpaToHit` (Sniper, Multi-Tasker, Blood Stalker modifiers), `BloodStalker` (quarry), `SpeedDemon` (+1 run MP, no attacks), `Lucky` (rerolls), `HotDog` (heat rolls), `HumanTro` (crit rolls), `TacticalGenius` (Initiative reroll), `MeleeMaster` (extra physical attack), `EnvSpecialist` (wind/ice/low visibility), `CombatIntuition` (act last next turn), `TerrainMaster` (MP discounts, woods cover), `Marksman` (aimed shots at moving 'Mechs), `Dodge`, `FistFire`, `Zweihander` (two-handed attacks), `Hopper` (staying up on one leg); other SPAs hook into `SpaToHit`, `IndirectFire`, `PhysicalMods`/`PhysicalOptions`, `ActiveProbe`, `Minefields`, `LateralShift`, `WeaponModes.cluster` (Cluster Hitter) |
| `src/core/rules/formations/` | `FormationTypes` (lance types from roles, weights, speeds), `Formation` (bonus abilities in `Unit.formation_spas`, lost below 3 units), `FormationLuck` (Battle Lance shared rerolls) |
| `src/core/rules/turn/` | `Initiative`, `InitiativeDie` (optional rule), `Commanders` (force commanders in campaign battles), `UnequalNumbers` (who acts when), `EndPhase` |
| `src/core/explain/` | `BattleForensics` (2d6 probability analysis, battle event measurements), `BattleLessons` (likely mistakes from the event ledger, Academy Lessons list), `ExplainLevel`, `Explainer` (event → log text per level), `WeaponText` (shot results), `RollText` (one line per dice roll for the roll feed), `ModsText`, `BvText`, `DamageText`/`HeatText`/`ConditionsText`/`PilotText`/`TerrainText`, `Advisor` (choice advice), `Threat` (move danger: expected incoming damage at a hex), `Hint` (Hint button: the Elite bot's choice for the player, read-only), `MissionText`, `HiddenText`, `RulesText` (original phase blurbs), `Names`, `AssetText`/`VehicleText`/`BaText`, `ArrowText` (homing, smoke, inferno, thunder Arrow IV), `MineText`, `Tutorial` (scenario lessons), `TrainingCampaign` (connected training games, `data/training/campaign.json`), `PlateInfo` (nameplate contents: sight, health, best to-hit), `RulesDrill` (quiz questions answered by the rules code), `LuckyText` (reroll note) |
| `src/core/campaign/` | Chaos Campaign (Campaign Operations, `data/campaign/chaos.json`; start set-up `data/campaign/rules.json`): `Campaign` (roster, Warchest, contract, offers, JSON), `CampaignMech` (design + damage + pilot), `CampaignPilot` (skills, wounds, kills), `MechCondition` (lasting damage capture/apply, write-off), `CampaignBattle` (deploy into a ForceBuilder battle, kill credit, after-action write-back), `CampaignRules`, `ConditionText` (damage in words, weakest location), `ChaosRules`, `Contract`/`ContractBoard` (offers), `ChaosObjective` (end-of-battle checks), `ChaosOptions` (harder conditions on the battle), `Warchest` (cost, debt, payout), `EnemyForce` (official IS lance near a BV), `SupportShop` (Support Points: convert WP, months, heal, train, hire, seat), `MechRepair` (armor/structure/rearm jobs), `IntroTech` (Introductory Rules 'Mech), `Salvage` (enemy wrecks after a met objective), `MechMarket` (buy/sell for SP, monthly stock), `SpaShop` (learn pilot abilities for SP), `CampaignFormation` (the lance's formation), `LancePick` (which ready 'Mechs deploy, their BV) |
| `src/core/campaign/map/` | Map-based campaign (Campaign Operations pp. 142-155, `data/campaign/map_campaign.json`): `MapCampaign` (region, both rosters, lances, turn), `MapCampaignCodec` (JSON), `MapRegion`/`MapRegionGen` (zones, terrain, key locations), `MapLance` (orders), `MapOrders`, `MapTurn` (moves, meetings, captures, winner), `ScenarioTable` (attacker, Scenario Type table), `MapRepair` (Repair order, location benefits), `MapBot` (defender orders), `MapDrop` (DropShip Moves), `MapFog` (fog of war, scouting), `MapFactory` (Factory production, Seaport routes), `MapAutoplay` (computer fights a meeting for both sides), `MapCampaignSummary` (closing tally) |
| `src/core/ai/` | `Bot` (plays a side via controller calls, announces reasons), `BotSkill` (computer levels Novice-Elite), `BotMove`, `BotFire`, `BotModes` (Ultra/LB-X), `BotPhysical` (punch/kick/melee weapons), `BotCharge` (charge/DFA value), `BotAim` (aimed shots), `BotNarc` (beacon tagging), `BotTag` (TAG for hidden LRM targets), `BotMasc` (when to engage MASC or a supercharger), `BotWithdraw` (Forced Withdrawal), `BotObjectives` (objectives, mission exits), `BotHidden` (ambush, reveals, point-blank), `BotDrop` (combat drop aim), `BotTransport` (APC pickups and drop-offs), `BotArtillery` (Arrow IV and Apollo saturation value, friends in the blast) |
| `src/core/forces/` | `ForceBuilder` (Battle Value budget, lances, deployment, balance text), `BattleValue` (simplified BV 2), `BvSkill` (pilot skill multiplier), `DesignFilter` (catalog: tech filter, OmniMech groups), `HomingBv` (TAG surcharge for homing Arrow IV), `Deployment` (zones before turn 1) |
| `src/core/util/` | `Dice` (seedable), `MinHeap`, `JsonFile` |
| `src/view/hex_layout.gd` | Hex ↔ world space, level height, facing → yaw |
| `src/view/map/` | `MapView` (MultiMesh prisms per terrain), `HexMesh`, `WoodsProps` + `VxTrees` (voxel conifers/broadleaf, swaying `vx_foliage.gdshader`), `WaterSurfaces`, `BridgeProps` + `VxBridgeGen` (voxel deck, parapets, pier; cosmetic scars from hits), `BuildingProps` (voxel buildings, see-through with a 'Mech inside, cosmetic wall scars from hits) + `VxBuildingGen`/`VxBuildingStyles` (procedural voxel building per class), `GroundScatter` + `VxPlants` (voxel grass, flowers, bushes, rocks, rubble chunks), `FireProps` (looping voxel fire + soot, `vx_flame.gdshader`; fog), `ObjectiveMarkers` + `MineMarkers`, `HexHighlighter`, `HexPicker` (tap → hex), `FacingMarker` |
| `src/view/env/` | `BattleEnvironment` (Condition-driven sky and fog), `BattleWeather` (camera-following rain/snow, temperature shimmer, night searchlights); `src/view/shaders/heat_shimmer.gdshader` (mobile-safe interference) |
| `src/view/shaders/terrain.gdshader` | Triplanar terrain; voxel-pixel ground pattern per `TerrainType.pattern` (grass, rocks, paving, rubble, riverbed, forest) |
| `src/view/shaders/shot.gdshader` | Shared beam/tracer/shock-ring material (per-instance color and fade; Mobile ignores `transparency`) |
| `src/view/units/` | `UnitView` (animation, prone/wreck pose), `UnitsLayer`, `Nameplates` (plates over 'Mechs the selected one sees), `SpriteMech` (sprite sets from `assets/mechs/`, see `docs/graphics/sprite-integration.md`), `PlaceholderMech` (fallback), `UnitVoxels` (voxel-first model selection and event-to-rig adapter) |
| `src/view/vox/` | Claude's voxel 'Mechs (separate from the Voxel Mech Lab): `VxModel` (text format, `docs/graphics/voxel-model-format.md`), `VxRefine` (2× subdivide, bevels, seams), `VxPart` + `VxMesher` (greedy mesher), `VxDamage` (record sheet → voxels), `VxMech`, `VxGrid` (static voxel props → one mesh), `VxBlast` (one-shot voxel explosions, `vx_blast.gdshader`), `VxAnim` + `VxStrike` (attacks, flinch), `VxLegs`/`VxGait` (normal + reverse-jointed legs), `VxVolley`, `VxFx`/`VxTrails`, `VxShowcase` test scene, `VxRenderCache` (shared undamaged meshes, damage orders kept per recipe) |
| `src/view/camera/` | `CameraRig` (orbit/pan/zoom/tilt, cinematic poses), `CameraFraming` (attacker + target beside the side panel), `CinematicDirector` (cosmetic event-driven shot queue), `TouchGestures` (touch + mouse) |
| `src/view/settings/` | `GameSettings` (explanation level, computer level, cinematic toggle, audio volumes/mute, saved to user://) |
| `src/view/audio/` | `BattleAudio` (pooled GameEvent sound with voice cap), `BattleAudioCues` (event sound categories), `BattleAudioSettings` (pause-menu sliders/mute); clips and licenses in `docs/audio-credits.md` |
| `src/view/hud/` | `BattleHud` (buttons/labels, emits intents only), `BattlePauseMenu` (modal pause/save/exit), `CombatLogView`, `RecordSheetView`, `AssetSheetView`/`VehicleSheetView`/`BaSheetView` (support unit sheets), `AttackPanel`, `SafeArea` (notch insets, `watch` for phone flips), `LessonCard` (tutorial cards), `RollFeed` (recent dice rolls, top right), `SinkButtons` (heat sink and stealth armor switches, Combat Intuition focus) |
| `src/view/battle/` | `battle_scene.gd` (composition root, wiring, autosave and recorder), `replay_scene.gd` (read-only playback), `MovementInput`, `AttackInput` (weapon + physical phases), `BattleAimOverlay` (LOS beam, terrain modifier cells, facing arcs), `AimGuideData` (color from LineOfSight and ToHitCalc outcomes), `AttackView` (its panel, tip and options), `AttackRows` (side-panel rows), `AimPicker` (aimed-shot button), `TagInput` (TAG button), `MascInput` (MASC button), `UnitCycler` (Next button, camera on your units), Hint button (`on_hint` in `MovementInput`/`AttackInput`), `TransportInput` (Board/Unload), `UndoInput` (training Undo move button), `BotDriver` (runs computer sides), `HiddenInput` (reveal / point-blank / combat drop buttons), `BattleFx` (voxel blasts for hits, ammo explosions, kills, collapses; building wall scars), `BattleHitFx` (location/rear hit impacts and camera shake), `BattleSmoke` (persistent destroyed-location smoke and Unit.heat glow/steam), `BattleScars` (map scars and wreck smoke), `BattleScarHistory` (rebuild marks from event ledger), `BattleLaunch` |
| `src/view/campaign/` | `CampaignScreen` (Warchest, contract board, last report, roster; opened from the launcher via `BattleLaunch.open_campaign`), `ContractCard` (one offer with option toggles), `SupportPanel` (Support Points buttons), `MarketPanel` ('Mechs for sale, Sell), `AbilityPanel` (formation button, Learn an ability), `CampaignStore` (`user://campaign.json`, pending battle roster, write-back at game over), `CampaignLaunch` (contract battle: ready lance vs `EnemyForce`, mission, options, random map), `MapCampaignScreen` (map campaign: region, lance orders, battles, log; `BattleLaunch.open_map_campaign`) + `MapZoneGrid` (zone buttons) + `MapLancePanel` (lance and battle rows), `MapCampaignStore` (`user://map_campaign.json`, pending meeting + both rosters, write-back and end of day), `MapBattlePanel` (FIGHT/DELEGATE rows), `AutoplayOverlay` (delegated battle progress), `BattleInProgress` (resume or drop a saved campaign battle), `LancePanel` (deploy toggle), `CompanyCards` (record, bankruptcy) |
| `src/view/academy/` | `forensics_scene.gd` (Tactical Academy post-battle ledger, stats, replay links) |
| `src/view/menu/` | `ForceBuilderScreen` (catalog + Forces/Battlefield pages, Continue), `UiSkin` (shared color/spacing/style vocabulary, `install` styles stock controls), `ForceCatalog` (searchable and paginated unit list, weight class chips, sort), `ForceCatalogCard`/`ForceCatalogQuery` (search, class filter, sort), `ForceRosterPanel` (live two-side BV summary), `ForceBuilderSetup` (progressive options), `TrainingScreen` (training campaign list, rules notebook, saves results), `MapPicker`/`MapChoice`/`MapPreview` (map, size, seed, preview), `UiKit`, `GameLauncher` (first screen: training, campaign, map campaign, rules drills, quick battle, force builder, labs), `DrillScreen` (`scenes/drills.tscn`, rules quiz), `QuickBattle` (two matched starter lances, random map) |
| `data/` | `terrain.json`, `weapons.json`, `construction.json`, `bv_skill.json`, `units/*.json`, `assets/*.json` (Asset cards), `vehicles/*.json` (combat vehicle sheets), `battle_armor/*.json` (battle armor squads), `maps/*.json`, `scenarios/*.json`, `missions/standard.json`, `map_themes.json`, `voxels/*.json` — see `docs/data-formats.md` |
| `tests/` | `run_tests.gd` runner, `test_case.gd` base + fixtures, `LoadedDice` (scripted rolls), `fixtures/units/` (made-up loadouts for rule tests, ids `test_*`), `SimBot` (whole-game smoke test), `unit/test_*.gd` |
| `tools/capture.gd` | Render to PNG for visual checks (modes: voxel, audio, hitfx, scars, aim, arcs, weather=night/rain/snow/fog/heat/cold/wind, launcher, readout, saves, select, attack, sheet, rolls, menu, setupmenu, clanmenu, map=<id>, gen=<theme>:<seed>, tutorial, training, notebook, campaign) |
| `tools/voxel_battle_bench.gd` | Headless 8/16-'Mech triangle and per-frame CPU timing (not device GPU FPS) |
| `tools/map_report.gd` | Generated maps as text + terrain mix (`-- <theme|all> <seed> [wide] [high]`), for tuning themes |
| `tools/map_quality_report.gd` | Mobility and sight-line numbers per theme as JSON lines (`-- <seeds>`), see `docs/map-playability.md` |
| `tools/design_report.gd` | Weight, armor, BV and free slots per design (`-- <id filter>`), for writing new designs |
| `tools/props_capture.gd` | Close-up PNG of map props (`-- out.png [map.json] [yaw] [dist] [hex]`) |
| `tools/map_campaign_smoke.gd` | Launcher → map campaign → order → battle → write-back and next day (CI) |
| `tools/campaign_smoke.gd` | Launcher → campaign → start company → battle → game over → report written back (CI) |
| `tools/ui_smoke.gd` | Plays turns through the battle scene's input handlers headless (CI); `-- city` also shoots buildings |
| `scenes/` | `menu.tscn` (force builder) → `main.tscn` (battle); `battle_replay.tscn` (read-only timeline), `battle_forensics.tscn` (Academy) |
| `docs/` | `architecture.md`, `battle-save-replay.md`, `tactical-academy.md`, `rules-coverage.md`, `data-formats.md`, `PLANNING.md` (Android status, roadmap), `voxel-mech-prototype.md` (lab), `graphics/voxel-integration-plan.md` (voxel art into the battle) |
| `export_presets.cfg` | Android export preset; `.github/workflows/android.yml` builds an APK on manual run only |

## Battle save/replay discipline
- Rules code remains authoritative. Save snapshots include every record-sheet and turn field and **both** RNG seed and live state. Replay decodes snapshots and never runs actions or dice.
- Changes to runtime `Unit`, `GameState`, `MissionState`, `MapTile`, or related objects must update the explicit `BattleFields.names()` allowlist and save round-trip tests; bump `BattleSave.VERSION` for incompatible files.
- Save files are compressed data in `user://`, not scripts, and the replay archive is separate from the quick-save. See `docs/battle-save-replay.md`.
- Always exercise `tests/unit/test_battle_save.gd` and CI after changes to combat serialization or replay. Do not build an APK unless asked.

## Commands
```sh
godot --headless --import                      # once per fresh clone (class cache)
godot --headless -s tests/run_tests.gd         # all tests; append `-- movement` to filter
godot --headless --quit-after 30               # smoke-run main scene, catches script errors
godot --headless -s tools/ui_smoke.gd          # play 4 turns through the battle UI
xvfb-run -a godot --rendering-method gl_compatibility --resolution 1280x720 \
  -s tools/capture.gd -- /tmp/shot.png attack  # screenshot (select|attack|sheet|menu)
```
Run tests + smoke run before every commit. CI runs both (`.github/workflows/ci.yml`).

## Conventions
- Coordinates: `Vector2i(q, r)` axial; move-search keys `Vector3i(q, r, facing)`.
- Levels are integers; water hexes: `level` = surface, `floor_level()` = bottom.
- Randomness only via the controller's `Dice` (seeded games replay identically).
- Explanation text is our own wording; never paste rulebook text.
- Mark unverified rules interpretations with `# TODO(rules): ...` and list them in rules-coverage.
- Use Godot 4.5 APIs; no C# (experimental on Android).
