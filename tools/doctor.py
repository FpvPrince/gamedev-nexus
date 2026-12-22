"""Check local prerequisites without installing software, starting servers or loading models."""
import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import urllib.request
from install import registry, plan

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("skills", nargs="*")
parser.add_argument("--installed", type=Path, help="Check a profile for selected folders and dependencies")
parser.add_argument("--comfy", type=int, metavar="PORT", help="Check loopback ComfyUI node metadata")
args = parser.parse_args()
keys = args.skills or [r for r in registry if r.startswith("nexus-")]
for key in keys:
    if key not in registry:
        parser.error("Unknown skill "+key)

missing = []
def check(label, present):
    print("OK" if present else "CHECK", label)
    if not present:
        missing.append(label)

packages = {"sound":"numpy scipy matplotlib soundfile pyloudnorm pedalboard",
            "reference-to-3d":"cv2 numpy", "multiview-fit-loop":"cv2 numpy",
            "animation-quality-gate":"PIL", "music-gen":"mido"}
programs = {"godot-csharp":"dotnet","itch-publish":"butler","steam-publish":"steamcmd"}
entries = plan(keys)
print("Python",sys.version.split()[0])
if any(entry[2] for entry in entries.values()):
    check("Git on PATH for downloads", shutil.which("git"))
for name,(key,row,*_) in entries.items():
    print(name, row.get("compatibility",""),row.get("setup",""))
    if args.installed:
        check(name+"/SKILL.md", (args.installed/name/"SKILL.md").is_file())
    for mod in packages.get(key,"").split():
        check("Python module "+mod,importlib.util.find_spec(mod))
    if key in programs:
        check(programs[key]+" on PATH",shutil.which(programs[key]))
if args.comfy is not None:
    if not 1 <= args.comfy <= 65535:
        parser.error("Invalid port")
    class LocalOnly(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*args):
            return None
    try:
        client = urllib.request.build_opener(urllib.request.ProxyHandler({}), LocalOnly())
        with client.open(f"http://127.0.0.1:{args.comfy}/object_info",timeout=8) as res:
            info=json.load(res)
    except (OSError, ValueError) as e:
        raise SystemExit("ComfyUI metadata unavailable: "+str(e))
    if "nexus-hunyuan3d-local" in keys:
        graph = json.loads((Path(__file__).resolve().parents[1]/"workflows/hunyuan.json").read_text())
        for kind in sorted({v["class_type"] for v in graph.values()}):
            check(kind,kind in info)
        if "ImageOnlyCheckpointLoader" in info:
            choices=info["ImageOnlyCheckpointLoader"]["input"]["required"]["ckpt_name"][0]
            checkpoint=graph["1"]["inputs"]["ckpt_name"]
            check(checkpoint, checkpoint in choices)
    if "nexus-concept" in keys:
        for kind in ["CheckpointLoaderSimple","CLIPTextEncode","EmptyLatentImage","KSampler","VAEDecode","SaveImage"]:
            check(kind,kind in info)
        if "CheckpointLoaderSimple" in info:
            choices=info["CheckpointLoaderSimple"]["input"]["required"]["ckpt_name"][0]
            check("SDXL default checkpoint (or supply --checkpoint)", "sd_xl_base_1.0.safetensors" in choices)
        for kind in ["SeamlessTile","CircularVAEDecode"]:
            print("Optional for --tile",kind,"available" if kind in info else "missing")
sys.exit(int(bool(missing)))
