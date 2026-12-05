# Quick battle camera stability

A reported Android crash after deployment and while moving the camera is not yet reproduced with an Android crash trace. The following mitigations address likely presentation risks and concrete input/geometry issues without changing combat rules.

* Retain nameplate panels and text labels, update their contents only on changes and keep smooth collision offsets. Reject nonfinite or offscreen projections before submitting canvas geometry.
* Ignore invalid camera gesture values and unmatched/canceled touches; keep yaw bounded.
* Android-only rendering budget: no MSAA, 85% 3D resolution (HUD remains full size), 1024 directional shadows; keep the Mobile renderer and the same model assets. Drop stale voxel mesh cache entries before the next Android battle. Intact voxel parts share their immutable original cells until damage creates a private replacement.
* CI exercises an actual Mobile Vulkan renderer under Mesa software rendering with a deterministic eight-unit QuickBattle and camera gestures, without taking a turn. This complements headless tests; it is not Android GPU verification.

If crashes persist, the decisive evidence is Android logcat around the exit (native signal, Vulkan device lost, low-memory kill, or script errors), the phone model, map theme/seed, and graphics settings.

## December 5 follow-up

A Galaxy S25 (Adreno 830, Vulkan) interrupted Woodland seed 61009 after deployment; last samples held at 60 FPS and about 172 MiB engine static memory, with up to 1.31 million rendered primitives. These samples do not prove a particular native crash cause. Pin CI and Android export templates to Godot 4.5.2 (official Android Vulkan Mobile crash fixes). Batch woods and ground scatter by mesh variant and 8×8 axial hex chunk so off-camera regions can be culled independently. Disable tree shadow casting on Android only; retain tree meshes, placement and ground scatter, which already has shadows off. More chunks may increase draw calls when the whole map is visible; profile actual Android hardware. Expanded local diagnostics distinguish process RSS from engine allocations and scene totals from submitted primitives. No Android device reproduction or native stack is implied.
