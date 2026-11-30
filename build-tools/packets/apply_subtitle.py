#!/usr/bin/env python3
"""Apply the approved Bible Book Companion subtitle to packet pages.

usage (run from anywhere):
  python3 apply_subtitle.py --check slug [slug ...]   dry run (default): report old and final subtitle, change nothing
  python3 apply_subtitle.py --write slug [slug ...]   write the final subtitle into packet-<slug>.html

Control: subtitle_control.json (slug -> final subtitle), the single authoritative map.
Safety:
  - the control file is validated against the locked priority rulings before anything runs;
  - a slug not in the control file is refused;
  - exactly one <p class="detail-subtitle">...</p> must exist in the page (zero or several: abort);
  - only the text inside that element is replaced (no global string replacement; nothing else on the page is touched);
  - idempotent: a page that already carries the final subtitle is reported and left unwritten.
Scope: webpage subtitle only. Companion source, covers, PDFs, previews, metadata and other copies are not handled here."""
import sys, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAT = re.compile(r'(<p class="detail-subtitle">)([^<]*)(</p>)')

LOCKED = {  # slug -> approved final wording (editorial rulings, Phase 2A)
    'genesis': "Creation, the Promise to Abraham, and the Family Called Israel",
    'exodus': "Redeemed from Egypt, the Covenant at Sinai, and the Tabernacle Among Them",
    '2-samuel': "David’s Reign, the Covenant Promise, and the Cost of His Sin",
    'isaiah': "The Holy One of Israel, the Servant, and the Kingdom Promised",
    'jeremiah': "Judah Warned and the New Covenant Promised",
    'obadiah': "Edom Brought Down, and Zion’s Kingdom the LORD’s",
    'mark': "The Gospel of the Kingdom of God, the Servant, and the Ransom for Many",
    'acts': "The Kingdom Witness, the Calling of Paul, and the Overlap of Two Programs",
    'romans': "The Gospel of Grace, Righteousness by Faith, and the Architecture of the Body of Christ",
    '2-thessalonians': "Steadfast Under Pressure, and the Day of Christ Set in Order",
    '1-timothy': "Sound Doctrine, Order in the Church, and the Good Fight",
    '1-peter': "A Living Hope, a Holy Walk, and Grace in the Trial of Faith",
    '1-john': "Light, Love, and the Assurance of Eternal Life",
    '2-john': "Truth, Love, and the Doctrine of Christ",
    'jude': "Contending for the Faith and Kept in the Love of God",
    'revelation': "The Revelation of Jesus Christ and the Triumph of the Lamb",
    'philemon': "A Brother Beloved, Received as Paul Himself",
}


def load_control():
    c = json.loads((HERE / 'subtitle_control.json').read_text(encoding='utf-8'))['subtitles']
    if len(c) != 66:
        sys.exit(f'ABORT: control file has {len(c)} entries, expected 66')
    for k, v in LOCKED.items():
        if c.get(k) != v:
            sys.exit(f'ABORT: control file fails locked ruling for {k}: {c.get(k)!r}')
    return c


def main(argv):
    mode = 'check'
    args = list(argv)
    if args and args[0] in ('--check', '--write'):
        mode = args.pop(0)[2:]
    if not args:
        sys.exit(__doc__)
    control = load_control()
    for s in args:
        if s not in control:
            sys.exit(f'ABORT: slug {s!r} is not in subtitle_control.json')
    plan = []
    for s in args:
        f = ROOT / f'packet-{s}.html'
        if not f.exists():
            sys.exit(f'ABORT: {f.name} not found')
        text = f.read_text(encoding='utf-8')
        ms = PAT.findall(text)
        n = len(PAT.findall(text))
        if n != 1:
            sys.exit(f'ABORT: {f.name} has {n} detail-subtitle elements (expected exactly 1)')
        old, new = ms[0][1], control[s]
        plan.append((s, f, text, old, new))
    for s, f, text, old, new in plan:
        state = 'ALREADY FINAL' if old == new else 'CHANGE'
        print(f'{s}: {state}\n  old: {old}\n  new: {new}')
    if mode == 'write':
        for s, f, text, old, new in plan:
            if old == new:
                continue
            out = PAT.sub(lambda m: m.group(1) + new + m.group(3), text, count=1)
            f.write_text(out, encoding='utf-8')
            print(f'wrote {f.name}')
    else:
        print('check only: nothing written')


if __name__ == '__main__':
    main(sys.argv[1:])
