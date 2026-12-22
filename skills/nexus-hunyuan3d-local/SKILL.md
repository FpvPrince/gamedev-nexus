---
name: nexus-hunyuan3d-local
description: Generate geometry from a PNG with local ComfyUI and Hunyuan3D 2.0.
---

# nexus-hunyuan3d-local

Start with a single, isolated view. Verify the source image rights and the checkpoint terms. Keep source and output separate.
1. Inspect the ComfyUI API graph in `workflows/hunyuan.json` relative to this skill folder. Locate an existing local ComfyUI instance and compare the graph with its /object_info. Never submit to a remote service by default.
2. Confirm that the exact checkpoint is present. Copy the PNG into the local input directory without overwriting anything. Set the LoadImage filename and a unique output prefix. The graph needs wrapping in a prompt field for POST /prompt.
3. Only when generation was requested, submit once, record the prompt ID, and query /history/{id}. If interrupted check /queue before retrying.
4. Inspect the GLB with this skill’s `scripts/glb_report.py`, reimport it in Blender and check proportions, missing pieces, normals and silhouette. Report actual files and any missing setup. This is geometry only.
