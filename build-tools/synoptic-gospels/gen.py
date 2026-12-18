# Generates synoptic-gospels.html. Presentation: build-tools/synoptic-gospels/override.css (CLAUDE.md v1.246). Review copy using the Harmony page's styles and start-here.html's head, header, footer.
# Run from the repo root:  python3 build-tools/synoptic-gospels/gen.py
import re, sys, html
sys.path.insert(0, 'build-tools/synoptic-gospels')
from data import SECTIONS
hg = open('build-tools/harmony-of-the-gospels/gen.py', encoding='utf-8').read()
OVERRIDE = open('build-tools/synoptic-gospels/override.css', encoding='utf-8').read()
CSS = hg[hg.index("CSS = '''")+len("CSS = '''"):hg.index("</style>'''")+len("</style>")]
src = open('start-here.html', encoding='utf-8').read()
head = src[:src.index('<style>')]; tail = src[src.index('<footer'):]
T = "The Synoptic Gospels | Zay-Marie Press"
D = "How Matthew, Mark, and Luke relate: what the three Gospels share, what only two share, what each has alone, and the main ways readers have explained the relationship. A free companion to the Harmony of the Gospels."
head = head.replace('Start Here: Prophecy and Mystery | Zay-Marie Press', T)
head = re.sub(r'content="Where to begin if the distinction[^"]*"', 'content="' + D + '"', head)
head = head.replace('start-here.html', 'synoptic-gospels.html')
LINKS = [('Gospel Commentary Volume 3','commentary-gospel-03-the-olivet-discourse.html'),('Gospel Commentary Volume 1','commentary-gospel-01-the-sermon-on-the-mount.html'),('Study 71','study-71-the-genealogies-of-jesus.html')]
def esc(t):
    t = html.escape(t, quote=False)
    for k, v in LINKS: t = t.replace(k, '<a href="%s">%s</a>' % (v, k))
    return t
def cell(label, ref):
    if not ref: return '<td class="none" data-l="%s"><span class="dash" aria-hidden="true">—</span><span class="nr">Not recorded</span></td>' % label
    return '<td class="ref" data-l="%s">%s</td>' % (label, html.escape(ref, quote=False))
def section(num, title, key, desc, rows):
    o = ['<details class="hg-sec" id="%s"><summary><span class="num">%s.</span> <span class="ttl">%s</span> <small class="cnt">%d entries</small><span class="tog" aria-hidden="true"></span></summary><div class="in"><p class="d">%s</p>' % (key, num, html.escape(title), len(rows), esc(desc))]
    o.append('<table class="hg-table"><caption class="nr">%s: Matthew, Mark and Luke compared</caption><thead><tr><th class="ev" scope="col">Event or teaching</th><th scope="col">Matthew</th><th scope="col">Mark</th><th scope="col">Luke</th></tr></thead><tbody>' % html.escape(title))
    for i, (t, m, mk, l, kind, note) in enumerate(rows, 1):
        o.append('<tr class="ent" id="%s-%02d"><th class="ev" scope="row">%s</th>%s%s%s</tr>' % (key, i, html.escape(t), cell('Matthew', m), cell('Mark', mk), cell('Luke', l)))
        if note:
            tag = '<span class="hg-flag">&#9873; Comparison Note</span>' if kind == 'q' else '<span class="hg-note">Note</span>'
            o.append('<tr class="nt %s"><td colspan="4">%s %s</td></tr>' % (kind, tag, esc(note)))
    o.append('</tbody></table></div></details>')
    return ''.join(o)
