<p align="center"><img src="assets/axiom-rite.svg" width="100%" alt="AXIOM RITE / GameDev Nexus"></p>

<p align="center">
<a href="#quick-start">Quick start</a> &nbsp; · &nbsp; <a href="#agent-skills">Agent skills</a> &nbsp; · &nbsp; <a href="https://github.com/FpvPrince/gamedev-nexus/archive/refs/heads/main.zip"><b>Download ZIP</b></a> &nbsp; · &nbsp; <a href="CONTRIBUTING.md">Contribute</a>
</p>

<p align="center">
<a href="catalog/godot.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/godot-light.svg"><img src="assets/godot.svg" alt="GameDev Nexus · godot" width="49%"></picture></a>
<a href="catalog/blender.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/blender-light.svg"><img src="assets/blender.svg" alt="GameDev Nexus · blender" width="49%"></picture></a><br>
<a href="catalog/skills.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/skills-light.svg"><img src="assets/skills.svg" alt="GameDev Nexus · skills" width="49%"></picture></a>
<a href="catalog/tools.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/tools-light.svg"><img src="assets/tools.svg" alt="GameDev Nexus · tools" width="49%"></picture></a>
</p>

# GAMEDEV NEXUS · 1.1

[Release notes](CHANGELOG.md) · [Health report](HEALTH.md) · [Installation and testing](#agent-skills)

Find a Godot plug-in, choose a Blender tool or try a local workflow for generating assets. GameDev Nexus indexes **257 resources** and includes six agent skills, Python utilities and a ComfyUI workflow.

| Collection | Entries | What you can do |
| --- | ---: | --- |
| [Godot](catalog/godot.md) | 65 | Prototype movement, combat, cameras, UI and inventory systems |
| [Blender](catalog/blender.md) | 73 | Refine meshes, rig characters, bake materials and export assets |
| [Agent skills](catalog/skills.md) | 70 | Use six bundled skills or explore 64 upstream skills |
| [Creative and production tools](catalog/tools.md) | 49 | Work with 3D generation, images, sound, music and profiling |

## Quick start

[Download the ZIP](https://github.com/FpvPrince/gamedev-nexus/archive/refs/heads/main.zip), extract it and open **index.html** in your browser. Search offline by task, license, use terms, version label or test status. The ZIP includes the catalog and six local skills. External downloads stay with their authors.

With Python 3.10 or later, run these commands from the repository root. The examples use the standard library and run on a CPU.

```sh
python tools/catalog.py blender rig
python tools/catalog.py --license MIT godot
python skills/nexus-texture/scripts/tile.py wood --size 256
python skills/nexus-sfx/scripts/fx.py swing.wav swing
python skills/nexus-music/scripts/loop.py theme.wav --bpm 120
```

The generators produce four wood texture maps, a sword swing and an eight-second music loop. Choose fresh output names when repeating the commands.

## Agent skills

The installer recognizes **74 IDs** across 70 [Skills](catalog/skills.md) entries and four [Tools](catalog/tools.md) entries. The extra IDs are `acestep`, `acestep-songwriting`, `forge-texture` and `comfyui-workflow-runner`. Each installable card in the offline catalog shows its preview command.

### Install selected skills

Use Python 3.10+ and Git for remote skills. Start in a temporary review directory. The first command only prints a plan.

```sh
python tools/install.py ../review godot-testing-debug nexus-texture --dry-run
python tools/install.py ../review godot-testing-debug nexus-texture
python tools/doctor.py --installed ../review godot-testing-debug nexus-texture
```

Inspect the folders before enabling them. Copy the reviewed folders together into your agent profile. You can also use a fresh agent skills directory as the target. Existing folders are never replaced. To change an installation, prepare a clean profile and keep the old one until you finish testing.

- Required skill folders are included automatically. Add `--related` for optional siblings referenced by the selected skills and their required companions. Some names collide across authors. Use separate profiles if the installer detects a conflict.
- The installer downloads the pinned Git snapshots and copies selected folders. It never executes their scripts or installs system packages, services or model weights. Review the skill instructions and upstream license before use.
- Use `python tools/doctor.py sound music-gen` to inspect Python prerequisites. Use `python tools/doctor.py --comfy 8188` for local node and checkpoint checks. The doctor reports selected prerequisites only. Check engine versions, MCP connections, hardware and account access separately.
- Use `python tools/install.py ../examples godot-combat-system godot-inventory-system` for the locally adapted examples. Their source snapshots are LGPL-3.0. Keep the upstream license and modification notes with local copies. See [changes and test scope](CHANGELOG.md).
- `text-to-blender` gets two Nexus reference notes and a correction for the absent author log. The ComfyUI runner gets a portable folder ID.

### Inspect original sources

Open the [bundled skills](skills/) and read the relevant `SKILL.md`. Copy the entire skill folder to your agent's skills directory so its scripts and references stay together.

To inspect a third-party skill, install Git and choose a temporary review folder. Preview the source first, then fetch it.

```sh
python tools/fetch_skill.py blender-core ../nexus-review --dry-run
python tools/fetch_skill.py blender-core ../nexus-review
```

The helper checks out the author's repository and prints the path to the skill. It leaves installation to you. Review the license, instructions and scripts before enabling a skill. All upstream entries in the [skills catalog](catalog/skills.md) use a fixed commit. Keep shared files and sibling folders together when installing third-party skills.

| Skill | Companion folders from the same checkout |
| --- | --- |
| EL4CTEO’s `godot-core` and `godot-testing-debug` | Keep `skills/godot-gdscript` for GDScript or `skills/godot-csharp` for C#. Keep both for mixed projects. |
| roble3’s `animation-quality-gate`, `reference-to-3d` and `multiview-fit-loop` | Keep `plugin/skills/text-to-blender` beside the selected skills and configure Blender MCP. |

Use `godot-gdscript-el4cteo` with the fetch helper to select EL4CTEO’s version directly. Its installed folder must remain `godot-gdscript`. The separate `godot-gdscript` catalog entry comes from gamedev-skills. Choose one per agent profile to avoid a name collision.

## From concept art to Godot

1. **Prepare a concept.** [Nexus Concept](skills/nexus-concept/) creates a request for a local SDXL workflow. Run `python skills/nexus-concept/scripts/graph.py concept.json` to write the request without submitting it. The optional `--tile` mode requires [Seamless Tiling](https://github.com/spinagon/ComfyUI-seamless-tiling).
2. **Generate a mesh.** [Nexus Hunyuan3D](skills/nexus-hunyuan3d-local/) explains how to use the [ComfyUI graph](workflows/hunyuan.json) with Hunyuan3D 2.0. Install the model weights and a compatible ComfyUI version separately. This step produces geometry only.
3. **Check the export.** Follow [Nexus Blender Review](skills/nexus-blender-review/) to inspect the silhouette, materials and animation. Run `python tools/glb_report.py model.glb` for a mesh, material and clip inventory. Reimport the model into a test scene in Godot to check scale and motion.

## Reading the catalog

**Tested** marks a documented smoke test. **Experimental** covers adapted examples and workflows that still need integration testing. **Unverified** means there is no release-level runtime test. A reachable link alone never earns Tested status.

Version labels record upstream minimums, documentation editions or tested engine versions. The version filter matches labels exactly. Use search to match a range of labels. Commercial filters are navigation aids. Check the specific license for redistribution, attribution, source obligations and model restrictions. An unconfirmed item needs an upstream rights check before use.

## Contributing and licensing

[Suggest a resource](CONTRIBUTING.md) or edit the [catalog data](catalog.json). Run `python tools/check.py` to test the included utilities offline.

The [MIT license](LICENSE) covers GameDev Nexus's original code and documentation. Linked projects, weights, datasets and assets retain their own terms. The catalog includes free resources, samples and paid alternatives. Check compatibility and usage rights for the release you plan to use.

[ISHARADJA](https://github.com/FpvPrince) &nbsp; · &nbsp; AXIOM RITE

---

<p align="center"><a href="https://github.com/FpvPrince">ISHARADJA</a> &nbsp; / &nbsp; <a href="https://datadiver-ru.github.io/">AXIOM RITE</a> &nbsp; / &nbsp; <a href="mailto:isharadja69@gmail.com">isharadja69@gmail.com</a></p>
