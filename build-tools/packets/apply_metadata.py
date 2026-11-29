#!/usr/bin/env python3
"""Apply the approved Bible Book Companion metadata description to packet pages.

usage (run from anywhere):
  python3 apply_metadata.py --check slug [slug ...]   dry run (default): report old and final description, change nothing
  python3 apply_metadata.py --write slug [slug ...]   write the final description into packet-<slug>.html
  optional: --root DIR   operate on packet-<slug>.html files in DIR (sandbox copies) instead of the repository root

Control: metadata_control.json (slug -> final description), the single editorial authority.
One approved string per book is mirrored into exactly three fields:
  <meta name="description">, <meta property="og:description">, <meta name="twitter:description">.
Safety:
  - the control file is validated before anything runs (66 entries, locked product closer, no banned legacy wording,
    no duplicates, locked rulings for 1 John, 2 Thessalonians and 2 Timothy);
  - a slug not in the control file is refused;
  - exactly one of each of the three fields must exist in the page (zero or several: abort, nothing written);
  - only the content attribute of those three tags is replaced (no global string replacement); title, og:title,
    twitter:title, canonical, og:url, image URLs, subtitle, Hero, About, Contents, Related Reading, product data,
    navigation, footer and structured data are never touched;
  - idempotent: a page that already carries the final description in all three fields is reported ALREADY FINAL
    and left unwritten.
Scope: webpage description fields only. Not handled here: titles, subtitles, covers, PDFs, previews, images,
structured data (a deferred enhancement), the hub page, page_descriptions.json (legacy, no authority) and
convert_page.py (legacy, must not author metadata descriptions)."""
import sys, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CLOSER = 'A KJV-based digital PDF guide.'

FIELDS = {
    'meta description': re.compile(r'(<meta name="description" content=")([^"]*)(">)'),
    'og:description': re.compile(r'(<meta property="og:description" content=")([^"]*)(">)'),
    'twitter:description': re.compile(r'(<meta name="twitter:description" content=")([^"]*)(">)'),
}
BANNED = re.compile(r'printable|preview|storyline|zay-marie|\$\d|\bpages?\b|prophecy.mystery', re.I)

LOCKED = {  # slug -> approved wording (editorial rulings, Metadata Phase 2A and Phase 3)
    '2-thessalonians': "Persecuted believers are shaken by a troubling report; Paul calls them to stand fast, hold what they were taught, and walk orderly. " + CLOSER,
    '2-timothy': "Near the end of his course, Paul writes to Timothy of enduring hardness, rightly dividing the word, and coming before winter. " + CLOSER,
}
NEUTRAL = {  # slugs that must carry no program-placement wording
    '1-john': re.compile(r"israel.s line|\bbody\b|mystery|prophecy program|program", re.I),
    '2-thessalonians': re.compile(r"day of (the lord|christ)|restrain|temple|mystery|man of sin|antichrist|rapture|program", re.I),
}


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def unesc(s):
    return s.replace('&quot;', '"').replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')


def load_control():
    c = json.loads((HERE / 'metadata_control.json').read_text(encoding='utf-8'))['descriptions']
    if len(c) != 66:
        sys.exit(f'ABORT: control file has {len(c)} entries, expected 66')
    if len(set(c.values())) != 66:
        sys.exit('ABORT: control file contains duplicate descriptions')
    for k, v in c.items():
        if not v.endswith(' ' + CLOSER) or v.count(CLOSER) != 1:
            sys.exit(f'ABORT: {k} does not end with the locked product closer')
        if BANNED.search(v):
            sys.exit(f'ABORT: {k} contains banned legacy wording')
    for k, v in LOCKED.items():
        if c.get(k) != v:
            sys.exit(f'ABORT: control file fails locked ruling for {k}: {c.get(k)!r}')
    for k, rx in NEUTRAL.items():
        if rx.search(c.get(k, '')):
            sys.exit(f'ABORT: {k} description is not neutral about program placement')
    return c


def main(argv):
    mode = 'check'
    root = ROOT
    args = list(argv)
    while args and args[0] in ('--check', '--write', '--root'):
        a = args.pop(0)
        if a == '--root':
            if not args:
                sys.exit(__doc__)
            root = Path(args.pop(0)).resolve()
        else:
            mode = a[2:]
    if not args:
        sys.exit(__doc__)
    control = load_control()
    for s in args:
        if s not in control:
            sys.exit(f'ABORT: slug {s!r} is not in metadata_control.json')
    plan = []
    for s in args:
        f = root / f'packet-{s}.html'
        if not f.exists():
            sys.exit(f'ABORT: {f.name} not found')
        text = f.read_text(encoding='utf-8')
        olds = {}
        for name, rx in FIELDS.items():
            ms = rx.findall(text)
            if len(ms) != 1:
                sys.exit(f'ABORT: {f.name} has {len(ms)} {name} fields (expected exactly 1); nothing written')
            olds[name] = unesc(ms[0][1])
        plan.append((s, f, text, olds, control[s]))
    for s, f, text, olds, new in plan:
        state = 'ALREADY FINAL' if all(o == new for o in olds.values()) else 'CHANGE'
        print(f'{s}: {state}')
        for name, o in olds.items():
            print(f'  {name} old: {o}')
        print(f'  new (all three): {new}')
    if mode == 'write':
        for s, f, text, olds, new in plan:
            if all(o == new for o in olds.values()):
                continue
            out = text
            for rx in FIELDS.values():
                out = rx.sub(lambda m: m.group(1) + esc(new) + m.group(3), out, count=1)
            f.write_text(out, encoding='utf-8')
            print(f'wrote {f.name}')
    else:
        print('check only: nothing written')


if __name__ == '__main__':
    main(sys.argv[1:])
