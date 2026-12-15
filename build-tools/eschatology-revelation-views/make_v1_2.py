#!/usr/bin/env python3
"""Creates Production Dataset v1.2 from v1.1 (v1.1 is read only and never modified).

Usage (repo root):
  python3 -I build-tools/eschatology-revelation-views/make_v1_2.py <v1.1.json> <v1.2.json out> <change-log.md out>

v1.2 corrects reader-facing defects AT THE DATA LAYER:
  * internal working references removed from reader-facing text fields (section numbers, "Part N", ledger lines,
    "required wording", "The wording to use", "for this batch", "for this card", research-access remarks);
  * public citations reduced to the bibliographic source (author/title/publisher/year/chapter/pages/stable web source);
    retrieval and verification notes kept only in chapter internalMetadata.citationInternalNotes;
  * every removed or changed reader-facing string is recorded in chapter internalMetadata.publicFieldCleanup;
  * Revelation 12 Futurist and Revelation 11 Historicist: variations that sat inside readingRepresentedHere moved to
    the variations list (same words, structure corrected).
No claim is added, no interpretation is changed.
"""
import json, re, sys, copy, collections
src, out, logp = sys.argv[1:4]
d = json.load(open(src, encoding='utf-8'))
d = copy.deepcopy(d)
d['version'] = '1.2'
d['supersedes'] = 'revelation-four-views-production-data-v1.1 (kept unchanged as the audit trail)'
d['status'] = 'implementation candidate; reader-facing fields cleaned at source'
counts = collections.Counter()

TEXT_RULES = [
 ('T01 leading "Reading represented here (X): " label', r'^Reading represented here \(([^)]+)\):\s*', r'\1: '),
 ('T02 leading internal section number', r'^\d+\.\d+\s+', ''),
 ('T03 leading "Sources & Scope. " / "Source scope. " label', r'^(Sources & Scope|Source scope)\.\s*', ''),
 ('T04 source-access remark (PDF did not render)', r"\s*\(Chilton's PDF would not render for chapter 6 in this pass\)", ''),
 ('T05 internal ledger pointer', r'\s*Element coverage: Part \d+\.', ''),
 ('T06 working phrase "in this pass"', r'\s+in this pass(?=\s|\.|,)', ''),
 ('T07 "of the PDF consulted"', r'\s+of the PDF consulted', ''),
 ('T08 internal cross-reference "(Part N)"', r'\s*\(Part \d+\)', ''),
 ('T09 "; see Part N"', r';\s*see Part \d+', ''),
 ('T10 "The wording to use:" instruction', r'The wording to use:\s*', ''),
 ('T11 "(required wording)" instruction', r'\s*\(required wording\)', ''),
 ('T12 "recorded in Part N"', r'recorded in Part \d+', 'consulted for this chapter'),
 ('T13 "for this batch"', r'for this batch', 'here'),
 ('T14 working word "card" ("for this card")', r'for this card', 'for this view'),
 ('T15 "The card is built from"', r'The card is built from', 'This reading is built from'),
 ('T16 "The required disclosure applies:"', r'The required disclosure applies:\s*', 'Disclosure: '),
 ('T17 instruction wording "Not to be done: ..."', r"Not to be done: neither Barnes's nor Newton's chronology is stated as historicism generally\.", "Neither Barnes's nor Newton's chronology is presented as Historicism generally."),
 ('T18 "only Historicist card"', r'Single source disclosed; Barnes is the only Historicist card\.', 'Single source: Barnes is the only Historicist source for this chapter.'),
 ('T19 "Rev 17 Preterist card"', r'was not part of the Rev 17 Preterist card', 'was not part of the Revelation 17 Preterist reading'),
 ('T22 text-digitization method note "OCR text, "', r'OCR text, ', ''),
 ('T23 text-digitization method note "; OCR text"', r'; OCR text(?=\))', ''),
 ('T20 "Variations Within Futurism — X." lead (Rev 12 Ironside)', r'^Variations Within Futurism — (H\. A\. Ironside)\.\s*', r'\1: '),
]
RX = [(i, re.compile(p), r) for i, p, r in TEXT_RULES]
LEDGER_LINE = re.compile(r'^Element coverage\. Ledger Part \d+;')

