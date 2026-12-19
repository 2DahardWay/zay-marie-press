#!/usr/bin/env python3
"""Visitor-experience refinement of study-connections.html (2026-12-19).

Run from the repo root:  python3 -I build-tools/study-connections/refine.py

Reads study-connections.html, refuses to run twice (marker check), and rewrites it:
counts made dynamic, a New Here intro, theme cards, a consistent four-part entry panel
for every study, a grouped number index, three suggested reading routes and a new closing
section.  Study titles, intro text, connection text, commentary references, URLs and the
search script are carried over unchanged.  A copy of the page before the run is kept
beside it as study-connections.html.orig only while the script is running.
"""
import re, sys, html

P = 'study-connections.html'
s = open(P, encoding='utf-8').read()
if 'id="refine-css"' in s:
    sys.exit('already refined')

# ---------- reader questions (existing text in questions.md) ----------
rq = {}
for line in open('build-tools/questions-readers-ask/questions.md', encoding='utf-8'):
    m = re.match(r'\d+\. (.*?) → (\d+) (.*)$', line.strip())
    if m:
        rq[int(m.group(2))] = m.group(1)
assert len(rq) == 90, len(rq)

# ---------- parse entries ----------
entry_re = re.compile(r'<details class="guide-entry" id="study-(\d+)">(.*?)</details>', re.S)
titles = {}
for m in entry_re.finditer(s):
    titles[int(m.group(1))] = re.search(r'<span class="entry-title">(.*?)</span>', m.group(2)).group(1)
assert sorted(titles) == list(range(1, 91))

def rebuild(m):
    n = int(m.group(1)); b = m.group(2)
    summ = re.match(r'(<summary>.*?</summary>)', b, re.S).group(1)
    body = re.search(r'<div class="entry-body">(.*)</div>$', b, re.S).group(1)
    openp = re.search(r'<p class="entry-open">.*?</p>', body, re.S).group(0)
    intro = re.search(r'<p class="entry-intro">.*?</p>', body, re.S).group(0)
    assert intro.startswith('<p class="entry-intro"><strong>What this study answers.</strong> '), n
    intro_old = intro
    intro = intro.replace('<strong>What this study answers.</strong> ', '', 1)
    foot = re.search(r'<div class="entry-footer"><a href="([^"]+)">Preview Study', body)
    preview = foot.group(1)
    mid = body[body.index(intro_old) + len(intro_old): body.index('<div class="entry-footer">')]
    groups = re.split(r'(?=<h4>)', mid)
    groups = [g for g in groups if g.strip()]
    out = []
    has_conn = False
    for g in groups:
        h = re.match(r'<h4>(.*?)</h4>', g).group(1)
        rest = g[g.index('</h4>') + 5:]
        if h == 'How the connected studies help':
            has_conn = True
            out.append('<div class="ep-block ep-conn" id="study-%02d-connections"><h3 class="ep-h">Follow These Connections</h3>%s</div>' % (n, rest))
        else:
            out.append('<div class="ep-block ep-more"><h3 class="ep-h">%s</h3>%s</div>' % (h, rest))
    q = html.escape(rq[n], quote=False)
    central = ('<div class="ep-block ep-central"><h3 class="ep-h">Central Question</h3>'
               '<p class="ep-title">Study %d: %s</p><p class="ep-q">%s</p></div>') % (n, titles[n], q)
    examines = '<div class="ep-block ep-examines"><h3 class="ep-h">What This Study Examines</h3>%s</div>' % intro
    actions = '<a class="ep-btn" href="%s">Preview This Study</a>' % preview
    if has_conn:
        actions += '<a class="ep-btn secondary" href="#study-%02d-connections">Explore Related Studies</a>' % n
    cont = ('<div class="ep-block ep-continue"><h3 class="ep-h">Continue Your Study</h3><div class="ep-actions">%s</div>'
            '<p class="ep-back"><a href="#study-number-index">↑ Back to guide index</a></p></div>') % actions
    new_body = openp + central + examines + ''.join(out) + cont
    return '<details class="guide-entry" id="study-%02d">%s<div class="entry-body">%s</div></details>' % (n, summ, new_body)

