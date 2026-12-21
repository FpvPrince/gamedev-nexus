---
name: nexus-texture
description: Generate seamless wood textures and review material maps.
---

# Textures for Godot

Resolve scripts relative to this skill folder. Write output to the project workspace.

1. Run python scripts/tile.py wood --size 512 --seed 1729 to create procedural wood planks. For other materials, build a Material Maker graph or use nexus-concept with --tile and the spinagon nodes for base color.
2. Inspect a 3×3 repeat and offset both axes by half a tile. Check seams without baked lighting. Derive normals from height using wrapped neighbors. Keep the grain direction consistent across maps.
3. Treat base color as sRGB and other maps as data. Set wood metallic to zero. Review normal_gl under side lighting at the actual UV scale. Save the parameters and a preview if rendering is available.
