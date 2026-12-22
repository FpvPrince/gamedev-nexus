# Contribute a resource

Edit [catalog.json](catalog.json). Include a direct upstream URL, a short task description, and a license identifier if verified. Mention paid tiers or trial limits. Use full commit hashes and verified license labels for upstream agent skills. Keep bundled copies of glb_report.py and hunyuan.json in sync with the root utilities. Do not submit third-party archives, credentials, personal paths, generated outputs or model weights.

```sh
python tools/catalog.py --build
python tools/check.py
```

Commit the regenerated catalog pages and index.html with the change. Mention what you tested and which versions you used.

## Release checks

Give each entry a license, usage group and status. Record unverified rights as Unconfirmed. Use a unique skill ID, a full upstream commit and comma-separated requires or related IDs for companion folders. Related names refer to directories in the same upstream parent. Test any changes to a pinned repair against the new snapshot.

- `python tools/check.py` runs offline. Regenerate pages first with `python tools/catalog.py --build`.
- `python tools/check_sources.py` downloads all skill snapshots into a temporary directory and stages each selection with its companions. It does not run downloaded code.
- `python tools/health.py` refreshes HEALTH.md. Broken links and timeouts fail the check. Inspect denied requests separately. The Actions workflow publishes a fresh report artifact on main, on demand and weekly.
- After reviewing the installed Godot examples, run `python tools/test_godot.py /path/to/godot ../examples` with Godot 4.8. This test executes the sample code inside a temporary project.