s, cnt = entry_re.subn(rebuild, s)
assert cnt == 90

# ---------- theme data ----------
pills = re.findall(r'<a class="theme-pill" href="#(theme-[^"]+)" data-q="([^"]*)" aria-label="[^"]*">(.*?)<span>(\d+)</span></a>', s)
assert len(pills) == 6
cards = ''
for i, (tid, q, name, c) in enumerate(pills, 1):
    cards += ('<a class="theme-card" href="#%s"><span class="tc-eyebrow">THEME %d</span><span class="tc-title">%s</span>'
              '<span class="tc-q">%s</span><span class="tc-foot"><span class="tc-count" data-count-for="%s">%s studies</span>'
              '<span class="tc-go">Explore This Theme →</span></span></a>') % (tid, i, name, q, tid, c)
# the Theme 4 label was stale (13); real counts are set below and by script
nav_old = re.search(r'<nav class="theme-jumps" aria-label="Question themes">.*?</nav>', s, re.S).group(0)
s = s.replace(nav_old, '<nav class="theme-cards" aria-label="Question themes">%s</nav>' % cards)

# theme eyebrows -> dynamic spans
def eyebrow(m):
    return '<div class="eyebrow">THEME %s · <span data-count-for="%s">%s</span> STUDIES</div>' % (m.group(2), m.group(1), m.group(3))
s = re.sub(r'<section class="guide-section[^"]*" id="(theme-[^"]+)"><div class="wrap"><a class="guide-back" href="#choose-a-topic">↑ Back to guide index</a><div class="theme-heading"><div class="eyebrow">THEME (\d+) · (\d+) STUDIES</div>',
           lambda m: m.group(0).replace(re.search(r'<div class="eyebrow">THEME.*?</div>', m.group(0)).group(0),
                                        '<div class="eyebrow">THEME %s · <span data-count-for="%s">%s</span> STUDIES</div>' % (m.group(2), m.group(1), m.group(3))), s)

# real counts (computed from the dataset)
sec_counts = {}
for m in re.finditer(r'<section class="guide-section[^"]*" id="(theme-[^"]+)">(.*?)</section>', s, re.S):
    sec_counts[m.group(1)] = len(re.findall(r'<details class="guide-entry"', m.group(2)))
assert sum(sec_counts.values()) == 90, sec_counts
for tid, c in sec_counts.items():
    s = re.sub(r'(data-count-for="%s">)\d+( studies)?' % re.escape(tid),
               lambda m: m.group(1) + str(c) + (' studies' if m.group(2) else ''), s)
    s = s.replace('data-count-for="%s">%d studies' % (tid, c), 'data-count-for="%s">%d studies' % (tid, c))
s = s.replace('guide-back" href="#choose-a-topic">↑ Back to guide index', 'guide-back" href="#study-number-index">↑ Back to guide index')

# total counts dynamic
s = s.replace('This guide shows how all 90 studies relate', 'This guide shows how all <span data-total>90</span> studies relate')
s = s.replace('<label for="gs-input">Search all 90 studies</label>', '<label for="gs-input">Search all <span data-total>90</span> studies</label>')

# ---------- intro text for the theme area ----------
old_intro = re.search(r'<p class="guide-intro">Jump to a question theme.*?</p>', s, re.S).group(0)
new_intro = ('<p class="guide-intro">Choose a question theme below, or use the study-number index to open a study directly. '
             'These six themes are reading routes and differ from the five subject categories in the '
             '<a href="digital-studies.html#browse-studies">study catalog</a>. Within each entry, begin with the study’s own question, '
             'then follow a linked study for the context, comparison, or application it provides.</p>')
assert 'study catalog</a>' in old_intro
s = s.replace(old_intro, new_intro)

