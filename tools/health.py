"""Probe catalog and evidence URLs and produce a Markdown health report."""
from collections import Counter
import concurrent.futures
import datetime
from pathlib import Path
import re
import time
import urllib.error
import urllib.request
from catalog import items, validate, ROOT


def probe(url):
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"GameDev-Nexus/1.1 (catalog link check)"})
            with urllib.request.urlopen(req,timeout=15) as res:
                res.read(256)
                return "OK", res.status
        except urllib.error.HTTPError as e:
            if e.code in (404,410):
                return "Broken", e.code
            if e.code in (401,403,429,451):
                return "Manual", e.code
            issue = str(e.code)
        except (OSError,ValueError) as e:
            issue = type(e).__name__
        time.sleep(attempt+1)
    return "Retry", issue


if __name__ == "__main__":
    validate()
    urls = {r[k] for r in items for k in ("url","source") if r.get(k,"").startswith("https://")}
    for page in [ROOT/"README.md",ROOT/"CONTRIBUTING.md"]:
        urls.update(re.findall(r'https://[^"\s)]+',page.read_text(encoding="utf8")))
    urls = sorted(urls)
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        checks = dict(zip(urls,pool.map(probe,urls)))
    counts = Counter(s for s,c in checks.values())
    lines = ["# GameDev Nexus · Health report", "", datetime.datetime.now(datetime.timezone.utc).date().isoformat()+" UTC · "+str(len(items))+" resources · "+str(len(urls))+" unique network targets","",
             " | ".join(f"**{s}** {counts[s]}" for s in ["OK","Broken","Manual","Retry"]), "",
             "HTTP access checks cover catalog links, evidence and README links. A denied request needs manual verification. Recheck timeouts before removing a resource.",
             "", "## Review queue", "", "| Result | Code | Link |", "|---|---|---|"]
    for u,(s,c) in checks.items():
        if s!="OK":
            lines.append(f"| {s} | {c} | <{u}> |")
    lines += ["","## Coverage",""]
    for field in ("status","usage"):
        lines += [f"- {key} · {value}" for key,value in sorted(Counter(r[field] for r in items).items())]
    lines += ["","## Individual checks","","| Code | Target |","|---|---|"]
    lines.extend(f"| {c} | <{u}> |" for u,(s,c) in checks.items())
    Path("HEALTH.md").write_text("\n".join(lines)+"\n",encoding="utf8")
    print(counts)
    if counts["Broken"] or counts["Retry"]:
        raise SystemExit(1)
