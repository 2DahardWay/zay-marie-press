#!/usr/bin/env python3
"""Rebuild doctrinal-packets.html (Bible Book Companion hub) in the Commentary Collection page style.
Source = the hub as pushed in commit 20276ab (the last pre-redesign version). Run from the repo root:
    python3 build-tools/companions-hub/rebuild_hub.py
Keeps every card's data-cart wiring, the bundles block and the Complete Library block verbatim."""
import re, subprocess, html
SRC_COMMIT='20276ab'
s=subprocess.check_output(['git','show',SRC_COMMIT+':doctrinal-packets.html']).decode()

# ---- harvest pieces from the old page
cards={}
for m in re.finditer(r'<a class="packet-hub-card has-cover"[^>]*href="packet-([a-z0-9-]+)\.html">.*?</a>',s,flags=re.S):
    cards[m.group(1)]=m.group(0)
assert len(cards)==66,len(cards)
bb_style=re.search(r'(<style>\.bb-wrap.*?</style>)',s,flags=re.S).group(1)
bb_wrap=re.search(r'(<div class="bb-wrap" id="packets-bundles">.*?<p class="bb-note">.*?</p></div>)',s,flags=re.S).group(1).replace('$2.99 each below.','$2.99 each above.')
cl_sec=re.search(r'<section class="detail-section"><div class="wrap">(<style>\.cl-wrap.*?<p class="cl-note">.*?</p></div>)</div></section>',s,flags=re.S).group(1)
compare=('<table class="packet-compare"><thead><tr><th>Piece</th><th>What it does</th><th>Length and price</th></tr></thead><tbody>'
 '<tr><td><a href="bible-book-summaries.html">Bible Book Summary</a></td><td>A free overview of an entire biblical book: its setting, structure, themes, and key passages.</td><td>Free</td></tr>'
 '<tr><td>Bible Book Companion</td><td>A structured guide to the doctrinal architecture of one biblical book: its Program‑Specific and Universal Truths, its place in the Prophecy–Mystery storyline, and charts and a teaching outline.</td><td>6–8 pages · $2.99</td></tr>'
 '<tr><td><a href="digital-studies.html">Digital Study</a></td><td>A focused investigation of one biblical question, doctrine, passage, or interpretive issue, followed carefully through the text.</td><td>About 16 pages · $5.99</td></tr>'
 '<tr><td><a href="commentary.html">Commentary</a></td><td>An extended doctrinal argument tested across the whole of Scripture.</td><td>50–66 pages · $14.99</td></tr>'
 '</tbody></table>')
hero=re.search(r'<section class="detail-hero">.*?</section>',s,flags=re.S).group(0)
copy=re.findall(r'<p class="detail-copy">.*?</p>',hero,flags=re.S)
sub=re.search(r'<p class="detail-subtitle">.*?</p>',hero).group(0)
copy[0]='<p class="detail-copy">A Bible Book Companion helps you understand one book of Scripture as a whole: its setting, structure, major themes, presentation of Christ, program placement, application, and teaching flow. Each is a concise, printable doctrinal guide for personal study, reference, or teaching. It identifies the book’s Program‑Specific Truth (Israel’s Prophecy Program or the Body of Christ’s Mystery Program) and its Universal Truth, keeping the book in its proper program so you can read it clearly, without blending Israel’s covenants with the Mystery revealed to Paul.</p>'
head=s[:s.index('<main>')]
tail=s[s.index('</main>'):]

def title(slug):
    return re.search(r'<h3>Bible Book Companion: (.*?)</h3>',cards[slug]).group(1)

