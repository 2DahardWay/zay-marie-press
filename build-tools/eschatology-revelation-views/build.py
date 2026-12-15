#!/usr/bin/env python3
"""Builds the per-chapter data files for "How the Four Views Read Revelation".

Usage (from the repo root):
    python3 -I build-tools/eschatology-revelation-views/build.py <path to revelation-four-views-production-data-v1.2.json>

Writes assets/rv/rv-01.js ... rv-22.js (one script per chapter, each sets window.RV[N]).

The source of truth is Production Dataset v1.2 (see make_v1_2.py and v1.1-to-v1.2-change-log.md). This script performs NO
editorial cleanup: strings are copied as they are in v1.2. The only transform is reshaping, and removing the leading word
"Revelation " from verse spans (the page prints "Revelation" itself). Internal metadata, claim ids and inventory ids are not
copied into the chapter files. Presentation transforms (capitalising a fragment, adding punctuation) are in rv-views.js.
"""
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
        'groups': [{'id': g['groupId'], 'title': g['title'], 'span': re.sub(r'^Revelation\s+', '', g['verseSpan']), 'summary': g['textSummary']} for g in ch['groups']],
        'states': [dict(item(c), t=c['text']) for c in ch['textExplicitlyStates']],
        'withholds': [c['text'] for c in ch['textExplicitlyWithholds']],
        'tdns': [c['text'] for c in ch['textDoesNotSpecify']],
        'overlap': [c['text'] for c in ch['pointsOfOverlap']],
        'differ': [c['text'] for c in ch['whereInterpretersDiffer']],
        'conn': {'textual': [t for t in ch['chapterConnections']['textual']],
                 'structural': [t for t in ch['chapterConnections']['interpretiveStructural']]},
        'views': views,
        'sources': [{'school': x['school'], 'short': x['shortName'], 'cit': x['citation']} for x in ch['chapterSources']],
    }
    js = 'window.RV=window.RV||{};window.RV[%d]=%s;' % (n, json.dumps(out, ensure_ascii=False, separators=(',', ':')))
    open(f'{OUT}/rv-{n:02d}.js', 'w', encoding='utf-8').write(js)

print('groups', groups_total)
