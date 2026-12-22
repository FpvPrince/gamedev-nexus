"""Render the offline catalog, or search the index from a terminal."""
from pathlib import Path
import argparse
import re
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
        if not row.get('license') or not row.get('usage') or row.get('status') not in {'Tested','Experimental','Unverified'}:
            raise ValueError(row)
        if '/tree/main' in url or ('source' in row and not row['source'].startswith('https://')):
            raise ValueError(row)
        if row.get('skill') and not re.fullmatch('[a-z0-9-]+', row['skill']):
            raise ValueError(row)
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
                 '| Resource | Category | Use case and setup | License¹ | Compatibility | Status |','|---|---|---|---|---|---|']
        for row in selected:
            url = row['url']
            if url.startswith('skills/'):
                url='../'+url
            name = row['name']
            details = [row["description"]]
            for field, label in [("skill","ID"),("requires","Requires"),("setup","Setup")]:
                if row.get(field):
                    details.append(label+" · "+row[field])
            lic = row["license"]
            if row.get("source"):
                lic = f'[{lic}]({row["source"]})'
            fields = [f'[{name}]({url})', row['topic'], "<br>".join(details),lic+"<br>"+row["usage"],
                      row.get('compatibility','—'),row['status']]
            lines.append('| '+' | '.join(x.replace('|',r'\|') for x in fields)+' |')
        lines += ['','¹ License labels reflect the catalog snapshot. A dash in compatibility means the version is unspecified. Check the terms for the exact release before use.']
        (ROOT/'catalog'/(cat.lower()+'.md')).write_text('\n'.join(lines)+'\n',encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query',nargs='*')
    parser.add_argument('--license')
    parser.add_argument('--status')
    parser.add_argument('--usage')
    parser.add_argument('--build',action='store_true')
    args = parser.parse_args()
    validate()
    if args.build:
        build()
    else:
        for r in items:
            if any(value and value.casefold() not in r[field].casefold()
                   for field,value in [('status',args.status),('usage',args.usage)]):
                continue
            if args.license and r['license'].lower()!=args.license.lower():
                continue
            if all(term.casefold() in ' '.join(r.values()).casefold() for term in args.query):
                print(r['category'], r['name'], '·',r['description'],'\n ',r['url'])