GENRES=[
 ('law','The Law','Genesis–Deuteronomy',['genesis','exodus','leviticus','numbers','deuteronomy'],'$9.99','save $4.96','p463N',
  'Genesis through Deuteronomy: creation, the promises to the fathers, Israel’s redemption and the covenant at Sinai. Each companion separates what is addressed to Israel from what is true for every reader.'),
 ('history','History','Joshua–Esther, with Acts',['joshua','judges','ruth','1-samuel','2-samuel','1-kings','2-kings','1-chronicles','2-chronicles','ezra','nehemiah','esther','acts'],'$24.99','save $13.88','AeCZG',
  'Israel in the land, under the kings, in exile and in return, followed by Acts, the book where Israel’s program and the Mystery run side by side. Acts is counted here with the history books, as in the Bible Book Summaries.'),
 ('wisdom','Wisdom and Poetry','Job–Song of Solomon',['job','psalms','proverbs','ecclesiastes','song-of-solomon'],'$9.99','save $4.96','6kiSC',
  'Job, Psalms, Proverbs, Ecclesiastes and the Song of Solomon. Each companion marks the truths tied to Israel’s setting and the truths that apply to every reader.'),
 ('prophets','Prophets and Apocalyptic','Isaiah–Malachi, with Revelation',['isaiah','jeremiah','lamentations','ezekiel','daniel','hosea','joel','amos','obadiah','jonah','micah','nahum','habakkuk','zephaniah','haggai','zechariah','malachi','revelation'],'$36.99','save $16.83','4WB9g',
  'The prophets and the Revelation. Each companion traces the book’s promises, warnings and restoration within Israel’s Prophecy program, with Revelation counted here with the prophets.'),
 ('gospels','Gospels','Matthew–John',['matthew','mark','luke','john'],'$7.99','save $3.97','9ojI0',
  'Matthew, Mark, Luke and John: the Lord’s ministry as each Gospel records it. Each companion reads its Gospel in its own setting, with charts and a teaching outline.'),
 ('pauline','Pauline Epistles','Romans–Philemon',['romans','1-corinthians','2-corinthians','galatians','ephesians','philippians','colossians','1-thessalonians','2-thessalonians','1-timothy','2-timothy','titus','philemon'],'$24.99','save $13.88','IMnJ3',
  'The thirteen letters written by Paul, the apostle through whom the Mystery was revealed. Each companion maps its letter into the Mystery program and sets out what is true for every reader.'),
 ('general','General Epistles','Hebrews–Jude',['hebrews','james','1-peter','2-peter','1-john','2-john','3-john','jude'],'$15.99','save $7.93','TMCwK',
  'Hebrews, James, 1 and 2 Peter, 1, 2 and 3 John and Jude. Each companion keeps its letter with the audience the letter names and sets out what is true for every reader.'),
]
assert sorted(sum([g[3] for g in GENRES],[]))==sorted(cards)

FIND=[
 ('acts','How do Israel’s Prophecy Program and the Body of Christ’s Mystery Program operate concurrently in Acts?'),
 ('romans','How does Romans establish justification by faith for the Body of Christ while preserving Israel’s distinct prophetic future?'),
 ('ephesians','How does Ephesians reveal the Mystery, the one Body, and its heavenly calling?'),
 ('matthew','How does Matthew present Jesus as Israel’s promised King and the fulfiller of prophecy?'),
 ('isaiah','How does Isaiah move from Israel’s judgment to restoration through the promised King and suffering Servant?'),
 ('genesis','How does Genesis move from humanity’s beginnings to God’s covenant line through Abraham and Israel?'),
 ('hebrews','How does Hebrews present Christ’s better priesthood, sacrifice, and covenant within Israel’s prophetic program?'),
 ('psalms','How do the Psalms express Israel’s covenant worship, suffering, hope, and expectation of the coming King?'),
 ('revelation','How does Revelation bring Israel’s prophetic program to fulfillment through judgment, Christ’s return, the kingdom, and the new creation?'),
]
FAQ=[
 ('What is a Bible Book Companion?','A short, printable guide to one book of the Bible. It gives you the book’s setting, narrative flow and major themes, shows how Christ is presented, identifies its place in the Prophecy or Mystery Program, and provides an application grid and teaching outline.'),
 ('How is it different from a Bible Book Summary or a Digital Study?','A Bible Book Summary gives you a free overview of the whole book. A Bible Book Companion guides you through the book’s doctrinal structure in 6–8 pages. A Digital Study examines one biblical question, doctrine, passage, or interpretive issue in greater depth.'),
 ('Do I need a Summary or a Digital Study first?','No. Each Companion stands on its own. Use a Bible Book Summary when you want a broader overview, or a Digital Study when you want to investigate a particular question, doctrine, passage, or interpretive issue more closely.'),
 ('How long is a Companion, and what does it cost?','Each Companion runs 6–8 pages, including its cover, and costs $2.99. Collections by genre, Testament, or all 66 books offer a lower per-book cost than purchasing Companions individually.'),
 ('What format are the Companions, and how are they licensed?','Each Companion is a downloadable PDF licensed for the purchaser’s personal use. Scripture quotations are from the King James Version.'),
 ('How do I purchase a Companion or collection?','Choose the Companion or collection you want and select Add to Cart or Buy. Checkout and delivery of the PDF are handled securely through Payhip.'),
]
INCL=[
 ('Book orientation','Setting, structure, narrative flow, and major themes.'),
 ('Doctrinal placement','Christ in the book and its relationship to the Prophecy or Mystery Program, with tables of its Program-Specific and Universal Truths.'),
 ('Teaching tools','An application grid and teaching outline for continued study.'),
]