def clean(t, ch, field):
    o = t
    for i, rx, rep in RX:
        t, n = rx.subn(rep, t)
        if n: counts[i] += n
    t = t.strip()
    if t != o:
        ch['internalMetadata'].setdefault('publicFieldCleanup', []).append({'field': field, 'before': o, 'after': t})
    return t

def clean_lines(lines, ch, field):
    res = []
    for t in lines:
        s = re.sub(r'^(Sources & Scope|Source scope)\.\s*', '', t)
        if LEDGER_LINE.match(s):
            counts['T21 whole line of internal ledger element ids (moved to internal record)'] += 1
            ch['internalMetadata'].setdefault('publicFieldCleanup', []).append({'field': field, 'before': t, 'after': None})
            continue
        res.append(clean(t, ch, field))
    return res

# public citations: explicit forms for the ones that carry access/verification wording
CIT_OVERRIDE = {
 (6, 'Hendriksen'): 'William Hendriksen, More Than Conquerors (Baker), pp. 95–107',
 (6, 'Ironside'): 'H. A. Ironside, Revelation commentary, "Chapter Six: Six Seals Opened," plymouthbrethren.org/node/5715 (revised-edition web text)',
 (12, 'Walvoord'): 'John F. Walvoord, The Revelation of Jesus Christ (Chicago: Moody, 1966), ch. 12 "The Conflict In Heaven And Earth," walvoord.com/node/270',
 (12, 'Ironside'): 'H. A. Ironside, Revelation commentary, "Chapter Twelve: The Woman And The Man-Child," plymouthbrethren.org/node/5721 (revised-edition web text); first published 1920 as Lectures on the Book of Revelation',
 (12, 'Chilton'): 'David Chilton, The Days of Vengeance (Fort Worth: Dominion Press, 1987), ch. 12 "The Holy War," pp. 125–134',
 (12, 'Hendriksen'): 'William Hendriksen, More Than Conquerors (Baker), pp. 136–144',
 (13, 'Hendriksen'): 'William Hendriksen, More Than Conquerors (Baker), pp. 144–146',
 (17, 'Russell'): 'Russell, J. Stuart, The Parousia (1878; archive.org parousiacritical00russ): Rev 17 sections on the beast, the seven kings and the ten horns; blog excerpts on Babylon (russellparousia.blogspot.com, 2024/03).',
 (20, 'Russell'): 'Russell, J. Stuart, The Parousia (1878, archive.org parousiacritical00russ), Rev 20 sections (binding, reign of saints, loosing, great white throne); blog excerpt on the exorcism of Satan (2024/04).',
}

def public_cit(c, short, n):
    key = (n, short)
    if key in CIT_OVERRIDE:
        return CIT_OVERRIDE[key]
    parts = c.split(' | ')
    if len(parts) > 1:
        return (parts[1] if parts[0].strip() == short else ' | '.join(parts[:2])).strip()
    c = re.sub(r'(?<=[.")])\s+text verified.*$', '', c)
    c = re.sub(r'\.\s*text verified.*$', '.', c)
    return re.sub(r'; OCR text(?=\))', '', c).strip()

