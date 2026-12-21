# Contribute a resource

Edit [catalog.json](catalog.json). Include a direct upstream URL, a short task description, and a license identifier if verified. Mention paid tiers or trial limits. Prefer commit-specific GitHub folder links for skills. Do not submit third-party archives, credentials, personal paths, generated outputs or model weights.

```sh
python tools/catalog.py --build
python tools/check.py
```

Commit the regenerated catalog pages and index.html with the change. Mention what you tested and which versions you used.