def esc(t): return html.escape(t,quote=False)
n=lambda g:len(g[3])

strip=''.join('<a href="#%s"><strong>%s</strong><span>%d companions</span><em>%s · %s bundle</em></a>'%(g[0],g[1],n(g),g[2],g[4]) for g in GENRES)
jump=''.join('<li><a href="#%s">%s</a></li>'%(g[0],g[1].replace('&','&amp;')) for g in GENRES)
find_rows=''.join('<tr><td>%s</td><td><a href="packet-%s.html">%s Companion</a></td></tr>'%(esc(q),sl,title(sl)) for sl,q in FIND)
faq=''.join('<details><summary>%s</summary><p>%s</p></details>'%(esc(q),esc(a)) for q,a in FAQ)
incl=''.join('<div class="study-point"><h3>%s</h3><p>%s</p></div>'%(esc(h),esc(x)) for h,x in INCL)


OT=GENRES[0][3]+[x for x in GENRES[1][3] if x!='acts']+GENRES[2][3]+[x for x in GENRES[3][3] if x!='revelation']
NT=GENRES[4][3]+['acts']+GENRES[5][3]+GENRES[6][3]+['revelation']
ALL=OT+NT
assert len(OT)==39 and len(NT)==27 and sorted(ALL)==sorted(cards)
BUNDLES=[ # key, name, books, price, individually, save, payhip bundle id, product (cart) id, browse anchor, browse label
 ('old-testament','Old Testament',OT,'$74.99','$116.61','$41.62','VJebN','6vmBe','law','Browse the Old Testament companions →'),
 ('new-testament','New Testament',NT,'$49.99','$80.73','$30.74','c0fk2','QAh32','gospels','Browse the New Testament companions →'),
]
for g in GENRES:
    ids={'law':('hT2tj','p463N'),'history':('6YH5S','AeCZG'),'wisdom':('u80ws','6kiSC'),'prophets':('7ciJM','4WB9g'),'gospels':('b8Tc4','9ojI0'),'pauline':('nuSPv','IMnJ3'),'general':('VoZTD','TMCwK')}[g[0]]
    ind='$%.2f'%(len(g[3])*2.99); sv='$%.2f'%(len(g[3])*2.99-float(g[4][1:]))
    BUNDLES.append((g[0],g[1],g[3],g[4],ind,sv,ids[0],ids[1],g[0],'Browse the %s companions →'%g[1]))
def sample(books,k=5):
    if len(books)<=k: return books
    return [books[round(i*(len(books)-1)/(k-1))] for i in range(k)]
def cstrip(books):
    return '<div class="com-covers" aria-hidden="true">'+''.join('<picture><source srcset="assets/companion-%s-cover-thumb.webp" type="image/webp"><img src="assets/companion-%s-cover-thumb.jpg" alt="" loading="lazy" decoding="async" width="240" height="360"></picture>'%(b,b) for b in sample(books))+'</div>'
