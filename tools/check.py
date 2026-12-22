"""Offline smoke tests. Writes only inside a temporary directory."""
import json
import shutil
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path
from xml.etree import ElementTree
from install import registry, plan, install
from catalog import ROOT, validate, items

validate()
assert len(registry) == sum(bool(r.get("skill")) for r in items)
for key in registry:
    plan([key], related=True)
try:
    plan(["godot-gdscript","godot-core"])
except ValueError as e:
    assert "Two sources" in str(e)
else:
    raise AssertionError("Expected a collision for two godot-gdscript versions")
payload = (ROOT/"index.html").read_text(encoding="utf8").split("const items=", 1)[1].split(";\nconst get",1)[0]
assert json.loads(payload)==items
skills = {r["name"]: r for r in items if r["category"] == "Skills"}
assert len(skills) == sum(r["category"] == "Skills" for r in items)
for parents, companions in [
    (["godot-core", "godot-testing-debug"], ["godot-gdscript-el4cteo", "godot-csharp"]),
    (["animation-quality-gate", "reference-to-3d", "multiview-fit-loop"], ["text-to-blender"]),
]:
    for parent in parents:
        base = skills[parent]["url"].rsplit("/", 1)[0]
        for companion in companions:
            assert skills[companion]["url"] == base + "/" + companion.removesuffix("-el4cteo")

for f in (ROOT / "assets").glob("*.svg"):
    ElementTree.parse(f)
for row in items:
    assert row["url"] in (ROOT / "index.html").read_text(encoding="utf8")
    if row.get("skill"):
        assert row["license"], row["name"]
        subprocess.run([sys.executable,str(ROOT/"tools/fetch_skill.py"),row["skill"],".","--dry-run"],
                       check=True,stdout=subprocess.DEVNULL)
with tempfile.TemporaryDirectory() as folder:
    cwd = Path(folder)
    bundled = [r["skill"] for r in items if r["url"].startswith("skills/")]
    install(bundled, cwd/"profile")
    assert all((cwd/"profile"/key/"SKILL.md").is_file() for key in bundled)
    try:
        install(bundled, cwd/"profile")
    except FileExistsError:
        pass
    else:
        raise AssertionError("Installer replaced an existing skill")
    def run(path, *params):
        return subprocess.check_output([sys.executable,str(ROOT/path),*params],cwd=cwd)
    run("skills/nexus-texture/scripts/tile.py", "wood", "--size", "64")
    images = list((cwd/"wood").glob("*.png"))
    assert len(images)==4
    for img in images:
        assert struct.unpack(">II", img.read_bytes()[16:24]) == (64,64)
    run("skills/nexus-sfx/scripts/fx.py", "hit.wav", "hit")
    run("skills/nexus-music/scripts/loop.py", "music.wav")
    for name, frames in [("hit.wav",22050),("music.wav",352800)]:
        with wave.open(str(cwd/name),"rb") as audio:
            assert audio.getnframes()==frames
    run("skills/nexus-concept/scripts/graph.py","concept.json")
    assert len(json.loads((cwd/"concept.json").read_text())["prompt"])==7
    assert json.loads((ROOT/"workflows/hunyuan.json").read_text())["2"]["class_type"]=="LoadImage"
    payload = b'{"asset":{"version":"2.0"}} '
    (cwd/"test.glb").write_bytes(struct.pack("<4sIII4s",b"glTF",2,20+len(payload),len(payload),b"JSON")+payload)
    assert json.loads(run("tools/glb_report.py","test.glb"))["triangles"]==0
    for name in ("nexus-blender-review", "nexus-hunyuan3d-local"):
        copied = shutil.copytree(ROOT / "skills" / name, cwd / name)
        instructions = (copied / "SKILL.md").read_text(encoding="utf8")
        report = copied / "scripts/glb_report.py"
        assert "scripts/glb_report.py" in instructions
        assert report.read_bytes() == (ROOT / "tools/glb_report.py").read_bytes()
        assert json.loads(run(report, "test.glb"))["triangles"] == 0
        if name == "nexus-hunyuan3d-local":
            assert "workflows/hunyuan.json" in instructions
            graph = copied / "workflows/hunyuan.json"
            assert graph.read_bytes() == (ROOT / "workflows/hunyuan.json").read_bytes()
print("PASS",len(items),"entries, local paths, SVG, audio, maps, workflows and GLB")
