#!/usr/bin/env python3
"""Builds rq-finder-data.js: the search index for the Reader Questions finder ("Ask a Question, Find the Answer").
Run from the repo root:  python3 build-tools/readers-questions/finder/gen_rq_finder.py
Reads assets/reader-questions-index.json (all questions) and build-tools/readers-questions/finder/phrasings_rq.md
(about ten reader phrasings per question, none stating the answer). stem(), STOP and CANON are shared with
study-finder.js and rq-finder.js; keep the three in sync."""
import re, json, math, collections, os
STOP = set("""a an the and or but if of to in on at by for with from as is are was were be been being it its this that these those
i you he she we they me my your his her our their them us what which who whom whose why how when where do does did done can could
should would will shall may might must not no nor so than then there here into onto about over under again also just very more most
some any all each every other such only own same too s t via per vs one two three study studies read reading text passage passages
bible biblical scripture scriptures verse verses""".split())
CANON = {  # stem -> canonical stem (kept in sync with study-finder.js)
 'jew':'israel','jewish':'israel','hebrew':'israel','israelit':'israel','israelite':'israel',
 'proclaim':'preach','preach':'preach','teach':'preach','declar':'preach','announc':'preach','evangel':'preach',
 'apostl':'apostle','gentil':'gentile','nation':'gentile','heathen':'gentile',
 'synagogu':'synagogue','kingdom':'kingdom','reign':'kingdom',
 'grace':'grace','save':'salvation','salvat':'salvation','sav':'salvation','rescu':'salvation',
 'heal':'heal','sick':'heal','miracl':'sign','miracle':'sign','miraculous':'sign','sign':'sign','wonder':'sign',
 'tongue':'tongue','languag':'tongue','baptis':'baptism','baptiz':'baptism','baptism':'baptism',
 'rapture':'rapture','caught':'rapture','harpaz':'rapture','antichrist':'antichrist','beast':'antichrist',
 'tribul':'tribulation','millenni':'millennium','thousand':'millennium',
 'church':'church','assembl':'church','ecclesia':'church','bodi':'body','body':'body',
 'law':'law','moses':'law','mosaic':'law','commandment':'law','sabbath':'sabbath','sunday':'sabbath',
 'pray':'prayer','prayer':'prayer','suffer':'suffering','afflict':'suffering','persecut':'suffering',
 'marri':'marriage','marriag':'marriage','wife':'marriage','husband':'marriage','single':'marriage','divorc':'marriage',
 'die':'death','death':'death','dead':'death','hell':'hell','hade':'hell','gehenna':'hell','sheol':'hell',
}
def stem(w):
    w = w.lower().replace('’', "'")
    w = re.sub(r"'s$", '', w)
    w = re.sub(r"[^a-z0-9]", '', w)
    if len(w) > 4 and w.endswith('ies'): w = w[:-3] + 'y'
    elif len(w) > 5 and w.endswith('sses'): w = w[:-2]
    elif len(w) > 5 and w.endswith('ing'): w = w[:-3]
    elif len(w) > 4 and w.endswith('ed'): w = w[:-2]
    elif len(w) > 4 and w.endswith('es') and not w.endswith('ses'): w = w[:-2]
    elif len(w) > 3 and w.endswith('s') and not w.endswith('ss'): w = w[:-1]
    if len(w) > 4 and w.endswith('ly'): w = w[:-2]
    return CANON.get(w, w)
def toks(text):
    out = []
    for w in re.findall(r"[A-Za-z0-9’']+", text):
        lw = w.lower()
        if lw in STOP or len(lw) < 2: continue
        s = stem(w)
        if s and s not in STOP: out.append(s)
    return out
