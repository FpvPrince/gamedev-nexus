"""Check Nexus-adapted samples in a disposable Godot 4.8 project."""
import argparse
from pathlib import Path
import subprocess
import tempfile
import shutil
import re

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("engine",type=Path)
p.add_argument("installed",type=Path)
args = p.parse_args()

with tempfile.TemporaryDirectory() as temp:
    project = Path(temp)
    (project/"project.godot").write_text("config_version=5\n")
    for part in ["combat","inventory"]:
        source = args.installed / ("godot-"+part+"-system") / "scripts"
        for f in source.glob("*.gd"):
            shutil.copy(f, project)
    files = sorted(project.glob("*.gd"))
    if len(files)!=24:
        raise SystemExit("Expected 23 upstream scripts plus the new hurtbox")
    def run(*flags):
        proc = subprocess.run([args.engine.resolve(),"--headless","--path",project,*flags],
            capture_output=True,encoding="utf8",errors="replace",timeout=45)
        log = proc.stdout+proc.stderr
        if proc.returncode or re.search("ERROR:|Parse Error|SCRIPT ERROR",log):
            raise SystemExit(log)
        return log
    run("--import")
    for f in files:
        run("--check-only","--script","res://"+f.name)
    shutil.copy(Path(__file__).with_name("smoke.gd"), project)
    result = run("--quit-after","120","--script","res://smoke.gd")
    if "NEXUS_OK" not in result:
        raise SystemExit(result)
    print("PASS 24 scripts and combat, team, invincibility, inventory and weight tests")
