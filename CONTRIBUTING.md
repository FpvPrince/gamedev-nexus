# Добавить ресурс / Contribute a resource

Измените [catalog.json](catalog.json). Для каждой записи укажите название, раздел, тему, одну практическую задачу и прямую ссылку на автора. Если лицензия неизвестна, оставьте поле пустым. Отмечайте платные пакеты и ограничения бесплатной версии. Для навыков по возможности закрепляйте ссылку на каталог конкретного коммита с SKILL.md.

Edit [catalog.json](catalog.json). Include a direct upstream URL, a short task description, and a license identifier if verified. Mention paid tiers or trial limits. Prefer commit-specific GitHub folder links for skills. Do not submit third-party archives, credentials, personal paths, generated outputs or model weights.

```sh
python tools/catalog.py --build
python tools/check.py
```

Приложите обновлённые страницы каталога и index.html. Для нового инструмента опишите, что вы проверили лично.

Commit the regenerated catalog pages and index.html with the change. Mention what you tested and which versions you used.