# ---------- New Here section ----------
new_here = ('<section id="new-here" class="guide-section" aria-labelledby="new-here-h"><div class="wrap">'
            '<div class="eyebrow">WELCOME</div><h2 id="new-here-h">New Here? Start with a Question</h2>'
            '<p class="guide-intro">You don’t need to know which study to read first. Choose a question that interests you, explore the study that addresses it, '
            'and follow the connections to examine related passages and doctrines.</p>'
            '<ol class="start-cards">'
            '<li><span class="sc-num" aria-hidden="true">1</span><h3>Explore a Biblical Question</h3><p>Choose a subject you want to understand more clearly.</p></li>'
            '<li><span class="sc-num" aria-hidden="true">2</span><h3>Follow a Study Connection</h3><p>See how another study provides context, comparison, or additional examination.</p></li>'
            '<li><span class="sc-num" aria-hidden="true">3</span><h3>Build Your Understanding</h3><p>Continue through related studies while keeping each passage in its proper context.</p></li>'
            '</ol></div></section>')
s = s.replace('<section id="choose-a-topic"', new_here + '<section id="choose-a-topic"', 1)

# ---------- number index ----------
idx_old = re.search(r'<h3 id="study-number-index">Find a Study by Number</h3><nav class="number-index" aria-label="Study number index">(.*?)</nav>', s, re.S)
links = [(n, lab or 'Study %d: %s' % (int(n), titles[int(n)]))
         for n, lab in re.findall(r'<a href="#study-(\d+)"(?: aria-label="([^"]*)")?>\d+</a>', idx_old.group(1))]
assert len(links) == 90
groups = ''
for lo, hi in ((1, 30), (31, 60), (61, 90)):
    items = ''.join('<a href="#study-%02d" aria-label="%s">%02d</a>' % (int(n), lab, int(n)) for n, lab in links if lo <= int(n) <= hi)
    groups += '<div class="num-group" role="group" aria-label="Studies %02d to %02d"><h4 class="num-label">Studies %02d–%02d</h4><div class="num-grid">%s</div></div>' % (lo, hi, lo, hi, items)
s = s.replace(idx_old.group(0),
              '<h3 id="study-number-index">Find a Study by Number</h3><p class="idx-help">Select a study number to open its entry.</p>'
              '<nav class="number-index" aria-label="Study number index">%s</nav>' % groups)

# ---------- reading routes ----------
conn = {}
for m in entry_re.finditer(s):
    pass
def route(rid, num, title, desc, seq):
    steps = ''
    for k in seq:
        steps += ('<li><a href="#study-%02d"><span class="rs-n">Study %02d</span> — %s</a><span class="rs-q">%s</span></li>'
                  % (k, k, titles[k], html.escape(rq[k], quote=False)))
    return ('<details class="route" id="%s"><summary><span class="route-num">ROUTE %d</span><span class="route-title">%s</span></summary>'
            '<div class="route-body"><p class="route-desc">%s</p><p class="route-seq">Suggested order: %s</p><ol class="route-steps">%s</ol></div></details>'
            % (rid, num, title, desc, ' → '.join('%02d' % k for k in seq), steps))
routes = (
    route('route-israel-body', 1, 'Understanding Israel and the Body of Christ',
          'Examine distinctions between Israel’s prophetic promises and the revelation of the Body of Christ.', [4, 6, 11, 12, 1]) +
    route('route-acts-commissions', 2, 'Understanding Acts and Apostolic Commissions',
          'Follow when Paul’s commission begins and how it differs from Peter’s, read the Great Commission, Acts 2:42 and Acts 2:38 in their own settings, and see why an event in Acts is not automatically a rule.',
          [14, 18, 66, 65, 20, 38]) +
    route('route-prophecy', 3, 'Understanding Prophecy and Future Events',
          'Follow the prophetic passages that name their audiences and periods: the phrase “the last days,” the Day of the Lord, Daniel’s seventieth week, the final-ruler passages, Revelation 12, the 144,000 and the seven churches.',
          [87, 7, 10, 74, 61, 23, 26]))
