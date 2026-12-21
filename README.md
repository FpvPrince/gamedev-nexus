<p align="center">
<picture><source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg"><img src="assets/banner.svg" alt="Acorn · banner" width="100%"></picture>
</p>

<p align="center">
<a href="#ru">Русский</a> &nbsp; · &nbsp; <a href="#en">English</a> &nbsp; · &nbsp; <a href="https://github.com/FpvPrince/acorn-gamedev-toolkit/archive/refs/heads/main.zip"><b>Download ZIP</b></a> &nbsp; · &nbsp; <a href="CONTRIBUTING.md">Contribute</a>
</p>

<p align="center">
<a href="catalog/godot.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/godot-light.svg"><img src="assets/godot.svg" alt="Acorn · godot" width="49%"></picture></a>
<a href="catalog/blender.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/blender-light.svg"><img src="assets/blender.svg" alt="Acorn · blender" width="49%"></picture></a><br>
<a href="catalog/skills.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/skills-light.svg"><img src="assets/skills.svg" alt="Acorn · skills" width="49%"></picture></a>
<a href="catalog/tools.md"><picture><source media="(prefers-color-scheme: light)" srcset="assets/tools-light.svg"><img src="assets/tools.svg" alt="Acorn · tools" width="49%"></picture></a>
</p>

<a id="ru"></a>

## С чего начать

**Acorn** объединяет 254 записи о разработке игр. Внутри есть шесть готовых навыков, скрипты на Python и граф Hunyuan3D. Сторонние плагины, навыки и ассеты открываются на страницах авторов. В подборке есть бесплатные ресурсы, пробные наборы и платные альтернативы.

Скачайте ZIP, распакуйте и откройте **index.html** в браузере. Поиск по названию, задаче и лицензии работает без сети. Чтобы получить файлы от авторов, понадобится интернет.

| Задача | С чего начать |
| --- | --- |
| Собрать игровой прототип | [Godot](catalog/godot.md) · контроллер персонажа, камера, урон и инвентарь |
| Подготовить модель к игре | [Blender](catalog/blender.md) · ретопология, UV, риг и экспорт |
| Дать агенту конкретную задачу | [67 навыков](catalog/skills.md) · 6 в комплекте и 61 у авторов |
| Генерировать локально | [Инструменты](catalog/tools.md) · ComfyUI, Hunyuan3D, TripoSR, материалы, эффекты и музыка |

### Попробовать за минуту

Для команд ниже достаточно Python 3.10+. Выполняйте их из корня распакованного репозитория. Для повторного запуска выберите новые имена выходных файлов.

```sh
python tools/catalog.py blender rig
python skills/acorn-texture/scripts/tile.py wood --size 256
python skills/acorn-sfx/scripts/fx.py swing.wav swing
python skills/acorn-music/scripts/loop.py theme.wav --bpm 120
```

Получите четыре PNG-карты дерева, звук взмаха и музыкальный цикл на восемь секунд. Для этих примеров видеокарта и нейросетевые модели не требуются.

### Подключить навык

Откройте [skills/](skills/) и прочитайте SKILL.md. Скопируйте папку нужного навыка целиком в каталог навыков агента. Для стороннего навыка используйте Git и временную папку.

```sh
python tools/fetch_skill.py blender-core ../acorn-review --dry-run
python tools/fetch_skill.py blender-core ../acorn-review
```

Первая команда показывает источник. Вторая получает снимок репозитория автора и выводит путь к навыку. Загрузчик не активирует навыки и не запускает их скрипты. Перед подключением проверьте инструкции, лицензию и зависимости. Папка shared некоторых авторов нужна нескольким навыкам.

### От концепта до Godot

1. [acorn-concept](skills/acorn-concept) собирает JSON для локального ComfyUI. Параметр `--tile` требует узлов [Seamless Tiling](https://github.com/spinagon/ComfyUI-seamless-tiling).
2. [acorn-hunyuan3d-local](skills/acorn-hunyuan3d-local) описывает генерацию геометрии по изображению. [Граф](workflows/hunyuan.json) рассчитан на Hunyuan3D 2.0. Понадобятся отдельные веса и совместимая версия ComfyUI.
3. [acorn-blender-review](skills/acorn-blender-review) помогает проверить модель, материалы и анимацию. Для отчёта по GLB выполните `python tools/glb_report.py model.glb`. После этого проверьте модель в тестовой сцене Godot.

---

<a id="en"></a>

## English

**Acorn** is a searchable directory of 254 game development resources. Browse [Godot](catalog/godot.md), [Blender](catalog/blender.md), [agent skills](catalog/skills.md) or [creative tools](catalog/tools.md). Entries use original project names with Russian task notes. Some products offer sample packs or paid editions.

Download the ZIP and open **index.html** locally. Search works offline. The six [bundled skills](skills/) cover concepts, textures, sound effects, music, Hunyuan3D and Blender review. Other entries link to their authors. The repository contains no game projects, model weights or third-party installers.

```sh
python tools/catalog.py --license MIT blender
python tools/fetch_skill.py music-gen ../acorn-review --dry-run
python skills/acorn-concept/scripts/graph.py concept.json
python tools/check.py
```

Use Python 3.10+ for the included tools. Remove the dry-run flag to fetch a skill's upstream repository with Git into a new folder. Inspect licenses, supporting folders and scripts before enabling a skill. The concept script writes a request body only. Running neural workflows requires a separate local ComfyUI setup and compatible weights.

## Лицензии / Licensing

[MIT](LICENSE) covers the original Acorn code and documentation. Linked projects, models, datasets, weights and assets keep their own terms. Confirm compatibility and redistribution rights with each upstream project. A missing license field does not grant permission.

[ISHARADJA](https://github.com/FpvPrince) &nbsp; · &nbsp; AXIOM RITE &nbsp; · &nbsp; [Предложить ресурс / Suggest a resource](CONTRIBUTING.md)
