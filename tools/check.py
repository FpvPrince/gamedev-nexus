"""Offline smoke tests. Writes only inside a temporary directory."""
import json
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path
from xml.etree import ElementTree
from catalog import ROOT, validate, items

validate()
for f in (ROOT / "assets").glob("*.svg"):
    ElementTree.parse(f)
for row in items:
    assert row["url"] in (ROOT / "index.html").read_text(encoding="utf8")
    if row["category"] == "Skills":
        subprocess.run([sys.executable,str(ROOT/"tools/fetch_skill.py"),row["name"],".","--dry-run"],
                       check=True,stdout=subprocess.DEVNULL)
with tempfile.TemporaryDirectory() as folder:
    cwd = Path(folder)
    def run(path, *params):
        return subprocess.check_output([sys.executable,str(ROOT/path),*params],cwd=cwd)
    run("skills/acorn-texture/scripts/tile.py", "wood", "--size", "64")
    images = list((cwd/"wood").glob("*.png"))
    assert len(images)==4
    for img in images:
        assert struct.unpack(">II", img.read_bytes()[16:24]) == (64,64)
    run("skills/acorn-sfx/scripts/fx.py", "hit.wav", "hit")
    run("skills/acorn-music/scripts/loop.py", "music.wav")
    for name, frames in [("hit.wav",22050),("music.wav",352800)]:
        with wave.open(str(cwd/name),"rb") as audio:
            assert audio.getnframes()==frames
    run("skills/acorn-concept/scripts/graph.py","concept.json")
    assert len(json.loads((cwd/"concept.json").read_text())["prompt"])==7
    assert json.loads((ROOT/"workflows/hunyuan.json").read_text())["2"]["class_type"]=="LoadImage"
    payload = b'{"asset":{"version":"2.0"}} '
    (cwd/"test.glb").write_bytes(struct.pack("<4sIII4s",b"glTF",2,20+len(payload),len(payload),b"JSON")+payload)
    assert json.loads(run("tools/glb_report.py","test.glb"))["triangles"]==0
print("PASS",len(items),"entries, local paths, SVG, audio, maps, workflows and GLB")