total = sum(len(s[4]) for s in SECTIONS); flags = sum(1 for s in SECTIONS for r in s[4] if r[4] == 'q')
jump = ''.join('<li><a href="#%s">%s. %s</a></li>' % (k, n, html.escape(t)) for n, t, k, d, r in SECTIONS)
tables = ''.join(section(*s) for s in SECTIONS)
VIEWS = [
("Markan priority","Mark was written first, and Matthew and Luke each drew on it.","Much of Mark appears in Matthew, Luke or both, often in the same order."),
("Markan priority with a second source","In addition to Mark, Matthew and Luke drew on a collection of sayings that no longer survives, often called Q. This is usually called the two-source view.","It accounts for the teaching Matthew and Luke share and Mark lacks (Section 3) without one of them depending on the other."),
("Luke used Matthew","Mark was first, and Luke used both Mark and Matthew, so no separate sayings source is needed.","It explains the shared Matthew–Luke teaching without a document that has not survived."),
("Matthean priority","Matthew was written first, and Mark abridged Matthew, with Luke also in view.","It follows the order in which early Christian writers listed the Gospels."),
("Independent accounts","Each writer worked from his own sources, including eyewitness testimony and oral tradition, without depending on another Gospel.","It reads the differences in wording and order as the marks of separate accounts of the same events."),
]
vh = ''.join('<li><strong>%s.</strong> %s <em>The strongest point made for it:</em> %s</li>' % (html.escape(a), html.escape(b), html.escape(c)) for a, b, c in VIEWS)
MAIN = '''<main>
<section class="hg-hero"><div class="wrap"><div class="hg-pill">Free · Study Resource</div><h1>The Synoptic Gospels</h1><p class="st">How Matthew, Mark, and Luke Relate</p><p>A companion to the <a href="harmony-of-the-gospels.html">Harmony of the Gospels</a>. See what the first three Gospels share, what only two share, what each has alone, and the main ways readers have explained the relationship.</p>
<nav class="sg-nav" aria-label="On this page"><div class="sg-grp"><p class="sg-gh" id="ng1">Understanding the Gospels</p><ul class="hg-jump" aria-labelledby="ng1"><li><a href="#what-is"><b>1</b> What “Synoptic” means</a></li><li><a href="#views"><b>7</b> How readers explain it</a></li></ul></div><div class="sg-grp"><p class="sg-gh" id="ng2">Comparing the Accounts</p><ul class="hg-jump" aria-labelledby="ng2"><li><a href="#triple"><b>2</b> What the three share</a></li><li><a href="#double"><b>3</b> What only two share</a></li><li><a href="#alone"><b>4</b> What each has alone</a></li><li><a href="#settings"><b>5</b> Different settings</a></li><li><a href="#wording"><b>6</b> Wording differences</a></li></ul></div><div class="sg-grp"><p class="sg-gh" id="ng3">Studying Further</p><ul class="hg-jump" aria-labelledby="ng3"><li><a href="#observe"><b>8</b> How to read the three together</a></li><li><a href="#next"><b>9</b> Where to go next</a></li></ul></div></nav></div></section></div></section>

<section class="hg" id="what-is"><div class="wrap"><h2>1. What “Synoptic” Means</h2>
<p class="sub">“Synoptic” comes from a Greek word meaning “seeing together.” It is a label readers use for Matthew, Mark and Luke, because the three can be set side by side and seen as one view of the Lord’s ministry. John is usually studied apart, because most of what it records is found only in John.</p>
<p class="hg-map">The label is a study term. It is not found in Scripture, and it does not rank the Gospels.</p>
<p class="sub" style="margin-top:18px">The Gospel accounts themselves remain the authority. Luke states that many had undertaken to set the matters in order and that he followed them from the first (Luke 1:1–4); the text does not name the sources. This page reports what the three accounts show and then lists, briefly, how readers have explained the relationship. It argues for none of them.</p>
<p class="hg-pd">Observe the accounts before choosing an explanation of how they are related.</p>
<p class="sub" style="margin-top:18px">Matthew, Mark and Luke are compared here by reference, not by quotation. Open each passage and read it in its own context. The <a href="harmony-of-the-gospels.html">Harmony of the Gospels</a> shows all four Gospels side by side and carries Comparison Notes on related passages.</p></div></section>

<section class="hg alt" id="tables"><div class="wrap"><h2>The Comparison</h2><p class="sub">%d entries in five sections. Open a section to compare the three accounts. Where a Gospel has no corresponding account, the cell says so. The order inside a section is a convenience, not a claim about chronology.</p>
<p class="sg-instr">Select any category below to compare the Gospel accounts by Scripture reference.</p>
<div class="hg-bar"><button type="button" id="hg-open">Expand all sections</button><button type="button" id="hg-close">Collapse all sections</button></div>
<div class="hg-key"><span><span class="hg-note">Note</span> what the text itself shows</span><span><span class="hg-flag">&#9873; Comparison Note</span> apparently related passages where the page does not silently settle a question of identification, sequence or wording (%d marked)</span></div>
<nav aria-label="Comparison categories"><ul class="hg-jump sg-catjump" style="margin:0 0 22px">%s</ul></nav>
%s</div></section>

<section class="hg" id="views"><div class="wrap"><h2>7. How Readers Have Explained the Relationship</h2>
<p class="sub">Readers have long noticed the agreements and differences recorded above and have explained them in several ways. These are explanations offered by readers. They are not statements of Scripture, and this page does not decide among them.</p>
<ul class="hg-q" style="columns:1;max-width:860px">%s</ul>
<p class="sub" style="margin-top:20px">What the text itself shows does not depend on which explanation a reader holds: each Gospel records its own account, with its own details, for its own readers. Whatever a reader concludes about the relationship, each passage is still read in its own setting, by what it says and to whom.</p></div></section>

<section class="hg alt" id="observe"><div class="wrap"><h2>8. How to Read the Three Together</h2><p class="sub">Bring these questions to each set of parallel passages.</p>
<ul class="hg-q"><li>Which Gospels record this event or teaching, and which do not?</li><li>Who is speaking, and who is addressed?</li><li>Where does the passage place the event?</li><li>What does each account include that the others leave out?</li><li>Do the accounts differ in wording, number, order or setting?</li><li>Does a similar account necessarily describe the same occasion?</li><li>What does the passage say it is for?</li><li>What does each Gospel say about its own purpose and readers?</li><li>What has been revealed at this point, and what has not yet been?</li><li>What must be kept as a question rather than answered?</li></ul>
<p class="sub" style="margin-top:20px">Keep observation and inference apart. What a passage states is one thing; what a reader concludes from it is another, and the second should be tested against the rest of Scripture.</p></div></section>

<section class="hg" id="next"><div class="wrap"><h2>9. Where to Go Next</h2><p class="sub">These free and paid resources take up the Gospels from other directions.</p>
<ul class="hg-rel">
<li><a href="harmony-of-the-gospels.html">Harmony of the Gospels<span>All four Gospels side by side, with Comparison Notes.</span><em class="tag free">Free resource</em></a></li>
<li><a href="commentary-gospel-01-the-sermon-on-the-mount.html">The Sermon on the Mount | Gospel Commentary Series<span>Section 5 in depth.</span><em class="tag paid">Paid commentary volume</em></a></li>
<li><a href="commentary-gospel-03-the-olivet-discourse.html">The Olivet Discourse | Gospel Commentary Series<span>The Olivet passages in depth.</span><em class="tag paid">Paid commentary volume</em></a></li>
<li><a href="packet-matthew.html">Bible Book Companion: Matthew<span>The book through its key passages.</span><em class="tag paid">Paid companion</em></a></li>
<li><a href="packet-mark.html">Bible Book Companion: Mark<span>The book through its key passages.</span><em class="tag paid">Paid companion</em></a></li>
<li><a href="packet-luke.html">Bible Book Companion: Luke<span>The book through its key passages.</span><em class="tag paid">Paid companion</em></a></li>
<li><a href="jesus-ministry-map.html">The Lord’s Ministry Route Map<span>Where the ministry took place.</span><em class="tag free">Free resource</em></a></li>
<li><a href="parables.html">Parable Studies<span>The parables, one study each.</span><em class="tag paid">Paid parable studies</em></a></li>
</ul></div></section>
<script>
(function(){var s=document.querySelectorAll('details.hg-sec');
function all(o){for(var i=0;i<s.length;i++){s[i].open=o}}
var a=document.getElementById('hg-open'),b=document.getElementById('hg-close');
if(a)a.addEventListener('click',function(){all(true)});if(b)b.addEventListener('click',function(){all(false)});
function openHash(){var h=location.hash.slice(1);if(!h)return;var t=document.getElementById(h);if(!t)return;var d=t.closest?t.closest('details.hg-sec'):null;if(d){d.open=true;t.scrollIntoView()}}
window.addEventListener('hashchange',openHash);openHash();
var j=document.querySelectorAll('.hg-jump a[href^="#"]');for(var i=0;i<j.length;i++){j[i].addEventListener('click',function(e){var id=this.getAttribute('href').slice(1),t=document.getElementById(id);if(t&&t.tagName==='DETAILS')t.open=true})}
})();
</script>
</main>''' % (total, flags, jump, tables, vh)
out = head + CSS + OVERRIDE + '</head><body>'
hs = src.index('<header'); me = src.index('<main')
out += src[hs:me] + MAIN + tail
open('synoptic-gospels.html', 'w', encoding='utf-8').write(out)
print('entries', total, 'comparison notes', flags)
