"""Check all skill snapshots without activating them in an agent."""
import tempfile
import re
from pathlib import Path
from install import plan, stage, registry, validate

validate()
with tempfile.TemporaryDirectory() as temp:
    base = Path(temp)
    for i, key in enumerate(registry):
        print("Checking", key, flush=True)
        entries = plan([key], related=True)
        directory = base/str(i)
        stage(entries, base, directory)
        for name in entries:
            target = directory/name
            body = (target/"SKILL.md").read_text(encoding="utf-8-sig")
            for link in re.findall(r"\]\(((?:\.\./|\./|scripts/|references/|assets/)[^\s)#]+)\)", body):
                if not (target/link).is_file():
                    raise ValueError(f"Missing reference in {name}: {link}")
        if "text-to-blender" in entries:
            refs = directory/"text-to-blender"/"references"
            for note in ("intent-routing.md", "code-execution-rules.md", "mcp-backends.md"):
                assert (refs/note).is_file()
    print("PASS", len(registry), "skill selections and optional companions")