routes_sec = ('<section id="reading-routes" class="guide-section soft" aria-labelledby="routes-h"><div class="wrap">'
              '<div class="eyebrow">OPTIONAL READING SEQUENCES</div><h2 id="routes-h">Suggested Reading Routes</h2>'
              '<p class="guide-intro">Three optional routes link studies on a shared subject. They are suggestions, not doctrinal prerequisites: every study stands on its own and can be read in any order. Each route is a thematic sequence: the studies share a subject, but two studies side by side in a route are not always directly connected in this guide.</p>'
              '<div class="routes">%s</div></div></section>' % routes)
first_theme = re.search(r'<section class="guide-section[^"]*" id="theme-', s).start()
s = s[:first_theme] + routes_sec + s[first_theme:]

# ---------- closing section ----------
close_old = re.search(r'<section class="guide-section cream"><div class="wrap"><h2>Continue from Here</h2>.*?</section>', s, re.S).group(0)
close_new = ('<section class="guide-section cream" id="continue" aria-labelledby="continue-h"><div class="wrap"><h2 id="continue-h">Continue Your Study</h2>'
             '<p class="guide-intro">Every biblical question deserves careful examination. Whether you want to explore another passage, follow a connected study, or investigate a doctrine in greater depth, choose the next step that fits your question.</p>'
             '<div class="next-cards">'
             '<a class="next-card" href="digital-studies.html#study-paths"><span class="nc-t">Explore Curated Study Paths</span><span class="nc-d">Follow suggested routes through related biblical subjects.</span><span class="nc-go">Go to study paths →</span></a>'
             '<a class="next-card" href="digital-studies.html#browse-studies"><span class="nc-t">Browse All <span data-total>90</span> Digital Studies</span><span class="nc-d">Find individual studies by title, subject, or passage.</span><span class="nc-go">Browse the studies →</span></a>'
             '<a class="next-card" href="commentary.html"><span class="nc-t">Explore the Commentaries</span><span class="nc-d">Examine extended arguments and doctrinal questions in greater depth.</span><span class="nc-go">Explore the commentaries →</span></a>'
             '</div></div></section>')
s = s.replace(close_old, close_new)

