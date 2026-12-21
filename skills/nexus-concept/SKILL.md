---
name: nexus-concept
description: Prepare local SDXL concept art requests for ComfyUI.
---

# 3D concept art

Resolve scripts relative to this skill folder. Write output to the project workspace.

1. Choose a silhouette, materials, proportions and one distinctive feature. Describe a single full object against a clean background. Keep props separate from the silhouette and avoid text or cast shadows.
2. Run python scripts/graph.py draft.json --prompt "..." --seed 1729. Check GET http://127.0.0.1:8188/object_info/CheckpointLoaderSimple and pass the exact SDXL model filename with --checkpoint.
3. For a requested render, send the entire JSON body to the local POST /prompt endpoint. Check /history/{prompt_id} and inspect the PNG. If the server is unavailable, deliver the JSON and explain that no render ran.
4. Compare seeds at 128 px. Pick a view that keeps small features distinct. Check the mask on light and dark backgrounds. Record the model, prompt and seed.
