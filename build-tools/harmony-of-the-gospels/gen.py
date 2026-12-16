# Generates harmony-of-the-gospels.html from start-here.html's head, header and footer.
# Run from the repo root:  python3 build-tools/harmony-of-the-gospels/gen.py
# Content lives in build-tools/harmony-of-the-gospels/data.py (SECTIONS). Edit there and regenerate.
import re, sys, html
sys.path.insert(0, 'build-tools/harmony-of-the-gospels')
from data import SECTIONS

src = open('start-here.html', encoding='utf-8').read()
head = src[:src.index('<style>')]
tail = src[src.index('<footer'):]
T = "Harmony of the Gospels | Zay-Marie Press"
D = "A side-by-side guide to Matthew, Mark, Luke, and John: where the four Gospels record the same event or teaching, where one preserves what another does not, and why those similarities and distinctions matter. Free study resource."
head = head.replace('Start Here: Prophecy and Mystery | Zay-Marie Press', T)
head = re.sub(r'content="Where to begin if the distinction[^"]*"', 'content="' + D + '"', head)
head = head.replace('start-here.html', 'harmony-of-the-gospels.html')

LINKS = [
 ('Gospel Commentary Volume 3', 'commentary-gospel-03-the-olivet-discourse.html'),
 ('Gospel Commentary Volume 5', 'commentary-gospel-05-the-upper-room.html'),
 ('Study 71', 'study-71-the-genealogies-of-jesus.html'),
 ('Study 72', 'study-72-the-lords-supper.html'),
 ('Study 66', 'study-66-matthew-28-18-20.html'),
 ('the Parables page', 'parables.html'),
]
def esc(t):
    t = html.escape(t, quote=False)
    for k, v in LINKS:
        t = t.replace(k, '<a href="%s">%s</a>' % (v, k))
    return t

