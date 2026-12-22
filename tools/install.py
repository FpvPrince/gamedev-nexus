"""Install reviewed agent skill folders from the Nexus lock data. Never run downloaded scripts."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from catalog import ROOT, items, validate
from repairs import repair

registry = {r["skill"]: r for r in items if r.get("skill")}
remote = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)/tree/([a-f0-9]{40})(?:/([\w./-]+))?")


def split(row, field):
    return row.get(field, "").split(", ") if row.get(field) else []


def plan(keys, related=False):
    result, visiting = {}, set()

    def add(key, row):
        url = row["url"]
        if url in visiting:
            raise ValueError("Dependency cycle at " + key)
        if url.startswith("skills/"):
            repo, ref, folder = "", "", url
        else:
            match = remote.fullmatch(url)
            if not match or ".." in url:
                raise ValueError("Source must be pinned: " + url)
            repo, ref, folder = match.groups()
        name = folder.split("/")[-1] if folder else key
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
            raise ValueError("Unsafe folder " + name)
        if name in result:
            if result[name][1]["url"] != url:
                raise ValueError(f"Two sources use {name}. Choose separate profiles.")
            return
        visiting.add(url)
        for dep in split(row, "requires"):
            add(dep, registry[dep])
        visiting.remove(url)
        result[name] = (key, row, repo, ref, folder)
    for key in keys:
        add(key, registry[key])
    if related:
        for key, row, repo, ref, folder in list(result.values()):
            for sibling in split(row, "related"):
                if not folder or "/" not in folder or not re.fullmatch("[a-z0-9-]+", sibling):
                    raise ValueError("Invalid related skill")
                new = dict(url=row["url"].rsplit("/", 1)[0]+"/"+sibling, license=row["license"])
                add(repo + "/" + sibling, new)
    return result


def checkout(base, repo, ref):
    dest = base / ref
    if not dest.exists():
        dest.mkdir()
        def git(*args):
            return subprocess.check_output(["git", "-C", str(dest), *args], text=True).strip()
        git("init", "--quiet")
        git("config", "core.longpaths", "true")
        git("fetch", "--quiet", "--no-tags", "--depth=1", "https://github.com/"+repo+".git", ref)
        if git("rev-parse", "FETCH_HEAD") != ref:
            raise ValueError("Unexpected revision")
        if any(s.startswith(("120000 ", "160000 ")) for s in git("ls-tree", "-r", ref).splitlines()):
            # Only reject links inside selected folders, not unrelated repository links.
            links = [s.split("\t",1)[1] for s in git("ls-tree", "-r", ref).splitlines()
                     if s.startswith(("120000 ", "160000 "))]
            (base/(ref+".links")).write_text(json.dumps(links), encoding="utf8")
        git("checkout", "--quiet", "--detach", ref)
        git("diff-files", "--quiet")
    return dest


def stage(entries, base, output):
    for name, (key, row, repo, ref, folder) in entries.items():
        root = checkout(base, repo, ref) if repo else ROOT
        path = root / (folder or ".")
        links = base / (ref+".links")
        if links.exists() and any(not folder or l.startswith(folder+"/") or folder.startswith(l+"/")
                                  for l in json.loads(links.read_text(encoding="utf8"))):
            raise ValueError("Linked files in "+key)
        if not path.resolve().is_relative_to(root.resolve()) or not (path/"SKILL.md").is_file():
            raise ValueError("Missing skill: "+key)
        dest = output/name
        shutil.copytree(path, dest, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
        for f in root.iterdir():
            if f.is_file() and f.name.upper().split(".")[0] in ("LICENSE", "NOTICE", "COPYING"):
                shutil.copyfile(f, dest/("NEXUS-"+f.name))
        repair(key, dest)
        text = (dest/"SKILL.md").read_text(encoding="utf-8-sig")
        parts = text.split("---", 2)
        if len(parts)!=3 or parts[0].strip() or not re.search(r"(?m)^name:\s*['\"]?"+re.escape(name)+r"['\"]?\s*$",parts[1]) or not re.search(r"(?m)^description:\s*\S",parts[1]):
            raise ValueError("Check skill metadata: "+key)
        (dest/"NEXUS.txt").write_text("GameDev Nexus 1.1\n"+row["url"]+"\n"+row["license"]+
            "\nLocal compatibility edits if applicable: https://github.com/FpvPrince/gamedev-nexus/blob/v1.1.0/tools/repairs.py\n",encoding="utf8")


def install(keys, target, related=False, dry=False):
    entries = plan(keys, related)
    for name, (key, row, *_) in entries.items():
        print(name, "-", row["license"], row["url"])
        if row.get("setup"):
            print(" ",row["setup"])
        if (target/name).exists() or (target/name).is_symlink():
            raise FileExistsError(f"Refusing to replace {target/name}. Use a fresh directory.")
    if dry:
        return
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target, prefix=".nexus-") as tmp:
        base = Path(tmp)
        output = base/"ready"
        output.mkdir()
        stage(entries, base, output)
        moved = []
        try:
            for name in entries:
                if (target/name).exists() or (target/name).is_symlink():
                    raise FileExistsError(name)
                (output/name).rename(target/name)
                moved.append(name)
        except Exception:
            for name in reversed(moved):
                (target/name).rename(output/name)
            raise
    print("Installed",len(entries),"folders in",target)


if __name__ == "__main__":
    validate()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("target",type=Path)
    p.add_argument("skills",nargs="+",choices=sorted(registry))
    p.add_argument("--related",action="store_true",help="Include optional sibling skills for this selection")
    p.add_argument("--dry-run",action="store_true")
    a = p.parse_args()
    try:
        install(a.skills,a.target.resolve(),a.related,a.dry_run)
    except (ValueError,OSError,subprocess.CalledProcessError) as error:
        p.exit(1,str(error)+"\n")
