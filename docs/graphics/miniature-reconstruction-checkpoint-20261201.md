# Oldest-first miniature reconstruction — first checkpoint

Art authorization: UrbanMech primary and detail passes approved in the project. User extended the same process to all models last substantially sculpted before the four-day cutoff (November 26 local / November 27 UTC boundary). This is a **partial checkpoint**, not a claim that the entire catalog has been rebuilt.

The 2026-11-27 catalog migration changed storage, not geometry. History review of pre-migration paths found Hunchback (2026-11-20 20:53 UTC), Catapult (2026-11-20 21:07 UTC), and the oldest paired-tier cohort including Wolverine (2026-11-23 01:25 UTC). Some standalone weapon variants were revised on November 22; reconcile those and their current parent-chassis sources before moving on to the next dated cohort. The recent Marauder-family branch is not changed.

| Family | Art basis | Subassemblies | Finished detailed cells |
| --- | --- | ---: | ---: |
| Hunchback HBK-4G | Catalyst Inner Sphere Urban Lance plastic | 21 | 36,029 |
| Catapult CPLT-C1 | Catalyst 2019 A Game of Armored Combat plastic | 22 | 50,328 |
| Wolverine WVR-6R | Catalyst assembled premium miniature and separate component reference | 19 | 98,196 |
| UrbanMech UM-R60 | Approved prior Catalyst plastic reconstruction | 16 | 110,126 |

References: [Hunchback](https://www.rpgminihunter.com.au/products/hunchback-battletech-inner-sphere-urban-lance-set-catalyst-game-lab), [Catapult](https://www.philibertnet.com/en/battletech/89687-battletech-a-game-of-armored-combat-856232002707.html), [Wolverine](https://store.catalystgamelabs.com/products/battletech-premium-miniature-wolverine).

Authored primary lofts and named moving/damage subassemblies; add finer armor detail only after geometry gates pass. No additional voxel mass from fine detail. Both coarse and detailed independent Python raster checks passed for all four families: global connectivity, per-part connectivity, nonoverlap, structural backing, and forward muzzle clearance. Catapult preserves fifteen separate openings on each mirrored launcher; Hunchback/Catapult/Wolverine retain armor and structure in all eight locations. Photo registration is provisional: references informed anatomy, but camera and stance have not been quantitatively fitted and these are not fidelity scores. Rendered in software, not Godot. Existing Godot 4.5 rules, rig, damage, smoke, and performance tests remain required before promotion.

The two single-recipe models use opt-in detail_subdivide so a caller requesting an authored coarse grid does not apply fine-grid coordinates. Old untagged recipes retain their loader semantics. Logical recipe IDs, paths, and family shard membership remain unchanged. Wolverine's detailed source keeps its existing base source link and replaces parts to carry independent fine detail. The catalog index offsets are regenerated for only the six changed records. No rules, unit designs, signing, Android builds, or recent Marauder source changes.

Next: date-check older standalone variants against their parent chassis and then continue paired-tier models oldest to newest. Review all dependent overlays, both voxel pipelines where applicable, and legacy provenance tests before merging.
