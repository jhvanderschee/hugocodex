#!/usr/bin/env python3
"""Checks the schema.org JSON-LD of a built site (layouts/_partials/structured_data/).

Usage: tools/check-structured-data.py <public dir> --base <site url> [--skip dir,dir]

Per Hugo page (an index.html with a <meta name="description"> and a canonical link to itself, so not the
static extras or another rendering of a page; --skip leaves out top-level folders that are not part of the Hugo site):
exactly one ld+json script, valid JSON with @context and @graph, unique @ids, every
{"@id": ...} reference resolves to a node in the graph (nested nodes with an @id count),
no empty strings, no "<no value>" / "map[" / "%!" leaks, no relative urls. Also: every link to
the site in llms.txt and llms-full.txt (per language) points to a file that was built, and every
index.md has its index.html. Exit 1 on problems.
"""
import json, os, re, sys, urllib.parse

args = sys.argv[1:]
if not args:
    sys.exit(__doc__)
root = args[0]
if '--base' not in args:
    sys.exit(__doc__)
base = args[args.index('--base') + 1].rstrip('/')
skip = tuple(d.strip('/') + '/' for d in args[args.index('--skip') + 1].split(',')) if '--skip' in args else ()
URL_KEYS = {'url', 'contentUrl', 'item', 'sameAs', '@id'}
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)

problems, pages, counts = [], 0, {}

def walk(v, path, defined, refs, page):
    if isinstance(v, dict):
        if '@id' in v:
            if len(v) == 1:
                refs.append(v['@id'])
            else:
                defined.append(v['@id'])
        for k, x in v.items():
            if k in URL_KEYS:
                for u in (x if isinstance(x, list) else [x]):
                    if isinstance(u, str) and not u.startswith(('http://', 'https://')):
                        problems.append(f'{page}: relative url at {path}.{k}: {u}')
            walk(x, f'{path}.{k}', defined, refs, page)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            walk(x, f'{path}[{i}]', defined, refs, page)
    elif isinstance(v, str):
        if not v.strip():
            problems.append(f'{page}: empty string at {path}')
        for leak in ('<no value>', 'map[', '%!'):
            if leak in v:
                problems.append(f'{page}: {leak!r} at {path}')

for dp, _, files in os.walk(root):
    for f in files:
        if f != 'index.html':
            continue
        p = os.path.join(dp, f)
        page = os.path.relpath(p, root)
        if page.startswith(skip):
            continue
        html = open(p, encoding='utf-8', errors='replace').read()
        head = html.split('</head>')[0]
        if '<meta name="description"' not in head or 'rel="canonical"' not in head:
            continue
        # another rendering of a page (an extra output format) whose canonical points to that page
        canon = re.search(r'rel="canonical" href="([^"]*)"', head)
        own = base + '/' + (os.path.dirname(page) + '/' if os.path.dirname(page) else '')
        if canon and canon.group(1) != own:
            continue
        scripts = LD.findall(html)
        noindex = re.search(r'name="robots"[^>]*noindex', head)
        if page.startswith('404') or '/404/' in page or noindex:
            if scripts:
                problems.append(f'{page}: has JSON-LD but should have none')
            continue
        pages += 1
        if len(scripts) != 1:
            problems.append(f'{page}: {len(scripts)} ld+json scripts')
            continue
        try:
            data = json.loads(scripts[0])
        except json.JSONDecodeError as e:
            problems.append(f'{page}: invalid JSON: {e}')
            continue
        if data.get('@context') != 'https://schema.org' or not isinstance(data.get('@graph'), list):
            problems.append(f'{page}: no @context/@graph')
            continue
        defined, refs = [], []
        for n in data['@graph']:
            if not isinstance(n, dict) or '@type' not in n or '@id' not in n:
                problems.append(f'{page}: graph node without @type/@id: {str(n)[:80]}')
            t = n.get('@type') if isinstance(n, dict) else None
            for t in (t if isinstance(t, list) else [t]):
                counts[t] = counts.get(t, 0) + 1
        walk(data['@graph'], '@graph', defined, refs, page)
        dupes = {i for i in defined if defined.count(i) > 1}
        if dupes:
            problems.append(f'{page}: duplicate @id {sorted(dupes)}')
        for r in refs:
            if r not in defined:
                problems.append(f'{page}: unresolved @id reference {r}')

# llms.txt: links to the site resolve to built files; every index.md has an index.html
for dp, _, files in os.walk(root):
    for f in files:
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, root)
        if f in ('llms.txt', 'llms-full.txt') and not rel.startswith(skip):
            for u in re.findall(r'\]\((' + re.escape(base) + r'/[^)\s]*)\)', open(p, encoding='utf-8').read()):
                path = urllib.parse.unquote(u[len(base):].split('#')[0].split('?')[0])
                target = os.path.join(root, path.lstrip('/'))
                if path.endswith('/'):
                    target = os.path.join(target, 'index.html')
                if not os.path.exists(target):
                    problems.append(f'{rel}: link to a file that was not built: {u}')
        if f == 'index.md' and not os.path.exists(os.path.join(dp, 'index.html')):
            problems.append(f'{rel}: no index.html next to it')

print(f'{pages} pages checked')
for t, c in sorted(counts.items(), key=lambda x: -x[1]):
    print(f'  {c:5}  {t}')
for pr in problems:
    print('PROBLEM', pr)
print(f'{len(problems)} problems')
sys.exit(1 if problems else 0)