CSS = '''<style>
.hg-hero{background:linear-gradient(135deg,#f8f5ec,#e3ece2);padding:56px 0 40px}.hg-hero h1{font-size:clamp(2.2rem,5vw,3.6rem);color:#143823;margin:8px 0 8px;line-height:1.08}.hg-hero .st{font:700 1.15rem Arial,sans-serif;color:#1b3350;margin:0 0 16px}.hg-hero p{max-width:800px;font-size:1.1rem;line-height:1.6;margin:0}
.hg-pill{font:700 .78rem Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#176b3a}
.hg-jump{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0 0;padding:0;list-style:none}.hg-jump a{display:inline-block;padding:8px 14px;background:#fff;border:1px solid #cbd5cc;border-radius:999px;font:700 .8rem Arial,sans-serif;letter-spacing:.04em;color:#143823;text-decoration:none}.hg-jump a:hover,.hg-jump a:focus{border-color:#b8871c;color:#7a5410}
.hg{padding:48px 0}.hg.alt{background:#f6f7f2}.hg h2{color:#143823;margin:0 0 12px}.hg .sub{max-width:800px;line-height:1.6;margin:0 0 20px}.hg p{line-height:1.6}
.hg-map{max-width:820px;margin:20px 0 0;background:#eef2f6;border:1px solid #c6d2de;border-left:6px solid #1b3350;padding:18px 22px;font-size:1.08rem;line-height:1.55;color:#1b3350;font-weight:700}
.hg-principle{margin:0 0 6px;font:700 clamp(1.5rem,3.4vw,2.2rem)/1.2 Georgia,serif;color:#143823}
.hg-chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 18px;padding:0;list-style:none}.hg-chips li{background:#fff;border:1px solid #d8d1bf;border-top:3px solid #b8871c;padding:7px 12px;font:700 .8rem Arial,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:#143823}
.hg-pd{max-width:820px;background:#fbf5e4;border:1px solid #e3d6ae;border-left:6px solid #b8871c;padding:16px 20px;line-height:1.55;font-weight:700;color:#143823}
.hg-steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none;counter-reset:st}.hg-steps li{counter-increment:st;background:#fff;border:1px solid #d8d1bf;border-top:4px solid #176b3a;padding:16px;line-height:1.45}.hg-steps li:before{content:counter(st);display:inline-block;width:24px;height:24px;border-radius:50%;background:#176b3a;color:#fff;text-align:center;font:700 .85rem/24px Arial,sans-serif;margin-bottom:8px}
.hg-bar{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px;margin:0 0 16px}.hg-bar button{cursor:pointer;border:1px solid #143823;background:#fff;color:#143823;padding:9px 16px;font:700 .8rem Arial,sans-serif;letter-spacing:.05em;text-transform:uppercase}.hg-bar button:hover,.hg-bar button:focus{background:#143823;color:#fff}
.hg-key{display:flex;flex-wrap:wrap;gap:8px 22px;margin:0 0 18px;padding:12px 16px;background:#fff;border:1px solid #d8d1bf;font-size:.9rem;line-height:1.45}.hg-key span{display:inline-flex;align-items:baseline;gap:6px}
.hg-flag,.hg-note{display:inline-block;font:700 .7rem Arial,sans-serif;letter-spacing:.07em;text-transform:uppercase;padding:2px 7px;border-radius:2px;white-space:nowrap}.hg-flag{background:#fbf5e4;color:#7a5410;border:1px solid #d9b865}.hg-note{background:#eef2f6;color:#1b3350;border:1px solid #c6d2de}
.hg-sec{background:#fff;border:1px solid #d8d1bf;border-left:5px solid #b8871c;margin:0 0 12px}.hg-sec summary{cursor:pointer;padding:15px 18px;font:700 1.02rem Arial,sans-serif;color:#143823;list-style-position:inside}.hg-sec summary small{font:400 .85rem Arial,sans-serif;color:#5a6a5e;margin-left:8px}.hg-sec .in{padding:0 14px 18px}.hg-sec .d{max-width:820px;margin:2px 4px 14px;line-height:1.55;color:#3d4a40}.hg-sec .d a{color:#143823}
.hg-table{width:100%;border-collapse:collapse;background:#fff;border:1px solid #d8d1bf;table-layout:fixed}.hg-table th,.hg-table td{padding:11px 12px;border:1px solid #d8d1bf;text-align:left;vertical-align:top;line-height:1.45;font-size:.93rem;overflow-wrap:anywhere}.hg-table thead th{background:#3b6e91;color:#fff;font:700 .78rem Arial,sans-serif;letter-spacing:.06em;text-transform:uppercase}.hg-table th.ev{background:#f6f7f2;color:#143823;font-size:.93rem;width:24%}.hg-table thead th.ev{background:#3b6e91;color:#fff;font:700 .78rem Arial,sans-serif}
.hg-table td.ref{font-weight:700;color:#143823}.hg-table td.none{background:#fafaf7;color:#8a948c}.hg-table .nr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.hg-table tr.nt td{background:#fbfbf8;font-size:.88rem;color:#3d4a40;line-height:1.5}.hg-table tr.nt.q td{background:#fdf9ec}.hg-table tr.nt td a{color:#143823}
.hg-rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin:18px 0 0;padding:0;list-style:none}.hg-rel a{display:block;background:#fff;border:1px solid #d8d1bf;border-left:4px solid #b8871c;padding:14px 16px;text-decoration:none;color:#143823;font:700 .98rem Arial,sans-serif;line-height:1.35}.hg-rel a span{display:block;font:400 .85rem Arial,sans-serif;color:#5a6a5e;margin-top:3px}.hg-rel a:hover,.hg-rel a:focus{background:#faf6e8}
.hg-q{columns:2;column-gap:28px;max-width:960px;margin:0;padding:0 0 0 22px;line-height:1.5}.hg-q li{break-inside:avoid;margin:0 0 9px}
.hg-ask{font:700 clamp(1.15rem,2.4vw,1.5rem)/1.35 Georgia,serif;color:#143823;max-width:840px;margin:0 0 14px}
.hg-sec,.hg-table tr.ent,.hg [id]{scroll-margin-top:170px}
.hg a:focus-visible,.hg-sec summary:focus-visible,.hg-bar button:focus-visible{outline:3px solid #1b3350;outline-offset:2px}
@media(max-width:960px){.hg-steps{grid-template-columns:repeat(2,minmax(0,1fr))}.hg-q{columns:1}}
@media(max-width:760px){.hg-sec,.hg-table tr.ent,.hg [id]{scroll-margin-top:130px}.hg{padding:36px 0}.hg-steps{grid-template-columns:1fr}
.hg-table,.hg-table tbody,.hg-table tr,.hg-table th,.hg-table td{display:block;width:auto}.hg-table{border:0;background:none}.hg-table thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.hg-table tr.ent{border:1px solid #d8d1bf;border-left:4px solid #3b6e91;background:#fff;margin:0 0 4px}.hg-table tr.ent+tr.nt{margin:-4px 0 12px}.hg-table tr.ent:not(:has(+tr.nt)){margin-bottom:12px}
.hg-table th.ev{width:auto;border:0;border-bottom:1px solid #d8d1bf;font-size:1rem;padding:12px 14px}.hg-table td{border:0;border-bottom:1px solid #eceae0;padding:9px 14px}.hg-table td:last-child{border-bottom:0}
.hg-table td:before{content:attr(data-l);display:block;font:700 .72rem Arial,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:#3b6e91;margin-bottom:3px}.hg-table td.none{background:#fff}.hg-table td.none .dash{display:none}.hg-table td.none .nr{position:static;width:auto;height:auto;clip:auto;font-style:italic;font-size:.88rem}
.hg-table tr.nt{border:1px solid #d8d1bf;border-top:0;border-left:4px solid #3b6e91;margin:0 0 12px}.hg-table tr.nt td{padding:10px 14px}.hg-table tr.nt td:before{content:none}
.hg-sec .in{padding:0 8px 14px}.hg-sec summary{padding:14px}}
</style>'''