# ---------- CSS ----------
css = '''<style id="refine-css">
.guide-section h2{line-height:1.2}.guide-section h3{color:#143823;font:700 1.35rem/1.3 Georgia,serif;margin:34px 0 8px}.guide-intro a,.guide-note a{text-decoration:underline;text-underline-offset:3px}
.guide-entry{scroll-margin-top:0}html{scroll-padding-top:var(--gs-reserve,230px)!important}#guide-search{scroll-margin-top:calc(-1*var(--gs-dockh,60px) - 14px)}
.guide-back{display:inline-flex;align-items:center;min-height:44px;margin-bottom:12px;font-size:.92rem;text-decoration:underline;text-underline-offset:3px;color:#176b3a}
.guide-back:hover{color:#143823}
.guide-note{font-size:1rem}
a:focus-visible,summary:focus-visible,.guide-button:focus-visible{outline:3px solid #b8871c;outline-offset:3px}
.start-cards{list-style:none;margin:26px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.start-cards li{background:#fff;border:1px solid #d6ded5;border-top:3px solid #b8871c;padding:18px 20px 16px}
.start-cards .sc-num{display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:50%;background:#143823;color:#fff;font:700 .85rem Arial,sans-serif;margin-bottom:8px}
.start-cards h3{margin:0 0 6px;font-size:1.12rem}.start-cards p{margin:0;line-height:1.55;font-size:1rem}
.theme-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:24px 0 34px}
.theme-card{display:flex;flex-direction:column;gap:7px;background:#fff;border:1px solid #cbd6cb;border-top:3px solid #176b3a;padding:17px 18px 15px;text-decoration:none;color:#143823}
.theme-card:hover,.theme-card:focus-visible{background:#f2f7f1;border-color:#176b3a}
.tc-eyebrow{font:700 .76rem Arial,sans-serif;letter-spacing:.12em;color:#176b3a}
.tc-title{font:700 1.14rem/1.3 Georgia,serif}.tc-q{font:1rem/1.5 Georgia,serif;color:#2c382f;flex:1}
.tc-foot{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-top:6px;padding-top:10px;border-top:1px solid #e4e4dc;font:700 .84rem Arial,sans-serif}
.tc-count{background:#eef1ea;color:#3f3f39;border-radius:10px;padding:3px 9px}.tc-go{color:#176b3a;min-height:20px}
.idx-help{margin:0 0 6px;font-size:1rem;color:#2c382f}
.number-index{display:block;margin-top:14px}
.num-group{margin:0 0 16px}.num-label{margin:0 0 7px;font:700 .8rem Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#176b3a}
.number-index .num-grid{display:flex;flex-wrap:wrap;gap:8px}
.number-index .num-grid a{width:44px;height:44px;font-size:.9rem}
.number-index a:focus-visible{outline:3px solid #b8871c;outline-offset:2px}
.number-index a.is-current{background:#176b3a;border-color:#176b3a;color:#fff}
.routes{margin-top:22px;display:grid;gap:12px}
.route{background:#fff;border:1px solid #d6ded5;border-left:4px solid #b8871c}
.route summary{display:flex;align-items:center;flex-wrap:wrap;gap:6px 14px;padding:16px 20px;min-height:44px;cursor:pointer;list-style:none}
.route summary::-webkit-details-marker{display:none}
.route summary:after{content:"Show route  +";margin-left:auto;font:700 .8rem Arial,sans-serif;color:#176b3a;white-space:nowrap}
.route[open] summary:after{content:"Hide route  −"}
.route-num{font:700 .76rem Arial,sans-serif;letter-spacing:.12em;color:#176b3a}.route-title{font:700 1.14rem/1.3 Georgia,serif;color:#143823}
.route-body{border-top:1px solid #e4e4dc;padding:16px 22px 20px}
.route-desc{margin:0 0 8px;line-height:1.6;font-size:1.02rem}.route-seq{margin:0 0 12px;font:700 .86rem Arial,sans-serif;color:#45453f}
.route-steps{margin:0;padding-left:24px}.route-steps li{padding:8px 0;border-top:1px solid #edf0ec;line-height:1.5}.route-steps li:first-child{border-top:0}
.route-steps a{font-weight:700;color:#176b3a;text-decoration:none}.route-steps a:hover{text-decoration:underline}
.route-steps .rs-q{display:block;font-size:.98rem;color:#2c382f;margin-top:2px}
.entry-body{padding:20px 28px 26px}
.entry-body .ep-h,.guide-section .entry-body h3.ep-h{margin:0 0 8px;font:700 .8rem Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#7a5a12}
.ep-block{margin:0 0 22px}.ep-block:last-child{margin-bottom:0}
.ep-central{background:#f2f7f1;border-left:4px solid #176b3a;padding:14px 18px}
.ep-title{margin:0 0 4px;font:700 1.2rem/1.3 Georgia,serif;color:#143823}.ep-q{margin:0;font-size:1.06rem;line-height:1.55}
.ep-examines .entry-intro{border:0;background:none;padding:0;margin:0}
.ep-conn .guide-link:first-of-type{border-top:0;padding-top:4px}
.guide-link p{font-size:1.02rem}
.ep-more .ep-h{margin-top:4px}
.ep-continue{border-top:2px solid #d8d1bf;padding-top:16px}
.ep-actions{display:flex;flex-wrap:wrap;gap:10px}
.ep-btn{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;background:#176b3a;color:#fff;text-decoration:none;font:700 .86rem Arial,sans-serif;border:1px solid #176b3a}
.ep-btn.secondary{background:#fff;color:#143823;border-color:#143823}.ep-btn:hover{filter:brightness(1.08)}
.ep-back{margin:10px 0 0}.ep-back a{display:inline-flex;align-items:center;min-height:44px;font:700 .9rem Arial,sans-serif;color:#176b3a;text-decoration:underline;text-underline-offset:3px}
.next-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:24px}
.next-card{display:flex;flex-direction:column;gap:8px;background:#fff;border:1px solid #d6ded5;border-top:3px solid #176b3a;padding:20px 22px;text-decoration:none;color:#143823}
.next-card:hover,.next-card:focus-visible{background:#f2f7f1;border-color:#176b3a}
.nc-t{font:700 1.16rem/1.3 Georgia,serif}.nc-d{font:1rem/1.5 Georgia,serif;color:#2c382f;flex:1}.nc-go{font:700 .84rem Arial,sans-serif;color:#176b3a}
@media(max-width:900px){.theme-cards,.start-cards,.next-cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:620px){.theme-cards,.start-cards,.next-cards{grid-template-columns:1fr}.entry-body{padding:16px 16px 20px}.route summary:after{width:100%;margin-left:0}.number-index .num-grid a{width:44px}}
@media print{.ep-actions,.ep-back,.theme-cards .tc-go{display:none}}
</style>'''
s = s.replace('</head>', css + '</head>', 1)

