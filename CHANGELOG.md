# GameDev Nexus 1.1.0

## Highlights

- Browse 257 resources offline. Filter by license, usage, compatibility and runtime status. Each skill card includes an installation preview.
- Install 74 selectable skill IDs with required companions, optional related folders, pinned Git snapshots and overwrite protection. Six local skills work without Git.
- Check Python prerequisites and local ComfyUI metadata with the doctor. Run weekly source, dependency and link checks through GitHub Actions. The release includes a [health snapshot](HEALTH.md).
- Updated license labels using publisher pages, extension manifests and source repositories. The instructions for ACE-Step, ACE-Step songwriting, Forge Texture and the Material Maker guide still need license confirmation. No third-party skill archives or weights are included.

## Compatibility editions

Nexus applies [local repairs](tools/repairs.py) when installing specific pinned snapshots. The source inspection helper preserves the original files. These changes do not update upstream repositories.

- Godot combat adds a 3D hurtbox receiver, keeps the source node at runtime, preserves it across damage copies, fixes world access and connects the button without dropping arguments.
- Godot inventory supplies item weight, reuses the built-in changed signal, handles null slots and respects non-stackable items.
- Blender routing adds two locally written fallback notes and removes a link to an unavailable validation log. The ComfyUI runner uses a normalized skill ID.

## What was tested

- Godot 4.8 checked 23 adapted scripts and one new hurtbox. Runtime tests exercised damage, team filtering, invincibility, inventory stacking, empty slots and weight limits. These examples stay Experimental pending full game integration.
- Tested entries cover CLI project inspection, a missing-scene warning, valid and malformed GDScript, Godot headless syntax checks, Blender 5.3.1 environment and cube statistics, and a four-frame contact sheet.
- Bundled smoke tests cover the GLB inventory, three SFX types, music at 60, 120 and 190 BPM, and four texture maps. Graph construction and local ComfyUI metadata were inspected without running image or mesh generation.
- Network checks verify access. Source checks verify skill folders, metadata and dependency layout. They do not certify the quality of generated output, third-party executable behavior or legal suitability.