BOOKS = r"(?:[1-3] )?(?:Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|Samuel|Kings|Chronicles|Ezra|Nehemiah|Esther|Job|Psalms?|Proverbs|Ecclesiastes|Song of Solomon|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|Corinthians|Galatians|Ephesians|Philippians|Colossians|Thessalonians|Timothy|Titus|Philemon|Hebrews|James|Peter|Jude|Revelation)"
def refs(text):
    out = set()
    for m in re.finditer(r"\b(" + BOOKS + r")\s+(\d{1,3})(?::\d|\b)", text):
        out.add(re.sub(r'\s+', ' ', m.group(1)).lower() + ' ' + m.group(2))
    return out

idx = json.load(open('assets/reader-questions-index.json', encoding='utf-8'))
phr = {}
for line in open('build-tools/readers-questions/finder/phrasings_rq.md', encoding='utf-8'):
    m = re.match(r'(\d+)\.(\d+):\s*(.*)', line)
    if m: phr[(int(m.group(1)), int(m.group(2)))] = [x.strip() for x in m.group(3).split('|') if x.strip()]
QW = r'\b(who|what|why|how|is|are|the|does|do|did|a|an|when|should|can|i|of|to|in|for|me)\b'
def normp(t):
    t = t.lower().replace('\u2019', '').replace("'", '').replace('-', ' ')
    t = re.sub(r'[^a-z0-9 ]', ' ', t)
    return re.sub(r'\s+', ' ', re.sub(QW, ' ', t)).strip()
missing = [(x['v'], x['n']) for x in idx if (x['v'], x['n']) not in phr]
assert not missing, missing
items = []
for x in idx:
    k = (x['v'], x['n'])
    items.append(dict(x=x, ph=phr[k], tt=toks(x['t']), pt=toks(' '.join(phr[k])), tf=collections.Counter(toks(x['t'] + ' ' + x['a'])), rf=refs(x['t'] + ' ' + ' '.join(phr[k]))))
N = len(items); df = collections.Counter()
for it in items:
    for t in set(it['tf']) | set(it['tt']) | set(it['pt']): df[t] += 1
idf = {t: max(math.log((N + 1) / (c + 0.5)), 0.4) for t, c in df.items()}
data = {'idf': {t: round(v, 2) for t, v in idf.items()}, 'items': []}
for it in items:
    x = it['x']; w = {}
    for t, c in it['tf'].items(): w[t] = (1 + math.log(c)) * idf[t]
    for t in it['tt']: w[t] = w.get(t, 0) + 3 * idf[t]
    for t in it['pt']: w[t] = w.get(t, 0) + 2 * idf[t]
    top = sorted(w.items(), key=lambda kv: -kv[1])[:70]; mx = top[0][1] if top else 1
    s = x['s'].strip()
    if len(s) > 210:
        s = s[:210].rsplit(' ', 1)[0].rstrip(',;:') + '\u2026'
    data['items'].append({'v': x['v'], 'n': x['n'], 'u': x['u'], 't': x['t'], 's': s,
        'p': ' ' + ' zzz '.join(normp(z) for z in [x['t']] + it['ph'] if z) + ' ',
        'w': {t: round(v / mx * 10, 1) for t, v in top}, 'r': sorted(it['rf'])})
chips = {'a': [], 'p': []}
for line in open('build-tools/readers-questions/finder/chips.md', encoding='utf-8'):
    if not line.strip() or line.startswith('#'): continue
    anchor = line.startswith('A:')
    parts = [x.strip() for x in line[2:].split('|')] if anchor else [x.strip() for x in line.split('|')]
    assert len(parts) == 3 and parts[0] and parts[1], line
    chips['a' if anchor else 'p'].append([parts[0], parts[1]])
js = '/* generated by build-tools/readers-questions/finder/gen_rq_finder.py - do not edit by hand */\nwindow.RQ_FINDER=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\nwindow.RQ_CHIPS=' + json.dumps(chips, ensure_ascii=False, separators=(',', ':')) + ';\n'
open('rq-finder-data.js', 'w', encoding='utf-8').write(js)
print(len(chips['a']), 'anchor chips;', len(chips['p']), 'rotating chips')
print(N, 'questions;', len(data['idf']), 'terms;', len(js) // 1024, 'KB')