arts=[]
for key,name,books,price,ind,sv,pid,cid,anchor,blabel in BUNDLES:
    data='|'.join('%s:%s'%(b,title(b)) for b in books)
    inc=''.join('<li><a href="packet-%s.html">%s</a></li>'%(b,esc(title(b))) for b in books)
    arts.append('<article class="bb-tile" id="bundle-%s" data-cart="%s" data-books="%s"><h3>%s</h3>%s<p>%d companions · 6–8 pages each</p><p><strong>%s</strong> <span>individually %s · save %s</span></p><details class="com-bundle-includes"><summary>What’s included</summary><ol>%s</ol></details><a class="com-bundle-link" href="#%s">%s</a><a class="com-bundle-link" style="display:inline-block;margin-top:10px;background:#176b3a;color:#fff;padding:11px 18px;text-decoration:none;font-weight:700" href="https://shop.zaymariepress.com/order?s=1&amp;cart_links%%5B%%5D=%s&amp;qty%%5B%s%%5D=1" target="_blank" rel="noopener">Buy the %s bundle</a></article>'%(key,cid,esc(data).replace('"','&quot;'),esc(name) if key!='complete' else 'Complete Set: all 66 companions',cstrip(books),len(books),price,ind,sv,inc,anchor,esc(blabel),pid,pid,esc(name) if key!='complete' else 'Complete Set'))
bundle_html='<p class="com-pill">Pricing &amp; bundles</p><h2 id="com-bundles-h">Read one genre or collect the complete set</h2><p>Choose individual Companions as you need them, collect a biblical genre, or build the complete 66-book set.</p><p>Each bundle contains all the companions in its genre or testament. Every companion is $2.99 on its own.</p><div class="com-bundle-grid">'+''.join(arts)+'</div><p class="bb-note" style="margin:0 0 30px">Genres follow the Bible Book Summaries: Acts is counted with History, and Revelation with the Prophets.</p>'

sections=[]
for i,g in enumerate(GENRES):
    cls='set-series'+(' alt' if i%2 else '')
    cs=''.join(cards[sl] for sl in g[3])
    sections.append('<section class="%s" id="%s"><div class="wrap"><div class="eyebrow">GENRE %d OF 7 · %d COMPANIONS · ALL AVAILABLE</div><h2>%s</h2><p class="set-desc">%s</p><p class="set-buy">Own all %d: <strong>%s</strong> <span>%s</span> · <a href="#packets-bundles">See the collection →</a></p><div class="vol-grid">%s</div><p class="set-top"><a href="#companions-top">↑ Back to the top</a></p></div></section>'%(cls,g[0],i+1,n(g),esc(g[1]),esc(g[7]),n(g),g[4],g[5],cs))

main=('<main>'
 '<section class="detail-hero" id="companions-top"><div class="wrap"><div class="eyebrow">BIBLE BOOK COMPANION SERIES</div><h1>Bible Book Companion Series</h1>'+sub+''.join(copy)+
 '<div class="set-index">'+strip+'</div><p class="set-pricing-link"><a href="#packets-bundles">Collections &amp; pricing: save on a genre or the complete set →</a></p></div></section>'
 '<nav class="com-jump" id="com-jump" aria-label="Jump to a genre"><ul>'+jump+'<li><a class="price" href="#packets-bundles">Collections &amp; pricing</a></li></ul></nav>'
 '<section class="detail-section com-intro" id="start-here" style="padding:26px 0 8px"><div class="wrap"><p class="com-begin"><strong>New here?</strong> Begin with <a href="packet-acts.html">Acts</a>, where Israel’s program and the Mystery run side by side. Or go straight to the book you are reading: <a href="packet-romans.html">Romans</a> · <a href="packet-matthew.html">Matthew</a> · <a href="packet-revelation.html">Revelation</a> · <a href="packet-genesis.html">Genesis</a>.</p>'
 '<div class="packet-search"><label for="packet-search-input">Find a Bible Book Companion</label><input id="packet-search-input" type="search" placeholder="Book name or topic, e.g. thess" autocomplete="off" hidden><p class="packet-search-count" id="packet-search-count" aria-live="polite" hidden></p><p class="packet-search-none" id="packet-search-none" hidden>No Bible Book Companions match that search. Clear the box to see all 66.</p></div></div></section>'
 '<section class="detail-section com-intro" id="which-companion"><div class="wrap"><h2>Which companion should I start with?</h2><p class="lead">Not sure where to begin? Start with the question you want Scripture to answer.</p><div class="com-compare-wrap"><table class="com-compare com-guide"><thead><tr><th scope="col">If your question is…</th><th scope="col">Start with</th></tr></thead><tbody>'+find_rows+'</tbody></table></div></div></section>'
 +''.join(sections)+
 '<section class="detail-section com-intro" id="every-companion"><div class="wrap"><div class="eyebrow">EVERY BIBLE BOOK COMPANION</div><h2>Every Companion Includes</h2><p class="lead">Whichever book you choose, every Companion follows the same compact study framework.</p><div class="com-includes">'+incl+'</div></div></section>'
 '<section class="detail-section soft com-intro" id="pieces-fit"><div class="wrap"><div class="eyebrow">SUMMARY, COMPANION, STUDY, COMMENTARY</div><h2>How the Pieces Fit</h2><p class="lead">Each resource serves a different part of your study. Choose according to what you need.</p>'+compare+'</div></section>'
 '<section class="detail-section com-intro" id="who-for"><div class="wrap"><h2>Who These Companions Are For</h2><p class="com-who">These Companions are for readers who want to:</p><ul class="com-who-list"><li>understand a biblical book as a whole;</li><li>see its place within Scripture’s larger structure;</li><li>distinguish Prophecy from Mystery where applicable;</li><li>prepare to teach or discuss the book;</li><li>keep a concise reference beside the biblical text.</li></ul></div></section>'
 '<section class="detail-section soft com-intro" id="faq"><div class="wrap"><h2>Questions Before You Buy</h2><div class="com-faq">'+faq+'</div></div></section>'
 '<section class="com-bundles" id="packets-bundles" aria-labelledby="com-bundles-h"><div class="wrap">'+bundle_html+'<div class="cl-sec">'+cl_sec+'</div>'
 '<a class="back-link" href="bible-book-summaries.html">← Back to Bible Book Summaries</a><br><p class="com-totop"><a href="#companions-top">↑ Back to the top</a></p></div></section>'
 '<div class="com-zoom" id="com-zoom" role="dialog" aria-modal="true" aria-label="Enlarged covers"><button class="com-zoom-close" type="button" aria-label="Close">×</button><h3 id="com-zoom-title"></h3><div class="com-zoom-grid" id="com-zoom-grid"></div></div>'
 )
