# Contribute a resource

Edit [catalog.json](catalog.json). Include a direct upstream URL, a short task description, and a license identifier if verified. Mention paid tiers or trial limits. Use full commit hashes and verified license labels for upstream agent skills. Keep bundled copies of glb_report.py and hunyuan.json in sync with the root utilities. Do not submit third-party archives, credentials, personal paths, generated outputs or model weights.

```sh
python tools/catalog.py --build
python tools/check.py
```

Commit the regenerated catalog pages and index.html with the change. Mention what you tested and which versions you used.
