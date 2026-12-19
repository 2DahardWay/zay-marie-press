#!/usr/bin/env python3
"""Add (or check) a Study Connections Guide entry in the current panel format.

Run from the repo root:
    python3 build-tools/study-connections/add_entry.py spec.json            # write
    python3 build-tools/study-connections/add_entry.py spec.json --check    # dry run
    python3 build-tools/study-connections/add_entry.py spec.json --page tmp.html

spec.json (all text reader-facing; no internal working terms):
{
  "number": 91,
  "title": "The Title",
  "slug_file": "study-91-the-title.html",
  "theme": "theme-life-and-standing-in-christ",    # id of the theme section
  "examines": "Study 91 asks ... (one or two sentences, no answer stated)",
  "connections": [ {"href": "study-04-....html", "label": "Study 4 — Title", "note": "one sentence"} ],
  "more": [ {"heading": "Commentary volumes on the same passages",
             "links": [ {"href": "...", "label": "...", "note": "..."} ]} ]
}
The reader question comes from build-tools/questions-readers-ask/questions.md
(add the study's line there first, as the Master Standard requires).

What it does, in one pass:
  * builds the entry in the four-part panel format (Open link, Central Question,
    What This Study Examines, Follow These Connections, extra link blocks,
    Continue Your Study) and appends it to the END of its theme section;
  * adds the number-index link (new group of 30 when the last is full);
  * updates every static count (theme eyebrow and card, the [data-total] spans,
    the three meta descriptions, Browse All) so the page is right without scripts.
It refuses to run when the entry already exists, and re-parses the result
(every entry has all panels, ids unique, counts agree) before writing.
"""
import html, json, re, sys

args = [a for a in sys.argv[1:] if not a.startswith('--')]
check = '--check' in sys.argv
page = 'study-connections.html'
if '--page' in sys.argv:
    page = sys.argv[sys.argv.index('--page') + 1]
    args = [a for a in args if a != page]
spec = json.load(open(args[0], encoding='utf-8'))
n, title = spec['number'], spec['title']
esc = lambda t: html.escape(t, quote=False)

s = open(page, encoding='utf-8').read()
assert 'id="study-%02d"' % n not in s, 'entry already exists'

# reader question
rq = None
for line in open('build-tools/questions-readers-ask/questions.md', encoding='utf-8'):
    m = re.match(r'\d+\. (.*?) → (\d+) (.*)$', line.strip())
    if m and int(m.group(2)) == n:
        rq = m.group(1)
assert rq, 'add the reader question for study %d to questions.md first' % n

def links(items):
    return ''.join('<div class="guide-link"><a href="%s">%s</a><p>%s</p></div>' % (
        i['href'], esc(i['label']), esc(i['note'])) for i in items)

parts = ['<p class="entry-open"><a href="%s">Open Study %d: %s →</a></p>' % (spec['slug_file'], n, esc(title)),
         '<div class="ep-block ep-central"><h3 class="ep-h">Central Question</h3><p class="ep-title">Study %d: %s</p><p class="ep-q">%s</p></div>' % (n, esc(title), esc(rq)),
         '<div class="ep-block ep-examines"><h3 class="ep-h">What This Study Examines</h3><p class="entry-intro">%s</p></div>' % esc(spec['examines'])]
conn = spec.get('connections') or []
if conn:
    parts.append('<div class="ep-block ep-conn" id="study-%02d-connections"><h3 class="ep-h">Follow These Connections</h3>%s</div>' % (n, links(conn)))
for blk in spec.get('more') or []:
    parts.append('<div class="ep-block ep-more"><h3 class="ep-h">%s</h3>%s</div>' % (esc(blk['heading']), links(blk['links'])))
acts = '<a class="ep-btn" href="%s">Preview This Study</a>' % spec['slug_file']
if conn:
    acts += '<a class="ep-btn secondary" href="#study-%02d-connections">Explore Related Studies</a>' % n
parts.append('<div class="ep-block ep-continue"><h3 class="ep-h">Continue Your Study</h3><div class="ep-actions">%s</div>'
             '<p class="ep-back"><a href="#study-number-index">↑ Back to guide index</a></p></div>' % acts)
entry = ('<details class="guide-entry" id="study-%02d"><summary><span class="entry-top">STUDY %02d</span>'
         '<span class="entry-title">%s</span></summary><div class="entry-body">%s</div></details>') % (n, n, esc(title), ''.join(parts))

# append at end of its theme section
sec = re.search(r'(<section class="guide-section[^"]*" id="%s">.*?)(</div></section>)' % re.escape(spec['theme']), s, re.S)
assert sec, 'theme section not found'
s = s[:sec.end(1)] + entry + s[sec.end(1):]

# totals and theme counts (static fallbacks)
old_total = len(re.findall(r'<details class="guide-entry"', s)) - 1
new_total = old_total + 1
s = s.replace('<span data-total>%d</span>' % old_total, '<span data-total>%d</span>' % new_total)
s = s.replace('all %d Zay-Marie Press' % old_total, 'all %d Zay-Marie Press' % new_total)
def theme_n(tid):
    m = re.search(r'<section class="guide-section[^"]*" id="%s">(.*?)</section>' % re.escape(tid), s, re.S)
    return len(re.findall(r'<details class="guide-entry"', m.group(1)))
t = spec['theme']; tn = theme_n(t)
s = re.sub(r'(data-count-for="%s">)\d+( studies)' % re.escape(t), r'\g<1>%d\2' % tn, s)
s = re.sub(r'(data-count-for="%s">)\d+(</span> STUDIES)' % re.escape(t), r'\g<1>%d\2' % tn, s)

# number index: last group, or a new one
groups = list(re.finditer(r'(<div class="num-group"[^>]*><h4 class="num-label">Studies (\d+)–(\d+)</h4><div class="num-grid">)(.*?)(</div></div>)', s, re.S))
last = groups[-1]
link = '<a href="#study-%02d" aria-label="Study %d: %s">%02d</a>' % (n, n, esc(title), n)
if len(re.findall(r'<a href', last.group(4))) < 30:
    lo = int(last.group(2)); hi = lo + 29
    new = ('<div class="num-group" role="group" aria-label="Studies %02d to %d"><h4 class="num-label">Studies %02d–%d</h4><div class="num-grid">%s%s</div></div>'
           % (lo, n, lo, n, last.group(4), link))
else:
    lo = int(last.group(2)) + 30
    new = last.group(0) + ('<div class="num-group" role="group" aria-label="Studies %02d to %d"><h4 class="num-label">Studies %02d–%d</h4><div class="num-grid">%s</div></div>' % (lo, n, lo, n, link))
s = s[:last.start()] + new + s[last.end():]

# verify before writing
ents = re.findall(r'<details class="guide-entry" id="study-(\d+)">(.*?)</details>', s, re.S)
ids = [int(i) for i, _ in ents]
assert len(ids) == len(set(ids)) == new_total, (len(ids), new_total)
for i, b in ents:
    for need in ('entry-open', 'ep-central', 'ep-examines', 'ep-continue'):
        assert need in b, (i, need)
assert s.count('<a href="#study-') >= new_total
print('entry %d added; total %d; theme %s now %d' % (n, new_total, t, tn))
if not check:
    open(page, 'w', encoding='utf-8').write(s)
    print('written', page)
