<p align="center">
<picture><source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg"><img src="assets/banner.svg" alt="Acorn · banner" width="100%"></picture>
</p>

<p align="center">
<a href="#quick-start">Quick start</a> &nbsp; · &nbsp; <a href="#agent-skills">Agent skills</a> &nbsp; · &nbsp; <a href="https://github.com/FpvPrince/acorn-gamedev-toolkit/archive/refs/heads/main.zip"><b>Download ZIP</b></a> &nbsp; · &nbsp; <a href="CONTRIBUTING.md">Contribute</a>
</p>

<p align="center">
<a href="catalog/godot.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/godot-light.svg"><img src="assets/godot.svg" alt="Acorn · godot" width="49%"></picture></a>
<a href="catalog/blender.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/blender-light.svg"><img src="assets/blender.svg" alt="Acorn · blender" width="49%"></picture></a><br>
<a href="catalog/skills.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/skills-light.svg"><img src="assets/skills.svg" alt="Acorn · skills" width="49%"></picture></a>
<a href="catalog/tools.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/tools-light.svg"><img src="assets/tools.svg" alt="Acorn · tools" width="49%"></picture></a>
</p>

# Acorn GameDev Toolkit

Find a Godot plug-in, choose a Blender tool or try a local workflow for generating assets. Acorn indexes **254 resources** and includes six agent skills, Python utilities and a ComfyUI workflow.

| Collection | Entries | What you can do |
| --- | ---: | --- |
| [Godot](catalog/godot.md) | 65 | Prototype movement, combat, cameras, UI and inventory systems |
| [Blender](catalog/blender.md) | 73 | Refine meshes, rig characters, bake materials and export assets |
| [Agent skills](catalog/skills.md) | 67 | Use six bundled skills or explore 61 upstream skills |
| [Creative and production tools](catalog/tools.md) | 49 | Work with 3D generation, images, sound, music and profiling |

## Quick start

[Download the ZIP](https://github.com/FpvPrince/acorn-gamedev-toolkit/archive/refs/heads/main.zip), extract it and open **index.html** in your browser. Search by task, name or license offline. Follow a resource link to get the current release from its author.

With Python 3.10 or later, run these commands from the repository root. The examples use the standard library and run on a CPU.

```sh
python tools/catalog.py blender rig
python tools/catalog.py --license MIT godot
python skills/acorn-texture/scripts/tile.py wood --size 256
python skills/acorn-sfx/scripts/fx.py swing.wav swing
python skills/acorn-music/scripts/loop.py theme.wav --bpm 120
```

The generators produce four wood texture maps, a sword swing and an eight-second music loop. Choose fresh output names when repeating the commands.

## Agent skills

Open the [bundled skills](skills/) and read the relevant `SKILL.md`. Copy the entire skill folder to your agent's skills directory so its scripts and references stay together.

To inspect a third-party skill, install Git and choose a temporary review folder. Preview the source first, then fetch it.

```sh
python tools/fetch_skill.py blender-core ../acorn-review --dry-run
python tools/fetch_skill.py blender-core ../acorn-review
```

The helper checks out the author's repository and prints the path to the skill. It leaves installation to you. Review the license, instructions and scripts before enabling a skill. Some projects keep dependencies in a shared folder outside the skill directory.

## From concept art to Godot

1. **Prepare a concept.** [Acorn Concept](skills/acorn-concept/) creates a request for a local SDXL workflow. Run `python skills/acorn-concept/scripts/graph.py concept.json` to write the request without submitting it. The optional `--tile` mode requires [Seamless Tiling](https://github.com/spinagon/ComfyUI-seamless-tiling).
2. **Generate a mesh.** [Acorn Hunyuan3D](skills/acorn-hunyuan3d-local/) explains how to use the [ComfyUI graph](workflows/hunyuan.json) with Hunyuan3D 2.0. Install the model weights and a compatible ComfyUI version separately. This step produces geometry only.
3. **Check the export.** Follow [Acorn Blender Review](skills/acorn-blender-review/) to inspect the silhouette, materials and animation. Run `python tools/glb_report.py model.glb` for a mesh, material and clip inventory. Reimport the model into a test scene in Godot to check scale and motion.

## Contributing and licensing

[Suggest a resource](CONTRIBUTING.md) or edit the [catalog data](catalog.json). Run `python tools/check.py` to test the included utilities offline.

The [MIT license](LICENSE) covers Acorn's original code and documentation. Linked projects, weights, datasets and assets retain their own terms. The catalog includes free resources, samples and paid alternatives. Check compatibility and usage rights for the release you plan to use.

[ISHARADJA](https://github.com/FpvPrince) &nbsp; · &nbsp; AXIOM RITE