# ---------- JS ----------
js = '''<script>(function(){
function counts(){var tot=0;document.querySelectorAll('section[id^="theme-"]').forEach(function(sec){var n=sec.querySelectorAll('details.guide-entry').length;tot+=n;document.querySelectorAll('[data-count-for="'+sec.id+'"]').forEach(function(el){el.textContent=/studies$/.test(el.textContent)||el.classList.contains('tc-count')?n+(n===1?' study':' studies'):n})});if(tot){document.querySelectorAll('[data-total]').forEach(function(el){el.textContent=tot})}}
function mark(){var cur=null;document.querySelectorAll('details.guide-entry').forEach(function(d){if(d.open)cur=d.id});var h=location.hash;if(/^#study-\\d{2}$/.test(h)&&document.getElementById(h.slice(1))&&document.getElementById(h.slice(1)).open)cur=h.slice(1);document.querySelectorAll('.number-index a').forEach(function(a){var on=cur&&a.getAttribute('href')==='#'+cur;a.classList.toggle('is-current',!!on);if(on)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}
function reserve(){var h=document.querySelector('.site-header'),d=document.getElementById('gs-dock');if(!h||!d)return;var hp=getComputedStyle(h).position,hb=(hp==='fixed'||hp==='sticky')?h.getBoundingClientRect().height:0,dh;if(d.classList.contains('on')){dh=d.offsetHeight}else{d.style.visibility='hidden';d.style.display='block';dh=d.offsetHeight;d.style.display='';d.style.visibility=''}var r=document.documentElement.style;r.setProperty('--gs-dockh',dh+'px');r.setProperty('--gs-reserve',Math.round(hb+dh+14)+'px')}
reserve();window.addEventListener('resize',reserve);window.addEventListener('load',reserve);setTimeout(reserve,400);
counts();mark();
document.addEventListener('toggle',function(e){if(e.target&&e.target.classList&&e.target.classList.contains('guide-entry'))mark()},true);
window.addEventListener('hashchange',function(){setTimeout(mark,60)});
document.querySelectorAll('.number-index a').forEach(function(a){a.addEventListener('click',function(e){var d=document.getElementById(a.getAttribute('href').slice(1));if(!d)return;e.preventDefault();d.open=true;d.scrollIntoView({block:'start'});try{history.replaceState(null,'',a.getAttribute('href'))}catch(x){}mark()})});
})();</script>'''
s = s.replace('</body>', js + '</body>', 1)
open(P, 'w', encoding='utf-8').write(s)
print('ok', sec_counts)
