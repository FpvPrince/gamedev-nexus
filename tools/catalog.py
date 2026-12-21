"""Render the offline catalog, or search the index from a terminal."""
from pathlib import Path
import argparse
import json
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
items = json.loads((ROOT / 'catalog.json').read_text(encoding='utf8'))


def validate():
    seen = set()
    for row in items:
        url = row['url']
        if url in seen or not all(row[key] for key in ('category', 'name', 'description')):
            raise ValueError(row)
        seen.add(url)
        if url.startswith('skills/'):
            folder = (ROOT / url).resolve()
            if folder.parent != ROOT / 'skills' or not (folder / 'SKILL.md').is_file():
                raise ValueError(url)
        else:
            parsed = urlsplit(url)
            if parsed.scheme != 'https' or not parsed.hostname or parsed.username or any(c in url for c in ' \t\r\n<>'):
                raise ValueError(url)


def build():
    template = (ROOT / 'tools/catalog.template').read_text(encoding='utf8')
    payload = json.dumps(items, ensure_ascii=False).replace('<',r'\u003c')
    (ROOT / 'index.html').write_text(template.replace('/*DATA*/',payload),encoding='utf8')
    for cat in sorted(set(r['category'] for r in items)):
        selected = [r for r in items if r['category']==cat]
        lines = [f'# {cat} · {len(selected)}','','[Home](../README.md) · [JSON](../catalog.json)','',
                 '| Resource | Category | Назначение | License¹ |','|---|---|---|---|']
        for row in selected:
            url = row['url']
            if url.startswith('skills/'):
                url='../'+url
            name = row['name']
            fields = [f'[{name}]({url})', row['topic'],row['description'],row['license'] or '—']
            lines.append('| '+' | '.join(x.replace('|',r'\|') for x in fields)+' |')
        lines += ['','¹ Сведения из исходного каталога. Тире означает, что лицензию нужно уточнить у автора. Перед использованием проверьте условия конкретной версии.']
        (ROOT/'catalog'/(cat.lower()+'.md')).write_text('\n'.join(lines)+'\n',encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query',nargs='*')
    parser.add_argument('--license')
    parser.add_argument('--build',action='store_true')
    args = parser.parse_args()
    validate()
    if args.build:
        build()
    else:
        for r in items:
            if args.license and r['license'].lower()!=args.license.lower():
                continue
            if all(term.casefold() in ' '.join(r.values()).casefold() for term in args.query):
                print(r['category'], r['name'], '·',r['description'],'\n ',r['url'])