def cell(label, ref):
    if not ref:
        return '<td class="none" data-l="%s"><span class="dash" aria-hidden="true">—</span><span class="nr">Not recorded</span></td>' % label
    return '<td class="ref" data-l="%s">%s</td>' % (label, html.escape(ref, quote=False))

def section(num, title, key, desc, rows):
    out = []
    n = len(rows)
    out.append('<details class="hg-sec" id="%s"><summary>%s. %s<small>%d entries</small></summary><div class="in"><p class="d">%s</p>' % (key, num, html.escape(title), n, esc(desc)))
    out.append('<table class="hg-table"><caption class="nr">%s: Matthew, Mark, Luke and John compared</caption><thead><tr><th class="ev" scope="col">Event or teaching</th><th scope="col">Matthew</th><th scope="col">Mark</th><th scope="col">Luke</th><th scope="col">John</th></tr></thead><tbody>' % html.escape(title))
    for i, (t, m, mk, l, j, kind, note) in enumerate(rows, 1):
        eid = '%s-%02d' % (key, i)
        out.append('<tr class="ent" id="%s"><th class="ev" scope="row">%s</th>%s%s%s%s</tr>' % (eid, html.escape(t), cell('Matthew', m), cell('Mark', mk), cell('Luke', l), cell('John', j)))
        if note:
            tag = '<span class="hg-flag">&#9873; Comparison Note</span>' if kind == 'q' else '<span class="hg-note">Note</span>'
            out.append('<tr class="nt %s"><td colspan="5">%s %s</td></tr>' % (kind, tag, esc(note)))
    out.append('</tbody></table></div></details>')
    return ''.join(out)

jump = ''.join('<li><a href="#%s">%s. %s</a></li>' % (k, n, html.escape(t)) for n, t, k, d, r in SECTIONS)
sections = ''.join(section(*s) for s in SECTIONS)
total = sum(len(s[4]) for s in SECTIONS)
flags = sum(1 for s in SECTIONS for r in s[4] if r[5] == 'q')