for ch in d['chapters']:
    n = ch['chapter']
    ch['internalMetadata'] = dict(ch['internalMetadata'])
    # chapter-level text claims
    for k in ('textExplicitlyStates', 'textExplicitlyWithholds', 'textDoesNotSpecify', 'pointsOfOverlap', 'whereInterpretersDiffer'):
        for cl in ch[k]:
            cl['text'] = clean(cl['text'], ch, f'{k}:{cl["claimId"] if "claimId" in cl else ""}')
    for k in ('textual', 'interpretiveStructural'):
        ch['chapterConnections'][k] = [clean(t, ch, f'chapterConnections.{k}') for t in ch['chapterConnections'][k]]
    for s, v in ch['views'].items():
        # structure fix: variations folded into the reading
        if (n, s) == (12, 'Futurist'):
            rr = v['readingRepresentedHere']; assert len(rr) == 2 and not v['variations']
            v['variations'] = [rr[1]]; v['readingRepresentedHere'] = [rr[0]]
            v['sourceMetadata']['variationsAvailable'] = True
            for cl in v['claims']:
                if cl['claimId'] == 'R12-FUT-R02': cl['kind'] = 'variation'
            ch['internalMetadata']['v12StructureFix_R12_Futurist'] = 'Ironside male-child variation moved from readingRepresentedHere to variations; wording unchanged apart from label cleanup.'
        if (n, s) == (11, 'Historicist'):
            rr = v['readingRepresentedHere']; assert len(rr) == 4 and not v['variations'] and rr[0].endswith(' Variations Within This View')
            rr0 = rr[0][:-len(' Variations Within This View')].rstrip()
            v['variations'] = rr[1:]; v['readingRepresentedHere'] = [rr0]
            v['sourceMetadata']['variationsAvailable'] = True
            kinds = [cl for cl in v['claims']]
            for cl in kinds[1:]: cl['kind'] = 'variation'
            ch['internalMetadata']['v12StructureFix_R11_Historicist'] = 'Three variation paragraphs and the trailing heading fragment "Variations Within This View" moved out of readingRepresentedHere; wording unchanged.'
        for cl in v['claims']:
            cl['text'] = clean(cl['text'], ch, f'{s}.claim:{cl["claimId"]}') if False else cl['text']
        # clean reading/variations/scope and make claim texts match them exactly
        v['readingRepresentedHere'] = [clean(t, ch, f'{s}.reading') for t in v['readingRepresentedHere']]
        v['variations'] = [clean(t, ch, f'{s}.variations') for t in v['variations']]
        v['sourcesScope'] = clean_lines(v['sourcesScope'], ch, f'{s}.sourcesScope')
        seq = v['readingRepresentedHere'] + v['variations']
        if (n, s) == (11, 'Historicist'):
            # claim 1 text was the whole first paragraph incl. heading fragment; keep claim texts equal to display strings
            pass
        assert len(seq) == len(v['claims']), (n, s, len(seq), len(v['claims']))
        for cl, t in zip(v['claims'], seq): cl['text'] = t
        v['sourceMetadata']['scopeSummary'] = v['sourceMetadata']['scopeSummary']
        v['sourceMetadata']['limitations'] = [clean(t, ch, f'{s}.limitations') for t in v['sourceMetadata']['limitations']]
    # citations
    notes = []
    for x in ch['chapterSources']:
        pub = public_cit(x['citation'], x['shortName'], n)
        if pub != x['citation']:
            notes.append({'sourceId': x['sourceId'], 'rawCitation': x['citation']})
            counts['C01 public citation reduced to bibliographic source'] += 1
        x['citation'] = pub
    if notes: ch['internalMetadata']['citationInternalNotes'] = notes
json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
text_total = sum(v for k, v in counts.items() if k.startswith('T'))
with open(logp, 'w', encoding='utf-8') as f:
    f.write('# v1.1 to v1.2 change log (reader-facing production fields)\n\nv1.1 is unchanged and remains the audit trail. Every changed string is also recorded in chapter internalMetadata.publicFieldCleanup / citationInternalNotes of v1.2.\n\n| Rule | Hits |\n|---|---|\n')
    for k, v in sorted(counts.items()): f.write(f'| {k} | {v} |\n')
    f.write('\nStructure fixes: Revelation 12 Futurist (Ironside variation); Revelation 11 Historicist (variations and heading fragment).\n')
print('text edits', text_total, 'citations', counts['C01 public citation reduced to bibliographic source'])
for k, v in sorted(counts.items()): print(v, k)
