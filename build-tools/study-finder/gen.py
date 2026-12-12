#!/usr/bin/env python3
"""Builds study-finder-data.js: a compact search index of the Digital Studies for the 'Find a study / ask a question' box.
Run from the repo root:  python3 build-tools/study-finder/gen.py
Reads each study-NN-*.html page (title, hero copy, About, What You'll Study, Key Scriptures) and
build-tools/questions-readers-ask/questions.md (one reader question per study). Terms are stemmed with the same
function as study-finder.js (keep stem() and CANON in sync with it) and weighted by tf-idf offline."""
import re, glob, json, math, html, collections, os, sys
ROOT = os.getcwd()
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
def clean(h):
    h = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S)
    h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()
qs = {}
for line in open('build-tools/questions-readers-ask/questions.md', encoding='utf-8'):
    m = re.match(r'\d+\.\s+(.*?)\s+→\s+(\d+)\s', line)
    if m: qs[int(m.group(2))] = m.group(1)
phr = {}
for line in open('build-tools/study-finder/phrasings.md', encoding='utf-8'):
    m = re.match(r'(\d+):\s*(.*)', line)
    if m: phr[int(m.group(1))] = [x.strip() for x in m.group(2).split('|') if x.strip()]
QW = r'\b(who|what|why|how|is|are|the|does|do|did|a|an|when|should|can|i|of|to|in|for|me)\b'
def normp(t):
    t = t.lower().replace('\u2019', '').replace("'", '').replace('-', ' ')
    t = re.sub(r'[^a-z0-9 ]', ' ', t)
    return re.sub(r'\s+', ' ', re.sub(QW, ' ', t)).strip()
studies = []
for f in sorted(glob.glob('study-[0-9][0-9]-*.html')):
    n = int(re.match(r'study-(\d+)-', f).group(1))
    s = open(f, encoding='utf-8').read()
    title = clean(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1))
    main = re.search(r'<main.*?</main>', s, re.S)
    main = main.group(0) if main else s
    # drop the related-reading box, the preview block and the buy panels: they repeat other studies' words
    main = re.sub(r'<(div|section|aside)[^>]*class="[^"]*related[^"]*".*?</\1>', ' ', main, flags=re.S)
    main = re.sub(r'<section[^>]*(?:preview|look-inside|buy|included)[^>]*>.*?</section>', ' ', main, flags=re.S | re.I)
    text = clean(main)
    key = [clean(x) for x in re.findall(r'<h3[^>]*>(.*?)</h3>', main, re.S)]
    keyrefs = set()
    for k in key: keyrefs |= refs(k)
    studies.append(dict(n=n, href=f, title=title, q=qs.get(n, ''), text=text, tt=toks(title + ' ' + qs.get(n, '')), pt=toks(' '.join(phr.get(n, []))), phr=phr.get(n, []), refs=keyrefs))
N = len(studies)
df = collections.Counter()
for st in studies:
    st['tf'] = collections.Counter(toks(st['text']))
    for t in set(st['tf']) | set(st['tt']) | set(st['pt']): df[t] += 1
idf = {t: max(math.log((N + 1) / (c + 0.5)), 0.4) for t, c in df.items()}
data = {'idf': {t: round(v, 2) for t, v in idf.items() }, 'studies': []}
for st in studies:
    tw = collections.Counter(st['tt'])
    w = {}
    for t, c in st['tf'].items():
        if t in data['idf']:
            w[t] = (1 + math.log(c)) * idf[t]
    for t, c in tw.items():  # title and reader question words count triple
        if t in data['idf']:
            w[t] = w.get(t, 0) + 3 * idf[t]
    for t, c in collections.Counter(st['pt']).items():  # reader phrasings count double
        if t in data['idf']:
            w[t] = w.get(t, 0) + 2 * idf[t]
    top = sorted(w.items(), key=lambda kv: -kv[1])[:90]
    mx = top[0][1] if top else 1
    data['studies'].append({'n': st['n'], 'h': st['href'], 't': st['title'], 'q': st['q'], 'p': ' ' + ' zzz '.join(normp(x) for x in [st['title'], st['q']] + st['phr'] if x) + ' ',
                            'w': {t: round(v / mx * 10, 1) for t, v in top}, 'r': sorted(st['refs'])})
chips = {'a': [], 'p': []}
for line in open('build-tools/study-finder/chips.md', encoding='utf-8'):
    line = line.rstrip('\n')
    if not line.strip() or line.startswith('#'):
        continue
    anchor = line.startswith('A:')
    parts = [x.strip() for x in line[2:].split('|')] if anchor else [x.strip() for x in line.split('|')]
    chips['a' if anchor else 'p'].append([parts[0], parts[1]])
js = '/* generated by build-tools/study-finder/gen.py — do not edit by hand */\nwindow.STUDY_FINDER=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\nwindow.STUDY_CHIPS=' + json.dumps(chips, ensure_ascii=False, separators=(',', ':')) + ';\n'
open('study-finder-data.js', 'w', encoding='utf-8').write(js)
print(N, 'studies;', len(data['idf']), 'terms;', len(js) // 1024, 'KB')
