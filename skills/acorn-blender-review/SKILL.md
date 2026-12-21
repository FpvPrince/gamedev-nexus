---
name: acorn-blender-review
description: Проверка игровой модели Blender перед экспортом в Godot.
---

# acorn-blender-review

Record the intended size, axes, use, closest camera, and moving parts. Save the source before editing.
1. Review silhouette in front, side and three-quarter views. Check stray meshes, normals, transforms, texture paths and visible joins.
2. Test moving parts across their range. Distinguish intended joints from clipping. For skinned meshes inspect extreme poses and a loop boundary.
3. Export only the asset as a new GLB. Run tools/glb_report.py from this repository. Reimport into a fresh Blender scene and compare dimensions, materials and animations.
4. Import in a disposable Godot project. Check the real camera view, grounding, scale and playback. List observed issues and any skipped checks. Keep untested steps explicitly marked.
