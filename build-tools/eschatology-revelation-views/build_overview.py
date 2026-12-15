"""Writes assets/rv/vv-NN.js (verse-by-verse overview, one per chapter) and assets/rv/lib.js
(reference library) from overview-data/*.json. Run from the repo root:
  python3 -I build-tools/eschatology-revelation-views/build_overview.py
overview-data/ was parsed from the publisher-supplied comparison PDFs (parse_supplied_pdfs.py);
the PDFs themselves are not in the repository."""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, '..', '..'))
out = os.path.join(root, 'assets', 'rv')
vv = json.load(open(os.path.join(here, 'overview-data', 'vv.json')))
lib = json.load(open(os.path.join(here, 'overview-data', 'lib.json')))
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
tot = 0
for n, rows in vv.items():
    s = 'window.RVV=window.RVV||{};window.RVV[%s]=%s;' % (n, dump(rows))
    open(os.path.join(out, 'vv-%02d.js' % int(n)), 'w', encoding='utf-8').write(s); tot += len(s)
s = 'window.RVLIB=%s;' % dump(lib)
open(os.path.join(out, 'lib.js'), 'w', encoding='utf-8').write(s)
print('vv bytes', tot, 'lib bytes', len(s))
