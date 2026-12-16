"""Generates cults-and-world-religions.html from data.json. Run from the repo root:
  python3 -I build-tools/cults-world-religions/gen.py
Edit the page here (or the data in data.json via extract.py) and regenerate; never edit the generated HTML."""
import json,html
D='build-tools/cults-world-religions/'
data=json.load(open(D+'data.json'))
DATA=json.dumps(data,ensure_ascii=False).replace('</','<\\/')
TITLE='Cults, World Religions & U.S. Denominations: 42 Groups Compared with Biblical Christianity | Zay-Marie Press'
DESC='An interactive side-by-side chart comparing 42 groups (cults, world religions and the 10 major U.S. Christian denominational families) with Biblical Christianity on founder, writings, God, Jesus, the Holy Spirit, salvation, death and practice.'
URL='https://zaymariepress.com/cults-and-world-religions.html'
LD=json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"Cults, World Religions & U.S. Denominations","description":DESC,"url":URL,"isPartOf":{"@type":"WebSite","name":"Zay-Marie Press","url":"https://zaymariepress.com/"},"publisher":{"@type":"Organization","name":"Zay-Marie Press"},"isAccessibleForFree":True,"inLanguage":"en"},ensure_ascii=False)
CSS=r'''
:root{--navy:#0b1628;--panel:#14223a;--gold:#d4af37;--blue:#5aa2ff;--green:#6cc08b;--white:#f7f7f2;--muted:#c4cad4;--line:#32435f}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:radial-gradient(circle at 50% 0,#12213a 0,var(--navy) 55%);color:var(--muted);font:17px/1.55 Arial,sans-serif}
a{color:inherit}.wrap{width:min(1180px,94%);margin:auto}
.top{position:sticky;top:0;z-index:20;background:#081120;border-bottom:1px solid #1d2a40}
.nav{display:flex;justify-content:space-between;align-items:center;min-height:62px;gap:12px}
.brand{font:700 20px Georgia,serif;color:var(--gold);text-decoration:none}
.navlinks{display:flex;gap:24px;font-weight:700;font-size:14px}.navlinks a{text-decoration:none}
.backbtn{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--gold);color:var(--gold);padding:7px 13px;border-radius:5px;font-weight:800;font-size:13px;text-decoration:none;white-space:nowrap}.backbtn:hover,.backbtn:focus-visible{background:var(--gold);color:#091426}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid #fff;outline-offset:2px}
.hero{text-align:center;padding:70px 0 30px}
.eyebrow{color:var(--gold);font-weight:700;letter-spacing:.28em;font-size:13px}
.hero h1{font:700 clamp(38px,6vw,64px)/1.05 Georgia,serif;color:var(--gold);margin:18px 0 8px}
.hero h2{font:italic 21px Georgia,serif;color:var(--white);font-weight:400;margin:0}
.intro{max-width:860px;margin:30px auto 0}
.actions{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:26px}
.btn{border:1px solid var(--gold);background:var(--gold);color:#091426;padding:12px 18px;border-radius:5px;font-weight:800;text-decoration:none;cursor:pointer;font-size:14px;min-height:44px;display:inline-flex;align-items:center}
.btn.alt{background:transparent;color:var(--white)}
section{padding:36px 0}
.section-title{text-align:center;font:700 32px Georgia,serif;color:var(--white);margin:0 0 8px}
.section-sub{text-align:center;color:#aab4c4;margin:0 auto 24px;max-width:820px}
.filterbar{background:#081120;padding:14px 0 6px;margin-bottom:4px}
.tabs{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-bottom:12px}
.tab{border:1px solid var(--line);background:var(--panel);color:var(--muted);padding:10px 14px;border-radius:999px;font-weight:700;font-size:13px;cursor:pointer;display:flex;align-items:center;gap:8px;min-height:44px;font-family:inherit}
.tab .sw{width:12px;height:12px;border-radius:50%;display:inline-block}
.tab[aria-pressed="true"],.tab[aria-selected="true"]{background:#223352;color:var(--white);border-color:var(--gold)}
.layers{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-bottom:10px;font-size:14px;align-items:center}
.layers label{display:flex;align-items:center;gap:8px;background:var(--panel);border:1px solid var(--line);padding:8px 12px;border-radius:6px;cursor:pointer;min-height:44px}
.layers input[type=search]{background:#0f1c33;color:var(--white);border:1px solid var(--line);border-radius:6px;padding:10px 12px;font-size:15px;min-height:44px;width:min(320px,100%)}
.layers button.lnk{background:transparent;border:1px solid var(--line);color:var(--white);border-radius:6px;padding:8px 12px;font-weight:700;cursor:pointer;min-height:44px;font-family:inherit}
.modes{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:6px 0 18px}
.picker{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px;margin:0 0 8px}
.cmp td{min-width:0}.gbtn{display:flex;align-items:center;gap:10px;text-align:left;background:var(--panel);border:1px solid var(--line);color:var(--muted);border-radius:8px;padding:9px 12px;cursor:pointer;font:700 14px Arial,sans-serif;min-height:44px}
.gbtn .n{flex:none;width:24px;height:24px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font:800 11px Arial,sans-serif;color:#0b1628}
.gbtn:hover{background:#1b2b47}.gbtn[aria-pressed="true"]{background:#223352;color:var(--white);border-color:var(--gold)}
.gbtn[hidden]{display:none}
#cmpwrap{scroll-margin-top:150px}.tray{position:sticky;top:62px;z-index:12;display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;background:#0d1a30;border:1px solid var(--line);border-radius:10px;padding:10px 12px;margin:0 0 16px}.tray[hidden]{display:none}.tray .tl{font-weight:800;color:var(--white);font-size:14px}.tchip{background:#223352;color:var(--white);border:1px solid var(--gold);border-radius:999px;padding:8px 12px;font:700 13px Arial,sans-serif;cursor:pointer;min-height:44px}.tchip b{color:var(--gold);margin-left:4px}.tgo{padding:9px 14px}
.bld{background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:12px;padding:6px 18px}.bld summary{cursor:pointer;padding:12px 0;list-style:none;display:block;min-height:44px}.bld summary::-webkit-details-marker{display:none}.bls{display:block;font:700 26px Georgia,serif;color:var(--white)}.bls::after{content:' \25BE';color:var(--gold)}.bld[open] .bls::after{content:' \25B4'}.blh{display:block;color:#aab4c4;font-size:14px;margin-top:4px}.bld .section-sub{margin-top:8px}
.hintline{text-align:center;color:var(--white);font-weight:700;font-size:14px;margin:0 0 8px}.quick{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;align-items:center;margin:0 0 14px}.quick .ql{font-weight:800;color:var(--white);font-size:14px}.qbtn{background:transparent;border:1px dashed var(--gold);color:var(--gold);border-radius:999px;padding:8px 13px;font:700 13px Arial,sans-serif;cursor:pointer;min-height:44px}.qbtn:hover{background:#223352}.legend{display:flex;gap:16px;justify-content:center;flex-wrap:wrap;font-size:14px;color:#b8c2d0;margin:0 0 10px}.legend i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:baseline}.jump{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:0 0 12px;font-size:13px}.jump a{color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:8px 11px;text-decoration:none;min-height:36px;display:inline-flex;align-items:center}.jump a:hover{border-color:var(--gold);color:var(--white)}.jump .jl{border:0;color:var(--white);font-weight:800}
.famnote{max-width:820px;margin:0 auto 12px;text-align:center;color:#d6dbe4;font-size:14px;background:#0f1c33;border:1px solid var(--line);border-radius:8px;padding:8px 14px}.famnote[hidden]{display:none}.copied{color:var(--green);font-size:14px;font-weight:700;min-width:5em}.pmore{display:none;margin:0 auto 10px;border:1px solid var(--line);background:transparent;color:var(--white);border-radius:6px;padding:8px 14px;font:700 14px Arial,sans-serif;cursor:pointer;min-height:44px}.pickhint{text-align:center;color:#aab4c4;font-size:14px;margin:6px 0 16px;min-height:1.5em}
.cmp{width:100%;border-collapse:separate;border-spacing:0;background:var(--panel);border-radius:12px;font-size:15px}.cmp thead th{position:sticky;top:128px;z-index:5}.cmp thead th.bl{border-right:3px solid var(--gold)}.cmp td.bl{border-right:3px solid var(--gold)}.cmp thead th .tag{display:block;font:800 10px Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#d9c26a;margin-bottom:3px}.cmp tbody tr{scroll-margin-top:250px}
.cmp th,.cmp td{text-align:left;padding:12px 14px;border-bottom:1px solid var(--line);vertical-align:top}
.cmp thead th{background:#1b2b47;color:var(--white);font:700 16px Georgia,serif;vertical-align:bottom}
.cmp thead th small{display:block;font:400 13px Arial,sans-serif;color:#b8c2d0;margin-top:3px}
.cmp thead th.bl{background:#3a3422;color:var(--gold)}.cmp td.bl{background:rgba(212,175,55,.06)}
.cmp tbody th{font-weight:800;color:var(--white);width:16%;background:#101d33}
.cmp td{width:auto}
.gq{border-left:4px solid var(--line);padding-left:10px}
.qlist{display:grid;gap:10px}
.qcard{background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--line);border-radius:10px;padding:14px 16px}
.qcard h3{font:700 18px Georgia,serif;color:var(--white);margin:0 0 2px;display:flex;gap:10px;align-items:center}
.qcard .org{font-size:13px;color:#b8c2d0;margin:0 0 8px}
.qcard p{margin:0;font-size:15px}
.qcard.base{border-left-color:var(--gold);background:#1b2b47}.qcard.base h3{color:var(--gold)}
.qcard mark{background:#5b4514;color:#fff;padding:0 2px;border-radius:2px}
.count{text-align:center;color:#aab4c4;font-size:14px;margin:0 0 12px}
.note{background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--green);border-radius:12px;padding:24px 26px}
.note h3{font:700 22px Georgia,serif;color:var(--white);margin:0 0 8px}.note ul{margin:8px 0 0}.note li{margin:6px 0}
.blt{width:100%;border-collapse:collapse;background:var(--panel);border-radius:12px;overflow:hidden;font-size:15px}
.blt th,.blt td{text-align:left;padding:11px 14px;border-bottom:1px solid var(--line);vertical-align:top}
.blt th{width:22%;color:var(--white);font-weight:800;background:#101d33}
.studies{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
.studies a{display:block;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:14px 16px;text-decoration:none;min-height:44px}
.studies a b{display:block;color:var(--white);font:700 16px Georgia,serif;margin-bottom:4px}
.studies a span{font-size:14px;color:#aab4c4}
.footer{text-align:center;border-top:1px solid #1d2a40;padding:32px;color:#9aa6b8}.footer strong{color:var(--gold)}
.btt-float{position:fixed;right:18px;bottom:18px;z-index:40;width:46px;height:46px;border-radius:50%;border:1px solid #d4af37;background:rgba(8,17,32,.92);color:#d4af37;font:700 1.2rem/1 Arial,sans-serif;box-shadow:0 6px 18px rgba(0,0,0,.35);cursor:pointer;opacity:0;visibility:hidden;transition:opacity .2s,visibility .2s}.btt-float.show{opacity:1;visibility:visible}
@media(max-width:480px){.btt-float{width:38px;height:38px;right:12px;bottom:12px;opacity:.0}.btt-float.show{opacity:.75}}
@media(max-width:760px){.pmore:not([hidden]){display:block}.picker{grid-template-columns:1fr 1fr;gap:6px}.gbtn{font-size:12.5px;padding:7px 8px;gap:7px}.gbtn .n{width:22px;height:22px}.tab{padding:8px 12px;min-height:44px}.navlinks{display:none}.hero{padding-top:44px}.filterbar{position:static}
 .cmp,.cmp tbody,.cmp tr,.cmp td,.cmp th{display:block;width:100%}.cmp thead{display:none}.cmp{background:transparent;border-radius:0}
 .cmp tr{background:var(--panel);border:1px solid var(--line);border-radius:10px;margin:0 0 12px;overflow:hidden}
 .cmp tbody th{width:100%;background:#1b2b47;font:700 17px Georgia,serif}
 .cmp td{border-bottom:1px solid var(--line)}.cmp td:last-child{border-bottom:0}
 .cmp td::before{content:attr(data-l);display:block;font:800 12px Arial,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--gold);margin-bottom:4px}
 .blt,.blt tbody,.blt tr,.blt td,.blt th{display:block;width:100%}.blt tr{border-bottom:1px solid var(--line)}.blt th{background:#1b2b47}.blt td,.blt th{border-bottom:0}}
@media print{.tray{display:none!important}
 .top,.actions,.filterbar,.famnote,.pmore,.no-print,.studies-sec,.btt-float,.picker,.pickhint,.modes{display:none!important}
 body{background:#fff;color:#222;font-size:9.5pt;line-height:1.4}.hero{padding:0 0 8px}.hero h1,.eyebrow{color:#8a620f!important}.hero h1{font-size:26pt}.hero h2,.section-title{color:#111!important}
 section{padding:8px 0}.cmp,.blt,.note,.qcard{background:#fff!important;color:#222!important;border-color:#aaa}
 .cmp thead th,.cmp tbody th,.blt th{background:#eee!important;color:#222!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}.cmp td.bl{background:#faf5e6!important}
 .cmp th,.cmp td,.blt th,.blt td{padding:4px 7px;font-size:8.6pt}.qcard h3,.qcard.base h3{color:#111!important}.footer{color:#555;padding:8px;font-size:8.5pt}@page{margin:.45in}}
'''
BODY=r'''
<header class="top"><div class="wrap nav"><a class="brand" href="resources.html">Zay-Marie Press</a>
<nav class="navlinks"><a href="#baseline">Baseline</a><a href="#compare">Compare</a><a href="#about">About the Chart</a><a href="#studies">Go Deeper</a></nav>
<a class="backbtn" href="resources.html">&larr; Back to Resources</a></div></header>
<main>
<div class="wrap hero"><div class="eyebrow">ZAY-MARIE PRESS · RESOURCES</div>
<h1>Cults, World Religions &amp; U.S. Denominations</h1>
<h2>An Interactive Chart of 42 Groups Compared with Biblical Christianity</h2>
<p class="intro">Choose up to four groups and see each one set beside Biblical Christianity on eight questions, from who founded it to how a person is saved and what happens after death. Or pick one question and read every group’s answer in turn. The standard is the Bible alone, rightly divided (2 Timothy 2:15; Acts 17:11).</p>
<div class="actions"><a class="btn" href="#compare">Explore the Chart</a><a class="btn alt" id="pdfbtn" href="pdf-viewer.html?f=assets/christianity-cults-and-world-religions-chart.pdf" target="_blank" rel="noopener" onclick="if(window.open(this.href,'_blank')){return false}">Download Cults &amp; Religions PDF (32 Groups)</a><a class="btn alt" id="pdfbtn2" href="pdf-viewer.html?f=assets/us-christian-denominations-chart.pdf" target="_blank" rel="noopener" onclick="if(window.open(this.href,'_blank')){return false}">Download U.S. Denominations PDF (10 Families)</a><a class="btn alt" id="pdfbtn3" href="pdf-viewer.html?f=assets/cults-world-religions-and-us-denominations-chart.pdf" target="_blank" rel="noopener" onclick="if(window.open(this.href,'_blank')){return false}">Download Complete Chart PDF (All 42 Groups)</a></div></div>

<section id="baseline"><div class="wrap"><details class="bld"><summary><span class="bls">The Biblical Baseline · 2 Tim. 2:15</span><span class="blh">The standard every group is measured against. Tap to read it in full; it also appears beside every comparison.</span></summary>
<p class="section-sub" id="bltag"></p><div id="bltable"></div></details></div></section>

<section id="compare"><div class="wrap"><h2 class="section-title">Compare the Groups</h2>
<p class="section-sub">Forty-two groups in four families. Choose a family to narrow the list, then choose the groups to compare.</p>
<div class="filterbar no-print"><div class="tabs" id="fam" role="group" aria-label="Filter by family">
<button class="tab" type="button" data-f="all" aria-pressed="true">All</button>
<button class="tab" type="button" data-f="c" aria-pressed="false"><span class="sw" style="background:#d4af37"></span>Christian-professing movements</button>
<button class="tab" type="button" data-f="w" aria-pressed="false"><span class="sw" style="background:#5aa2ff"></span>World religions</button>
<button class="tab" type="button" data-f="o" aria-pressed="false"><span class="sw" style="background:#6cc08b"></span>Non-Christian cults &amp; movements</button>
<button class="tab" type="button" data-f="d" aria-pressed="false"><span class="sw" style="background:#e08a5a"></span>U.S. Christian Denominations</button></div>
<p class="famnote" id="famnote" role="status" aria-live="polite" hidden></p><div class="layers"><label><input type="checkbox" id="showbase" checked/> Show Biblical Christianity beside each group</label><input type="search" id="q" placeholder="Search the chart (a group, a word)" aria-label="Search the chart"/><button class="lnk" type="button" id="clear">Clear selection</button><button class="lnk" type="button" id="copylink">Copy link to this comparison</button><span class="copied" id="copied" role="status" aria-live="polite"></span></div></div>
<div class="modes" role="tablist" aria-label="View"><button class="tab" role="tab" type="button" id="m1" data-m="cmp" aria-selected="true">Compare side by side</button><button class="tab" role="tab" type="button" id="m2" data-m="q" aria-selected="false">One question, every group</button></div>
<div id="v1"><div class="quick" id="quick"><span class="ql">Quick compares:</span></div><div class="legend" aria-hidden="true"><span><i style="background:#d4af37"></i>Christian-professing movement</span><span><i style="background:#5aa2ff"></i>World religion</span><span><i style="background:#6cc08b"></i>Non-Christian cult or movement</span><span><i style="background:#e08a5a"></i>U.S. Christian denomination</span></div><p class="hintline">Or tap groups below to add them to the comparison.</p><div class="picker" id="picker"></div><button class="lnk pmore" type="button" id="pmore" hidden aria-expanded="false"></button><p class="pickhint" id="pickhint" role="status" aria-live="polite"></p><div class="tray" id="tray" aria-label="Groups chosen for comparison"></div><div id="cmpwrap"></div></div>
<div id="v2" hidden><div class="tabs" id="qtabs" role="group" aria-label="Question"></div><p class="count" id="qcount" role="status" aria-live="polite"></p><div class="qlist" id="qlist"></div></div>
</div></section>

<section id="about"><div class="wrap"><div class="note"><h3>About This Chart</h3>
<ul><li>The chart compares 42 groups with Biblical Christianity across eight questions: world religions (4), non-Christian cults and movements (15), Christian-professing movements (13) and the 10 major U.S. Christian denominational families.</li>
<li>The baseline is the Bible alone, rightly divided, in the King James Version. Scripture is cited by reference.</li>
<li>Each group is described as its own founders, writings and teachers describe it. Followers of the same group vary, so the chart states each group’s main teaching, not every individual’s belief.</li>
<li>Groups are placed in four families to make the list easier to scan: Christian-professing movements, world religions, non-Christian cults and movements, and U.S. Christian denominations. The family is a finding aid, not a verdict. The denominational entries also carry a note, marked “Right-Division Contrast,” stating how each family’s teaching differs from the distinction between Israel’s Prophecy Program and Paul’s Mystery Program.</li>
<li>Three PDFs are offered: the Cults &amp; Religions chart holds the 32 groups outside the denominational families, one to a page beside the Biblical baseline; the U.S. Denominations chart is a separate comparison of the 10 denominational families; and the Complete chart holds all 42 groups.</li></ul></div></div></section>

<section id="studies" class="studies-sec"><div class="wrap"><h2 class="section-title">Go Deeper</h2><p class="section-sub">Studies and resources that take up the questions this chart raises.</p>
<div class="studies">
<a href="who-do-you-say-that-i-am.html"><b>Who Do You Say That I Am?</b><span>A free monograph arguing from John, the Synoptic Gospels, Hebrews and the prophets that Jesus Christ is God.</span></a>
<a href="commentary-pauline-03-the-person-of-christ-in-paul.html"><b>The Person of Christ in Paul</b><span>A commentary volume arguing from Paul’s letters that Christ is God and became man, for the groups that deny His deity.</span></a>
<a href="study-54-justification.html"><b>Study 54: Justification</b><span>What Scripture says about being declared righteous before God, the question behind the “How to Be Saved” row.</span></a>
<a href="study-79-the-realms-of-the-dead.html"><b>Study 79: The Realms of the Dead</b><span>The words Scripture uses for the unseen world, read where each stands, behind the “What Happens After Death?” row.</span></a>
<a href="commentary-end-of-the-lost.html"><b>The End of the Lost</b><span>A commentary volume on destruction, eternal punishment and annihilationism, for groups that teach soul sleep or annihilation.</span></a>
<a href="study-42-one-baptism.html"><b>Study 42: One Baptism</b><span>The baptism passages, read one at a time in their own settings, for the groups that make baptism part of salvation.</span></a>
<a href="study-78-the-sabbath-and-its-meanings.html"><b>Study 78: The Sabbath and Its Meanings</b><span>The Sabbath passages read for sign, rest and day, a point for Adventists and Hebrew Roots.</span></a>
<a href="study-59-the-laws-jurisdiction-and-the-body-of-christ.html"><b>Study 59: The Law’s Jurisdiction and the Body of Christ</b><span>Who the Law was given to and what Scripture says about its reach, a point for Hebrew Roots.</span></a>
<a href="study-60-the-churches-named-in-scripture.html"><b>Study 60: The Churches Named in Scripture</b><span>Which church each passage names, and where Paul teaches the one Body, for sorting out what “the church” means across denominations.</span></a>
<a href="commentary-pauline-04-the-assembly-in-order.html"><b>The Assembly in Order</b><span>A commentary volume on Paul’s instructions for how the gathered Body is ordered: gifts, offices, order in the meeting, men and women, discipline.</span></a>
<a href="how-jesus-rightly-divided-the-bible.html"><b>How Jesus Rightly Divided the Bible</b><span>A free monograph on what the Lord’s own handling of Scripture shows, behind the chart’s “rightly divided” standard.</span></a>
<a href="pdf-viewer.html?f=assets/doctrines-every-christian-should-know.pdf"><b>Doctrines Every Christian Should Know</b><span>A free guide to the core doctrines the Biblical baseline column draws on.</span></a>
</div></div></section>
</main>
<footer class="footer"><strong>© Zay-Marie Press</strong><br/>Cults and World Religions · A free resource in the Zay-Marie Press Resources library.</footer>
'''
JS=r'''
const D=__DATA__;
const FAMS={c:{n:'Christian-professing movements',col:'#d4af37'},w:{n:'World religions',col:'#5aa2ff'},o:{n:'Non-Christian cults & movements',col:'#6cc08b'},d:{n:'U.S. Christian Denominations',col:'#e08a5a'}};
const $=id=>document.getElementById(id);
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const G=D.groups,C=D.cats,B=D.baseline;
const MAX=4;let fam='all',sel=[],mode='cmp',qi=0,term='';
// baseline
$('bltag').textContent=B.tag;
(function(){const t=el('table','blt'),b=el('tbody');t.setAttribute('aria-label','The Biblical baseline');
 const h=el('tr');const th=el('th',null,'Biblical Christianity');th.colSpan=2;th.style.cssText='background:#3a3422;color:#d4af37;width:auto;font:700 18px Georgia,serif';h.appendChild(th);
 C.forEach((c,i)=>{const r=el('tr');r.appendChild(el('th',null,c));r.appendChild(el('td',null,B.cells[i]));b.appendChild(r)});t.appendChild(b);$('bltable').appendChild(t)})();
[...$('fam').children].forEach(b=>{const f=b.dataset.f;const n=f==='all'?G.length:G.filter(g=>g.fam===f).length;b.appendChild(document.createTextNode(' ('+n+')'))});
const QC=[['Catholicism & Orthodoxy',[3,21]],['Mormons & Jehovah\u2019s Witnesses',[2,1]],['Islam & Bah\u00e1\u2019\u00ed',[9,10]],['Hinduism & Buddhism',[11,12]],['Christadelphians & Iglesia ni Cristo',[23,22]],['Baptist & Non-Denominational',[26,34]],['Reformed, Lutheran & Anglican',[29,28,31]],['Pentecostal & Methodist',[30,27]],['Wicca, Satanism & Astrology',[15,38,36]],['Santer\u00eda & Voodoo',[37,40]]];
QC.forEach(([l,ids])=>{const b=el('button','qbtn',l);b.type='button';b.addEventListener('click',()=>{sel=ids.slice();mode='cmp';[...document.querySelectorAll('[data-m]')].forEach(x=>x.setAttribute('aria-selected',x.dataset.m==='cmp'?'true':'false'));$('v1').hidden=false;$('v2').hidden=true;render();save()});$('quick').appendChild(b)});
// picker
const picker=$('picker');
G.forEach(g=>{const b=el('button','gbtn');b.type='button';b.dataset.n=g.n;b.setAttribute('aria-pressed','false');
 const n=el('span','n',g.n);n.style.background=FAMS[g.fam].col;n.setAttribute('aria-hidden','true');b.appendChild(n);b.appendChild(el('span',null,g.name));
 b.addEventListener('click',()=>toggle(g.n));picker.appendChild(b)});
function toggle(n){const i=sel.indexOf(n);if(i>=0)sel.splice(i,1);else{if(sel.length>=MAX){sel.shift()}sel.push(n)}render();save()}
function match(g){if(!term)return true;const s=(g.name+' '+g.org+' '+g.cells.join(' ')).toLowerCase();return term.split(/\s+/).every(w=>s.includes(w))}
function vis(g){return(fam==='all'||g.fam===fam)&&match(g)}
let pexp=false;const MQ=window.matchMedia?matchMedia('(max-width:760px)'):{matches:false};const PN=8;
function renderPicker(){let shown=0,seen=0,total=0;[...picker.children].forEach((b,i)=>{const g=G[i],v=(fam==='all'||g.fam===fam)&&(!term||g.name.toLowerCase().includes(term)||match(g));total+=v?1:0});
 const collapse=MQ.matches&&!pexp&&!term&&total>PN;
 [...picker.children].forEach((b,i)=>{const g=G[i],v=(fam==='all'||g.fam===fam)&&(!term||g.name.toLowerCase().includes(term)||match(g));let h=!v;if(v){seen++;if(collapse&&seen>PN&&!sel.includes(g.n))h=true}b.hidden=h;if(v)shown++;b.setAttribute('aria-pressed',sel.includes(g.n)?'true':'false')});
 const pm=$('pmore');const need=MQ.matches&&!term&&total>PN;pm.hidden=!need;if(need){pm.textContent=pexp?'Show fewer groups':'Show all '+total+' groups';pm.setAttribute('aria-expanded',pexp?'true':'false')}
 $('pickhint').textContent=sel.length?`${sel.length} of up to ${MAX} chosen. Choosing another beyond ${MAX} replaces the first.`:`Tap groups to add them (up to ${MAX}). They appear side by side below, with Biblical Christianity.`;
 if(!shown)$('pickhint').textContent='No group matches. Clear the search or choose another family.'}
function renderTray(){const t=$('tray');t.textContent='';if(!sel.length){t.hidden=true;return}t.hidden=false;
 const l=el('span','tl','Comparing:');t.appendChild(l);
 sel.forEach(n=>{const g=G[n-1];const c=el('button','tchip');c.type='button';c.setAttribute('aria-label','Remove '+g.name);c.style.borderColor=FAMS[g.fam].col;c.appendChild(document.createTextNode(g.name+' '));c.appendChild(el('b',null,'\u00d7'));c.addEventListener('click',()=>toggle(n));t.appendChild(c)});
 const go=el('button','btn tgo','View side by side \u2193');go.type='button';go.addEventListener('click',()=>{const w=$('cmpwrap');w.scrollIntoView({behavior:'smooth',block:'start'});const h=w.querySelector('table,p');if(h){h.setAttribute('tabindex','-1');h.focus({preventScroll:true})}});t.appendChild(go)}
function renderCmp(){const w=$('cmpwrap');w.textContent='';
 if(!sel.length){w.appendChild(el('p','pickhint','Nothing chosen yet.'));return}
 const gs=sel.map(n=>G[n-1]),showB=$('showbase').checked;
 const jr=el('div','jump');jr.appendChild(el('span','jl','Jump to:'));C.forEach((c,i)=>{const a=el('a',null,c);a.href='#q'+i;a.addEventListener('click',e=>{e.preventDefault();const r=document.getElementById('q'+i);if(r){r.scrollIntoView({behavior:'smooth',block:'start'})}});jr.appendChild(a)});w.appendChild(jr);
 const t=el('table','cmp'),th=el('thead'),hr=el('tr');hr.appendChild(el('th',null,'Question'));
 if(showB){const h=el('th','bl',B.name.replace(/ \(Rightly.*/,''));const tg=el('span','tag','Biblical standard');h.insertBefore(tg,h.firstChild);h.appendChild(el('small',null,'The baseline'));hr.appendChild(h)}
 gs.forEach(g=>{const h=el('th',null,g.name);h.style.borderTop='3px solid '+FAMS[g.fam].col;h.appendChild(el('small',null,g.org));hr.appendChild(h)});
 th.appendChild(hr);t.appendChild(th);const tb=el('tbody');
 C.forEach((c,i)=>{const r=el('tr');r.id='q'+i;r.appendChild(el('th',null,c));r.firstChild.scope='row';
  if(showB){const d=el('td','bl',B.cells[i]);d.dataset.l='Biblical Christianity';r.appendChild(d)}
  gs.forEach(g=>{const d=el('td',null,g.cells[i]);d.dataset.l=g.name;r.appendChild(d)});tb.appendChild(r)});
 t.appendChild(tb);w.appendChild(t)}
// question view
const qt=$('qtabs');
C.forEach((c,i)=>{const b=el('button','tab',c);b.type='button';b.setAttribute('aria-pressed',i===0?'true':'false');b.addEventListener('click',()=>{qi=i;renderQ();save()});qt.appendChild(b)});
function hi(p,s){if(!term){p.textContent=s;return}const low=s.toLowerCase(),ws=term.split(/\s+/).filter(Boolean);let out=[],i=0;
 const rx=new RegExp('('+ws.map(w=>w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')','ig');p.textContent='';s.split(rx).forEach((part,k)=>{if(k%2){const m=el('mark',null,part);p.appendChild(m)}else p.appendChild(document.createTextNode(part))})}
function renderQ(){[...qt.children].forEach((b,i)=>b.setAttribute('aria-pressed',i===qi?'true':'false'));
 const l=$('qlist');l.textContent='';
 const bc=el('div','qcard base');bc.appendChild(el('h3',null,'Biblical Christianity'));bc.appendChild(el('p','org','The baseline · '+C[qi]));const bp=el('p');bp.textContent=B.cells[qi];bc.appendChild(bp);l.appendChild(bc);
 let n=0;G.forEach(g=>{if(!vis(g))return;n++;const c=el('div','qcard');c.style.borderLeftColor=FAMS[g.fam].col;const h=el('h3');const nb=el('span','gbtn-n',g.n);nb.style.cssText='flex:none;width:24px;height:24px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font:800 11px Arial,sans-serif;color:#0b1628;background:'+FAMS[g.fam].col;h.appendChild(nb);h.appendChild(document.createTextNode(g.name));c.appendChild(h);c.appendChild(el('p','org',g.org));const p=el('p');hi(p,g.cells[qi]);c.appendChild(p);l.appendChild(c)});
 $('qcount').textContent=`${C[qi]}: ${n} of ${G.length} groups shown${fam!=='all'?' ('+FAMS[fam].n+')':''}${term?' matching “'+term+'”':''}.`}
const FNOTE={d:'Catholicism and Eastern Orthodoxy are listed under Christian-professing movements, not here.',c:'Looking for Baptists, Methodists, Lutherans, Presbyterians and other U.S. denominations? Choose U.S. Christian Denominations.'};
function renderNote(){const n=$('famnote');const t=FNOTE[fam]||'';n.textContent=t;n.hidden=!t}
function render(){renderNote();renderPicker();renderTray();renderCmp();if(mode==='q')renderQ()}
// controls
[...$('fam').children].forEach(b=>b.addEventListener('click',()=>{fam=b.dataset.f;[...$('fam').children].forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));render();save()}));
[...document.querySelectorAll('[data-m]')].forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.m;[...document.querySelectorAll('[data-m]')].forEach(x=>x.setAttribute('aria-selected',x===b?'true':'false'));$('v1').hidden=mode!=='cmp';$('v2').hidden=mode!=='q';render();save()}));
$('q').addEventListener('input',e=>{term=e.target.value.trim().toLowerCase();render()});
$('showbase').addEventListener('change',()=>{renderCmp()});
$('pmore').addEventListener('click',()=>{pexp=!pexp;renderPicker()});
if(MQ.addEventListener)MQ.addEventListener('change',()=>renderPicker());
$('copylink').addEventListener('click',()=>{save();const u=location.href,m=$('copied');const ok=()=>{m.textContent='Link copied';setTimeout(()=>{m.textContent=''},2500)};
 const fb=()=>{try{const t=document.createElement('textarea');t.value=u;t.style.cssText='position:fixed;opacity:0';document.body.appendChild(t);t.select();document.execCommand('copy');document.body.removeChild(t);ok()}catch(e){m.textContent='Copy the address bar to share this view.'}};
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(ok,fb)}else fb()});
$('clear').addEventListener('click',()=>{sel=[];render();save()});
// state in the address
function save(){try{const p=new URLSearchParams();if(sel.length)p.set('g',sel.join(','));if(mode==='q'){p.set('v','q');p.set('c',qi+1)}if(fam!=='all')p.set('f',fam);const s=p.toString();history.replaceState(null,'',location.pathname+(s?'?'+s:''))}catch(e){}}
(function(){let p;try{p=new URLSearchParams(location.search)}catch(e){p=new URLSearchParams()}
 const g=(p.get('g')||'').split(',').map(Number).filter(n=>n>=1&&n<=42).slice(0,MAX);sel=g.length?g:(p.has('v')?[]:[1,2]);
 if(['c','w','o','d'].includes(p.get('f')))fam=p.get('f');[...$('fam').children].forEach(x=>x.setAttribute('aria-pressed',x.dataset.f===fam?'true':'false'));
 const c=parseInt(p.get('c'));if(c>=1&&c<=8)qi=c-1;
 if(p.get('v')==='q'){mode='q';$('m1').setAttribute('aria-selected','false');$('m2').setAttribute('aria-selected','true');$('v1').hidden=true;$('v2').hidden=false}
 render()})();
// back to top
(function(){var rm=function(){return window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches};var f=document.createElement('button');f.type='button';f.className='btt-float';f.setAttribute('aria-label','Back to top');f.textContent='↑';
 f.addEventListener('click',function(){var r=rm(),y0=window.pageYOffset;window.scrollTo({top:0,behavior:r?'auto':'smooth'});if(!r)setTimeout(function(){if(window.pageYOffset>=y0-2&&y0>2)window.scrollTo({top:0,behavior:'instant'})},900);var h=document.querySelector('header a');if(h)setTimeout(function(){h.focus({preventScroll:true})},r?0:1000)});
 document.body.appendChild(f);var upd=function(){var y=window.pageYOffset,h=document.documentElement.scrollHeight,vh=window.innerHeight;f.classList.toggle('show',h>vh*3&&y>vh*1.5&&y+vh<h-500)};window.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',upd);upd()})();
'''
og=lambda p,c:f'<meta property="{p}" content="{html.escape(c,quote=True)}"/>'
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{html.escape(TITLE)}</title>
<meta name="description" content="{html.escape(DESC,quote=True)}"/>
<link rel="canonical" href="{URL}"/>
<link rel="icon" href="assets/zay-marie-press-favicon.png" type="image/png"/>
{og('og:type','website')}{og('og:site_name','Zay-Marie Press')}{og('og:title',TITLE)}{og('og:description',DESC)}{og('og:url',URL)}{og('og:image','https://zaymariepress.com/assets/share-site-default.jpg')}
<meta name="twitter:card" content="summary_large_image"/><meta name="twitter:title" content="{html.escape(TITLE,quote=True)}"/><meta name="twitter:description" content="{html.escape(DESC,quote=True)}"/><meta name="twitter:image" content="https://zaymariepress.com/assets/share-site-default.jpg"/>
<style>{CSS}</style>
<script type="application/ld+json">{LD}</script>
</head>
<body>{BODY}
<script>{JS.replace('__DATA__',DATA)}</script>
<script src="return-close.js?v=20261203-rc1"></script>
</body></html>
'''
open('cults-and-world-religions.html','w').write(page)
print('wrote',len(page))