# the old page ended its library section before </main>; reuse tail from </main>
head=head.replace('<link href="packets.css" rel="stylesheet">','<link href="packets.css?v=20261129-hub10" rel="stylesheet">')
head=head.replace('<link rel="stylesheet" href="styles.css?v=20260921-4">','<link rel="stylesheet" href="styles.css?v=20260921-4">')
# add the commentary-page scripts after the existing packet-search script reference
scripts=('<script>(function(){var n=document.getElementById("com-jump"),h=document.querySelector(".site-header"),ix=document.querySelector(".set-index");if(!n||!h||!ix)return;function pos(){var hh=h.getBoundingClientRect().height;n.style.setProperty("--hh",hh+"px");n.classList.toggle("show",ix.getBoundingClientRect().bottom<hh);}window.addEventListener("scroll",pos,{passive:true});window.addEventListener("resize",pos);pos();})();'
 '(function(){var n=document.getElementById("com-jump");if(!n)return;var links=[].slice.call(n.querySelectorAll("a[href^=\\"#\\"]")),ul=n.querySelector("ul"),lock=0,cur=null;function secs(){return links.map(function(a){return document.getElementById(a.getAttribute("href").slice(1));});}function mark(a){if(a===cur)return;cur=a;links.forEach(function(l){var on=l===a;l.classList.toggle("active",on);if(on)l.setAttribute("aria-current","true");else l.removeAttribute("aria-current");});if(a&&ul&&ul.scrollWidth>ul.clientWidth){ul.scrollLeft=Math.max(0,a.offsetLeft-24);}}function spy(){if(Date.now()<lock)return;var sp=parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop)||170,line=sp+12,s=secs(),best=null;for(var i=0;i<s.length;i++){if(s[i]&&s[i].getBoundingClientRect().top-(parseFloat(getComputedStyle(s[i]).scrollMarginTop)||0)<=line)best=links[i];}mark(best);}links.forEach(function(a){a.addEventListener("click",function(){lock=Date.now()+900;mark(a);setTimeout(spy,950);});});window.addEventListener("scroll",spy,{passive:true});window.addEventListener("resize",spy);spy();})();</script>')
scripts+=open('/home/claude/zay-marie-press/build-tools/companions-hub/zoom.js').read()
tail=tail.replace('</body>',scripts+'</body>',1) if '</body>' in tail else tail+scripts
open('doctrinal-packets.html','w').write(head+main+tail)
print('ok',len(head+main+tail))
