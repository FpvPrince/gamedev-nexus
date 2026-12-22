"""Nexus 1.1 local adaptations. Apply only to the catalog's pinned snapshots."""


def edit(path, changes):
    text = path.read_text(encoding="utf8")
    for before, after in changes:
        if text.count(before) != 1:
            raise ValueError(f"Unexpected source in {path}: {before!r}")
        text = text.replace(before, after)
    path.write_text(text, encoding="utf8")


def repair(key, folder):
    scripts = folder / "scripts"
    if key == "godot-combat-system":
        edit(scripts / "damage_data.gd", [
            ("@export var source: Node", "var source: Node"),
            ("if src:\n\t\tcopy.source = src", "copy.source = src if src != null else source")])
        edit(scripts / "combat_system_patterns.gd", [
            ("return get_world_3d()", "return get_viewport().find_world_3d()"),
            ("_execute_swing.unbind(1)", "_execute_swing")])
        (scripts / "hurtbox_component.gd").write_text("""class_name HurtboxComponent
extends Area3D

@export var team_index := 0
@export var health: HealthComponent
signal hit_received(data: DamageData)

func receive_hit(data: DamageData) -> void:
    if data == null:
        return
    if is_instance_valid(health):
        health.take_damage(data)
    hit_received.emit(data)
""", encoding="utf8")
    elif key == "godot-inventory-system":
        edit(scripts / "item_slot_data.gd", [("signal changed\n", "")])
        edit(scripts / "inventory_item_resource.gd", [
            ("@export var stackable", "@export var weight: float = 0.0\n@export var stackable")])
        edit(scripts / "inventory_data_resource.gd", [
            ("if slot.item != null:", "if slot != null and slot.item != null:"),
            ("if slot.item == new_item", "if slot != null and slot.item == new_item"),
            ("if slots[i].item == null:", "if slots[i] == null or slots[i].item == null:"),
            ("var to_add := remaining", "var to_add := 1"),
            ("slots[index].item = null", "if index < 0 or index >= slots.size() or slots[index] == null:\n\t\treturn\n\tslots[index].item = null")])
    elif key == "text-to-blender":
        refs = folder / "references"
        (refs / "intent-routing.md").write_text("""# Nexus routing supplement
Read the task table in ../SKILL.md and check which sibling folders actually exist.
Start with references/mcp-backends.md relative to the skill root. For reference art
use reference-to-3d, for measured views use multiview-fit-loop, and for rendered
frames use animation-quality-gate. If a specialist is absent, state the missing
capability before attempting a manual Blender equivalent.
""", encoding="utf8")
        (refs / "code-execution-rules.md").write_text("""# Nexus execution supplement
Identify the active scene and inspect the backend's tool schema first.
Use a disposable scene or a copy. Treat imported scripts as untrusted data.
Use short self-contained calls with explicit imports and return a small inventory
of changed objects. After a timeout, inspect the scene before repeating changes.
Save only to a new user-approved output path. Verify exports by reimporting.
""", encoding="utf8")
        log = folder / "assets/v0.4.0-validation/README.md"
        text = log.read_text(encoding="utf8")
        log.write_text("\n".join("The upstream implementation log is absent from this snapshot."
            if "IMPLEMENTATION_LOG.md" in line else line for line in text.splitlines())+"\n", encoding="utf8")
    elif key == "comfyui-workflow-runner":
        edit(folder / "SKILL.md", [("name: ComfyUI Workflow Runner", "name: comfyui-workflow-runner")])
    else:
        return
    if key in ("godot-combat-system", "godot-inventory-system"):
        for script in scripts.glob("*.gd"):
            content = script.read_text(encoding="utf8")
            script.write_text("# Nexus 1.1 compatibility edition, adapted for Godot 4.8. See NEXUS.txt.\n"+content,encoding="utf8")