MAIN = '''<main>
<section class="hg-hero"><div class="wrap"><div class="hg-pill">Free · Study Resource</div><h1>Harmony of the Gospels</h1><p class="st">A Side-by-Side Guide to Matthew, Mark, Luke, and John</p><p>Find where the four Gospels record the same event or teaching, where they overlap, and where one Gospel preserves what another does not. Open the passages, compare them, and observe before you interpret.</p>
<ul class="hg-jump"><li><a href="#what-is">What it is</a></li><li><a href="#how-to-use">How to use it</a></li><li><a href="#harmony">The harmony</a></li><li><a href="#observe">Observe before you interpret</a></li><li><a href="#revelation">Progressive revelation</a></li><li><a href="#next">Where to go next</a></li></ul></div></section>

<section class="hg" id="what-is"><div class="wrap"><h2>What Is a Harmony of the Gospels?</h2>
<p class="sub">A Gospel harmony organizes corresponding events, teachings and episodes from Matthew, Mark, Luke and John so that readers can find and compare the accounts. Its purpose is comparison, not replacement.</p>
<p class="hg-map">A harmony is a map for studying the Gospel accounts. It is not a substitute for the Gospel accounts themselves.</p>
<p class="sub" style="margin-top:18px">The four Gospel accounts remain the authority. The headings, groupings and section order on this page are study aids. They are not Scripture and should not be read as inspired.</p>
<h2 style="margin-top:38px">Harmony preserves distinction. It does not erase it.</h2>
<p class="hg-principle">Observe the differences before drawing conclusions.</p>
<ul class="hg-chips"><li>Wording</li><li>Audience</li><li>Setting</li><li>Emphasis</li><li>Details included</li><li>Details omitted</li><li>Sequence</li><li>Purpose</li></ul>
<p class="hg-pd">Parallel does not necessarily mean identical, and difference does not necessarily mean contradiction.</p>
<p class="sub" style="margin-top:18px">Similar events are not combined merely because their wording or subject resembles one another. Where an identification or sequence is genuinely uncertain, the harmony marks it with a Comparison Note rather than presenting a reconstruction as settled. Entries are arranged by topic and the general course of the ministry; the order inside a section is a convenience, not a claim about chronology.</p></div></section>

<section class="hg alt" id="how-to-use"><div class="wrap"><h2>How to Use This Resource</h2><p class="sub">Observation comes before interpretation. Use the harmony to locate passages, then read the passages themselves.</p>
<ol class="hg-steps"><li>Locate an event or teaching.</li><li>Examine which Gospel accounts record it.</li><li>Open and read each passage in its context.</li><li>Compare the details.</li><li>Identify the speaker and the audience.</li><li>Observe the historical and prophetic setting.</li><li>Note similarities without erasing differences.</li><li>Draw theological conclusions only after observation and contextual interpretation.</li></ol></div></section>

<section class="hg" id="harmony"><div class="wrap"><h2>The Harmony</h2><p class="sub">%d entries in 20 sections. Open a section to compare the accounts. A reference appears under each Gospel that records the event or teaching; where a Gospel does not record it, the cell says so.</p>
<div class="hg-bar"><button type="button" id="hg-open">Expand all sections</button><button type="button" id="hg-close">Collapse all sections</button></div>
<div class="hg-key"><span><span class="hg-note">Note</span> what the text itself shows</span><span><span class="hg-flag">&#9873; Comparison Note</span> apparently parallel or related passages where the harmony does not silently settle a question of identification, sequence, chronology or wording; the note names the issue (%d marked)</span></div>
<ul class="hg-jump" style="margin:0 0 22px">%s</ul>
%s</div></section>

<section class="hg alt" id="observe"><div class="wrap"><h2>Observe Before You Interpret</h2><p class="sub">Bring these questions to each passage. They guide close reading; they do not decide the answer in advance.</p>
<ul class="hg-q"><li>Who is speaking?</li><li>Who is being addressed?</li><li>What is happening historically?</li><li>Where does the event occur?</li><li>What has already been revealed at this point?</li><li>What has not yet been revealed?</li><li>Is Israel specifically in view?</li><li>Are the Twelve specifically in view?</li><li>Is the kingdom specifically in view?</li><li>Is a covenant or prophetic expectation relevant to the passage?</li><li>What terminology does the passage itself use?</li><li>What details does one Gospel supply that another does not?</li><li>Does a similar account necessarily describe the same occurrence?</li><li>Is a later revelation being read backward into an earlier setting?</li></ul>
<p class="sub" style="margin-top:20px">Keep observation and inference apart. What a passage states is one thing; what a reader concludes from it is another, and the second should be tested against the rest of Scripture.</p></div></section>

<section class="hg" id="revelation"><div class="wrap"><h2>Progressive Revelation</h2>
<p class="sub">Scripture was given over time. A speaker or listener during the Lord's earthly ministry should not be assumed to hold knowledge that Scripture shows was disclosed later.</p>
<p class="hg-pd">Interpret a statement within the revelation and context in which it was given before importing later revelation into it.</p>
<p class="sub" style="margin-top:18px">This is a principle of reading, and it applies to every passage in the harmony. Whether and how the distinctions found in the Gospels continue into Acts and the epistles is a question for the text of those books.</p></div></section>

<section class="hg alt" id="approach"><div class="wrap"><h2>How Zay-Marie Press Reads These Passages</h2>
<p class="sub">Zay-Marie Press approaches Scripture by its grammar, history, and context and recognizes the distinctions of audience, program, and revelation that Scripture itself makes. This page is built to be useful whether or not you share that conclusion. Readers from every tradition are invited to open the passages, compare them, and test each conclusion against Scripture. The page does not argue a system; it helps you observe the text.</p></div></section>

<section class="hg" id="next"><div class="wrap"><h2>Where to Go Next</h2>
<p class="hg-ask">If distinctions of audience, context, revelation and divine purpose matter within the four Gospels, should those distinctions stop mattering when we enter the book of Acts and the Pauline epistles?</p>
<p class="sub">That is an invitation to further study, not a conclusion this page has proved. These free resources and studies take the question up.</p>
<ul class="hg-rel">
<li><a href="rightly-dividing-the-word.html">Rightly Dividing the Word<span>The principle of right division, introduced.</span></a></li>
<li><a href="start-here.html">Start Here: Prophecy and Mystery<span>Where to begin with the distinction.</span></a></li>
<li><a href="commentary-prophecy-mystery-01-israel-and-the-body.html">Israel and the Body | Prophecy &amp; Mystery Commentary Series<span>Whose passage is this?</span></a></li>
<li><a href="study-18-peter-and-paul-distinct-apostolic-commissions.html">Peter and Paul: Distinct Apostolic Commissions - Study 18<span>Audiences, commissions and authority compared.</span></a></li>
<li><a href="study-11-the-beginning-of-the-body-of-christ.html">The Beginning of the Body of Christ — Study 11<span>What evidence a timing claim requires.</span></a></li>
<li><a href="study-14-acts-9-and-the-beginning-of-mystery.html">Acts 9 and the Beginning of Mystery — Study 14<span>The Acts 9 narrative in its own setting.</span></a></li>
<li><a href="acts-overlap-visual-guide.html">The Acts Overlap Model — Visual Guide<span>The Acts transition at a glance.</span></a></li>
<li><a href="commentary-gospel-03-the-olivet-discourse.html">The Olivet Discourse | Gospel Commentary Series<span>Section XIV in depth.</span></a></li>
<li><a href="parables.html">Parables Digital Studies<span>Section X in depth.</span></a></li>
<li><a href="synoptic-gospels.html">The Synoptic Gospels<span>How Matthew, Mark and Luke relate.</span></a></li>
<li><a href="jesus-ministry-map.html">The Lord’s Ministry Route Map<span>Where the ministry took place.</span></a></li>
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
</main>''' % (total, flags, jump, sections)

out = head + CSS + '</head><body>'
hs = src.index('<header'); me = src.index('<main')
out += src[hs:me] + MAIN + tail
open('harmony-of-the-gospels.html', 'w', encoding='utf-8').write(out)
print('entries', total, 'comparison notes', flags, 'bytes', len(out))
