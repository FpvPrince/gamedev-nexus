---
name: nexus-sfx
description: Create sword swings, impacts and pickup sounds offline.
---

# Game sound effects

Resolve scripts relative to this skill folder. Write output to the project workspace.

1. Run python scripts/fx.py swing01.wav swing --seed 41. Choose swing, hit or coin. Generate three versions with different seeds and filenames. Check for clipping, clicks and unexpected silence.
2. Align the swing peak, roughly 170 ms after playback starts, with the fastest part of the blade motion. Play an impact only on confirmed contact. Keep the swing on a miss.
3. Use AudioStreamPlayer for UI sounds and AudioStreamPlayer3D for world sources. Test rapid attacks and the balance against music. Report which variants you listened to.
