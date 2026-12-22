"""Fetch one skill's upstream Git repository for local inspection. No installation."""
import argparse
import re
import subprocess
from pathlib import Path
from catalog import items, validate


def fetch(name, dest, dry):
    validate()
    row = next((r for r in items if r.get("skill") and name in (r["skill"],r["name"])), None)
    if not row:
        raise SystemExit("Unknown skill. See catalog/skills.md")
    name = row["skill"]
    url = row["url"]
    if url.startswith("skills/"):
        print("Included:", url)
        return
    match = re.fullmatch(r"https://github\.com/([\w.-]+/[\w.-]+)/tree/([0-9a-f]{40})(?:/([\w./-]+))?", url)
    if not match:
        raise SystemExit("Open the upstream link manually")
    repo, ref, folder = match.groups()
    if ".." in repo or ".." in (folder or ""):
        raise SystemExit("Invalid source")
    dest = dest.resolve() / name
    skill = dest / (folder or ".") / "SKILL.md"
    if not skill.is_relative_to(dest):
        raise SystemExit("Invalid skill path")
    print(url, "->", skill, flush=True)
    if dry:
        return
    dest.mkdir(parents=True, exist_ok=False)

    def git(*args):
        subprocess.run(["git", "-C", str(dest), *args], check=True)

    git("init", "--quiet")
    git("config", "core.longpaths", "true")
    git("remote", "add", "origin", "https://github.com/" + repo + ".git")
    git("fetch", "--depth=1", "--no-tags", "origin", ref)
    git("checkout", "--detach", "FETCH_HEAD")
    git("diff-files", "--quiet")
    if not skill.is_file() or not skill.resolve().is_relative_to(dest):
        raise SystemExit("Check the upstream layout. SKILL.md was not found at its expected path.")
    print("Review the license, instructions, scripts and shared dependencies before using this skill.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("folder", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    opts = parser.parse_args()
    fetch(opts.name, opts.folder, opts.dry_run)
