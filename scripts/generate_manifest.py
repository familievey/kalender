#!/usr/bin/env python3
"""Generate data/manifest.json — the list of quote and picture collection files.

The Pages workflow runs this at build time (before staging), and you can also
run it locally after adding or removing a file in data/quotes/ or
data/pictures/. The app reads this manifest to decide which collections to
load, so dropping a new file into either directory is enough — no change to
index.html is needed.

Files are listed sorted, which keeps the pool order (and therefore the
deterministic per-date quote/picture selection) stable.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')


def collection_files(subdir, ext):
    d = os.path.join(DATA, subdir)
    if not os.path.isdir(d):
        return []
    return sorted(f for f in os.listdir(d) if f.endswith(ext))


manifest = {
    'quotes': collection_files('quotes', '.md'),
    'pictures': collection_files('pictures', '.json'),
}

out = os.path.join(DATA, 'manifest.json')
with open(out, 'w', encoding='utf-8') as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
    f.write('\n')

print('wrote', os.path.relpath(out, ROOT))
print(json.dumps(manifest, ensure_ascii=False, indent=2))