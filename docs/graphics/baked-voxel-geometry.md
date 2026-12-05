# Build-time voxel geometry

The Android export can package precompiled ordinary battle models. The default trial
bakes all starter-formation Mech paths plus the default skirmish. Manual Android
workflow dispatch can select `all` for every distinct playable Mech path. Support
units and the separate opt-in 150k display tier are unchanged.

After stamping data/build_info.json and importing the project with Godot 4.5.2:

```sh
godot --headless -s tools/bake_voxel_geometry.gd -- starter
# or: -- all (larger package and longer build)
# or: -- smoke (one real Atlas used by CI)
```

The compiler runs the existing recipe rasterizer, connectivity repair and CPU
mesher. Each independently compressed .vxb file contains the original final
voxel dictionaries, rig/socket metadata, paint bounds, touching cells and mesh
arrays. It contains no engine Objects. The compiler compares the complete
round-trip payload and cell insertion order; the latter preserves seeded
cosmetic damage. The APK workflow verifies all generated blobs are included.
Generated files are ignored by Git and rebuilt for each stamped APK.

At runtime, the existing single worker reads only the selected models. The
main thread still assembles the rig, uploads meshes, and applies the live
damage record. Reserve and synchronous model paths can read the same blobs.
Invalid, missing or revision-mismatched bundles fall back to authored recipes.
The editor always reads recipes unless an integration test explicitly opts in.
The bounded compressed envelope and checksum detect truncated/corrupt files.
No GPU resources are stored on disk and Android cache limits are unchanged.

CI bakes one real Atlas and exercises compiled and fallback paths together in
the staged battle smoke. A separate unit test checks exact data, damage order,
revision mismatch, checksum rejection and missing-file fallback. The compiler
prints per-model byte/time counts, total coverage and size. Startup diagnostics
record MODEL_BAKE decode time. Measure actual cold-start elapsed time on device
before claiming a speedup or expanding the default catalog.
