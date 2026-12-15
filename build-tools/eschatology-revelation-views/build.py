#!/usr/bin/env python3
"""Builds the per-chapter data files for "How the Four Views Read Revelation".

Usage (from the repo root):
    python3 -I build-tools/eschatology-revelation-views/build.py <path to revelation-four-views-production-data-v1.3.json>

Writes assets/rv/rv-01.js ... rv-22.js (one script per chapter, each sets window.RV[N]).

The source of truth is Production Dataset v1.3 (v1.2 plus the passage-view layer; see make_v1_2.py, v1.1-to-v1.2-change-log.md and build_v13.py). This script performs NO
editorial cleanup: strings are copied as they are in v1.2. The only transform is reshaping, and removing the leading word
"Revelation " from verse spans (the page prints "Revelation" itself). Internal metadata, claim ids and inventory ids are not
copied into the chapter files. Presentation transforms (capitalising a fragment, adding punctuation) are in rv-views.js.
"""
import re as _re
_NM = _re.compile(r'Russell|Gentry|Stuart|Chilton|Barnes|Newton|Walvoord|Ironside|Hoeksema|Hendriksen')
def _clean_conn(items):
    """View-first rule: no scholar names in reader-facing connection lines. Name parentheticals are
    removed; a clause that still names a scholar is dropped; an item left empty is dropped."""
    out = []
    for t in items:
        t = _re.sub(r'\s*\([^()]*\)', lambda m: '' if _NM.search(m.group(0)) else m.group(0), t)
        parts = [x.strip() for x in t.split(';')]
        parts = [x for x in parts if x and not _NM.search(x)]
        t = '; '.join(parts).strip()
        if t and len(t) > 25:
            out.append(t if t.endswith('.') else t + '.')
    return out

import json, re, sys, os, collections

SRC = sys.argv[1]
OUT = 'assets/rv'
os.makedirs(OUT, exist_ok=True)
d = json.load(open(SRC, encoding='utf-8'))

SCHOOLS = d['schoolOrder']
groups_total = 0
for ch in d['chapters']:
    n = ch['chapter']
    w = f'Rev {n}'
    gid_span = {g['groupId']: g['verseSpan'] for g in ch['groups']}
    groups_total += len(ch['groups'])

    def span(g):
        s = gid_span.get(g, '')
        return re.sub(r'^Revelation\s+', '', s)

    def item(cl):
        o = {'t': cl['text'], 'p': cl['mappingPrecision'], 'g': cl['groupIds']}
        return o

    def group(g, ch=ch):
        o = {'id': g['groupId'], 'title': g['title'], 'span': re.sub(r'^Revelation\s+', '', g['verseSpan']), 'summary': g['textSummary']}
        vt = g.get('viewTreatments')
        if vt:
            nm = {x['sourceId']: x['shortName'] for x in ch['chapterSources']}
            o['vt'] = {}
            for s in SCHOOLS:
                t = vt[s.lower()]
                o['vt'][s] = {'t': t['text'], 'l': t['evidenceLevel'], 'v': t['variationPresent'], 'n': t['sourceCoverageNote'], 's': [nm[i] for i in t['sourceIds'] if i in nm]}
        return o

    views = {}
    for s in SCHOOLS:
        v = ch['views'][s]
        precise = []
        for cl in v['claims']:
            if cl['mappingPrecision'] != 'CHAPTER_LEVEL' and cl['groupIds']:
                precise.append({'t': cl['text'], 'g': cl['groupIds'], 'p': cl['mappingPrecision'], 'k': cl['kind']})
        views[s] = {
            'reading': [t for t in v['readingRepresentedHere']],
            'variations': [t for t in v['variations']],
            'scope': list(v['sourcesScope']),
            'note': v['scopeNoteShort'],
            'single': v['singleSource'],
            'used': [x['shortName'] for x in v['sourceMetadata']['sourcesUsed']],
            'precise': precise,
        }
    out = {
        'n': n,
        'label': ch['chapterLabel'],
        'groups': [group(g, ch) for g in ch['groups']],
        'states': [dict(item(c), t=c['text']) for c in ch['textExplicitlyStates']],
        'withholds': [c['text'] for c in ch['textExplicitlyWithholds']],
        'tdns': [c['text'] for c in ch['textDoesNotSpecify']],
        'overlap': [c['text'] for c in ch['pointsOfOverlap']],
        'differ': [c['text'] for c in ch['whereInterpretersDiffer']],
        'conn': {'textual': _clean_conn(ch['chapterConnections']['textual']),
                 'structural': _clean_conn(ch['chapterConnections']['interpretiveStructural'])},
        'views': views,
        'sources': [{'school': x['school'], 'short': x['shortName'], 'cit': x['citation']} for x in ch['chapterSources']],
    }
    js = 'window.RV=window.RV||{};window.RV[%d]=%s;' % (n, json.dumps(out, ensure_ascii=False, separators=(',', ':')))
    open(f'{OUT}/rv-{n:02d}.js', 'w', encoding='utf-8').write(js)

print('groups', groups_total)
