"""Volume 10 website package generator (question pages, volume page, index, Questions page block, sitemap)."""
import re,json,html as H,sys,os,unicodedata
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kjvlib
from c1 import ENTRIES as A
from c2 import ENTRIES as B
E=A+B
R='/home/claude/zay-marie-press/'
V7=R+'reader-questions-09-questions-on-difficult-bible-verses.html'
VP='reader-questions-10-questions-on-difficult-bible-verses.html'
PDF='assets/reader-questions-10-questions-on-difficult-bible-verses.pdf'
SHARE='https://zaymariepress.com/assets/share-reader-questions-10-questions-on-difficult-bible-verses.jpg'
PAGES=33
VIEWATTR='target="_blank" rel="noopener" onclick="if(window.open(this.href,\'_blank\')){return false}"'
def esc(s): return H.escape(s,quote=True)
STOP=set('what does is are who in the of a an mean means and to by have i my me unto from do for with it that be this these those at on as or his her their'.split())
def slugify(t):
    t=t.replace('–',' '); t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()
    return '-'.join([w for w in re.findall(r'[a-z0-9]+',t) if w not in STOP][:7])
def plain(s): return re.sub(r'<[^>]+>','',H.unescape(s))
def rqn(s): return re.sub(r'<b>(.*?)</b>',r'<span class="rq-n">\1</span>',s)
DESC=("Reader Questions Volume 10 answers ten questions readers ask about hard passages in the Gospels, Acts, the letters and Revelation, among them what the camel and the needle’s eye mean, why Jesus cursed the fig tree, why He told the disciples to buy a sword, who the man in Romans 7 is, what the third heaven is and whether the living creatures of Revelation 4 are those of Ezekiel 1. Each answer is argued from the passage’s own setting and the chapter before it.")
v7=open(V7,encoding='utf-8').read()
def retag(h):
    h=h.replace('reader-questions-09','reader-questions-10').replace('Volume 9','Volume 10').replace('VOLUME&nbsp;10','VOLUME&nbsp;10').replace('Volume&nbsp;9','Volume&nbsp;10')
    return h
# ---------- volume page head
i=v7.find('<main'); head=retag(v7[:i]); foot=v7[v7.find('</main>')+7:]
d5=re.search(r'<meta name="description" content="([^"]*)"',head)
head=head.replace('"position": 9','"position": 10').replace('"numberOfPages": 34','"numberOfPages": %d'%PAGES)
old=re.findall(r'Reader Questions Volume 10 answers ten questions[^"]*',head)
for o in set(old): head=head.replace(o,DESC.replace('"','\\"') if o.endswith('\\') else DESC)
# fix: description inside JSON needs escaped quotes only if they are straight (they are curly) -> fine
q=[]
# ---------- question pages
tpl7=open(R+'reader-questions-v9-q10-why-did-ezekiel-lie-side-390-days.html',encoding='utf-8').read()
th=tpl7[:tpl7.find('<main')]; tf=tpl7[tpl7.find('</main>')+7:]
def qhead(title,desc,url,ld):
    h=th
    h=re.sub(r'<title>.*?</title>','<title>'+esc(title)+' | Reader Questions | Zay-Marie Press</title>',h,1)
    for pat,val in [(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+esc(desc)+'">'),(r'<link rel="canonical" href="[^"]*">','<link rel="canonical" href="'+url+'">'),(r'<meta property="og:title" content="[^"]*">','<meta property="og:title" content="'+esc(title)+'">'),(r'<meta property="og:description" content="[^"]*">','<meta property="og:description" content="'+esc(desc)+'">'),(r'<meta property="og:url" content="[^"]*">','<meta property="og:url" content="'+url+'">'),(r'<meta property="og:image" content="[^"]*">','<meta property="og:image" content="'+SHARE+'">'),(r'<meta name="twitter:title" content="[^"]*">','<meta name="twitter:title" content="'+esc(title)+'">'),(r'<meta name="twitter:image" content="[^"]*">','<meta name="twitter:image" content="'+SHARE+'">')]:
        h=re.sub(pat,lambda m:val,h,1)
    h=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',h,1,flags=re.S)
    return h
def kjvcell(ref):
    return ' … '.join('“'+kjvlib.text(p.strip())+'”' for p in ref.split(';'))
slugs=[(f'reader-questions-v10-q{k:02d}-'+slugify(re.sub(r'^\d+\.\s*','',e['title']))+'.html', re.sub(r'^\d+\.\s*','',e['title'])+((' '+e['sub'].replace('&amp;','&')) if re.search(r'\d',e['sub']) else '')) for k,e in enumerate(E,1)]
index=[]
for k,e in enumerate(E,1):
    fn,tt=slugs[k-1]; title=re.sub(r'^\d+\.\s*','',e['title'])
    kt=(f'<div class="rq-tbl"><table><tr><th>Verse</th><th>KJV text</th><th>What to observe</th></tr>'+''.join(f'<tr><td>{esc(r[0])}</td><td>{kjvcell(r[1])}</td><td>{r[2]}</td></tr>' for r in e['rows'])+'</table></div>')
    rt=('<div class="rq-tbl"><table class="c"><tr><th>Reading</th><th>What it must say</th><th>Where it strains</th></tr>'+''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in e['rtbl'])+'</table></div>')
    carry='<ul>'+''.join(f'<li><span class="rq-n">{t}:</span> {x}</li>' for t,x in e['carry'])+'</ul>'
    other='<ul>'+''.join(f'<li>{rqn(x)}</li>' for x in e['other'])+'</ul>'
    prev=slugs[k-2] if k>1 else None; nxt=slugs[k] if k<10 else None
    nav='<div class="rq-nav">'+(f'<a href="{prev[0]}">← Question {k-1}: {esc(prev[1])}</a>' if prev else '<span></span>')+(f'<a href="{nxt[0]}">Question {k+1}: {esc(nxt[1])} →</a>' if nxt else '<span></span>')+'</div>'
    url='https://zaymariepress.com/'+fn
    ans=e['answer']; desc=plain(ans); desc=desc if len(desc)<=300 else desc[:297].rsplit(' ',1)[0]+'…'
    full=tt
    ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":full,"acceptedAnswer":{"@type":"Answer","text":plain(ans)}}],"isPartOf":{"@type":"Book","name":"Reader Questions, Volume 10","url":"https://zaymariepress.com/"+VP},"author":{"@type":"Person","name":"Alexander S. Marien"},"publisher":{"@type":"Organization","name":"Zay-Marie Press"},"inLanguage":"en","isAccessibleForFree":True}
    main=(f'<main><section class="detail-hero"><div class="wrap"><div class="eyebrow">READERS QUESTION SERIES · VOLUME&nbsp;10 · QUESTION&nbsp;{k}</div><h1>{esc(full)}</h1>'
      f'<p class="detail-copy">From <a href="{VP}">Reader Questions, Volume 10: Questions on Difficult Bible Verses</a>. Free to read here; the whole volume is a free PDF.</p>'
      f'<div class="detail-buyline"><span class="detail-price">Free</span><a class="detail-button" href="pdf-viewer.html?f={PDF}" {VIEWATTR}>Download Volume 10 (PDF)</a></div></div></section>'
      f'<section class="detail-section"><div class="wrap rq-q"><div class="rq-answer"><div class="eyebrow">THE ANSWER</div><p>{ans}</p></div>'
      f'<h2>Where the Verses Stand</h2><p>{e["stand"][0]}</p>{kt}<h2>What Carries the Weight</h2>{carry}<h2>The Other Readings</h2>{other}{rt}'
      f'<h2>What It Means for the Reader</h2><p>{e["means"][0]}</p><h2>Related Reading</h2><p>{rqn(e["related"])}</p>'
      +nav+f'<div class="rq-get"><p>All ten questions in Volume 10 are in one free PDF, with the passages quoted in full.</p><a class="detail-button" href="pdf-viewer.html?f={PDF}" {VIEWATTR}>Download the Free PDF</a></div>'
      +f'<a class="back-link" href="{VP}#free">← All ten questions in Volume 10</a> &nbsp; <a class="back-link" href="questions.html">← Reader Questions</a></div></section></main>')
    open(R+fn,'w',encoding='utf-8').write(qhead(full,desc,url,ld)+main+tf)
    index.append({"v":10,"n":k,"t":full,"u":fn,"s":plain(ans),"a":plain(ans)})
# ---------- volume page main
def short_list():
    out=[]
    for k,e in enumerate(E,1):
        out.append(f'<details><summary><span>{k}.</span> {esc(re.sub(r"^\d+\.\s*","",e["title"]))} ({e["sub"]})</summary><div class="rq-body"><p>{e["answer"]}</p><p class="rq-more"><a href="{slugs[k-1][0]}">Read the full answer →</a> · <a href="#get-volume" class="rq-buy">or download the whole volume as a free PDF</a></p></div></details>')
    return ''.join(out)
def kc(ref,label):
    return f'<div class="scripture-card"><h3>{label}</h3><p>{kjvcell(ref)}</p></div>'
cards=''.join([kc('Matt 19:23–24','Matthew 19:23–24'),kc('Mark 11:12–14','Mark 11:12–14'),kc('Luke 22:35–38','Luke 22:35–38'),kc('John 6:53–56','John 6:53–56'),kc('Rom 7:24–25','Romans 7:24–25'),kc('2Cor 12:2–4','2 Corinthians 12:2–4'),kc('1Tim 4:10','1 Timothy 4:10'),kc('Rev 4:6–8','Revelation 4:6–8')])
def pt(h,p): return f'<div class="study-point"><h3>{h}</h3><p>{p}</p></div>'
points=''.join([pt('Sayings in Their Own Scene','Read Matthew 19:23–26 with the rich young man before it, and Luke 22:35–38 with the supper and the garden around it, to see what each saying answers.'),
 pt('A Sign at the Temple','Set Mark 11:12–21 beside the cleansing of the temple that falls between its two halves, with Hosea 9:10 and Jeremiah 8:13, to see what the tree does in the scene.'),
 pt('Flesh, Blood and Believing','Read John 6:47–63 through the Lord’s own word in 6:63, and compare the later supper in Luke 22:19–20, to see what each passage says is eaten and why.'),
 pt('The Man Under the Law','Follow Romans 7:5–6, 7:7–13 and 7:14–25 into 8:1–2 to see whom the chapter describes and where it ends.'),
 pt('What Paul Reports, and What He Withholds','Read 2 Corinthians 12:1–4 with Deuteronomy 10:14 and Luke 23:43 to see what Paul says he was caught up to and what he was not permitted to utter.'),
 pt('Three Short Statements in the Letters and Revelation','Read 1 Timothy 4:10, 1 Peter 4:6, Jude 9 and Revelation 4:6–8 each in its own letter and beside its nearest parallels.')])
rel=('<div class="study-distinction"><h3>Related Reading</h3><div class="rel-cols"><div class="rel-stack"><div class="rel-col o1"><h4>Digital Studies</h4>'
 '<p><a href="study-72-the-lords-supper.html">Study 72 — The Lord’s Supper</a> Reports the supper passages as written; entry 4 reads John 6 in its own chapter and argues a position.</p>'
 '<p><a href="study-59-the-laws-jurisdiction-and-the-body-of-christ.html">Study 59 — The Law’s Jurisdiction and the Body of Christ</a> Reports the law’s place as written; entry 5 takes only the man of Romans 7:14–25.</p>'
 '<p><a href="study-41-kingdom-of-god-or-kingdom-of-heaven.html">Study 41 — Kingdom of God or Kingdom of Heaven?</a> Reports how the two names are used; entry 1 takes only the camel.</p></div>'
 '<div class="rel-col o2"><h4>Commentary Series</h4>'
 '<p><a href="commentary-gospel-05-the-upper-room.html">Gospel Commentary Series, Volume 5 — The Upper Room</a> Argues John 13–17; entries 3 and 4 take Luke 22 and John 6 only.</p></div></div>'
 '<div class="rel-stack"><div class="rel-col o2"><h4>Bible Book Companion Series</h4>'
 '<p><a href="packet-romans.html">Bible Book Companion — Romans</a> Interprets the book through its key passages.</p>'
 '<p><a href="packet-matthew.html">Bible Book Companion — Matthew</a> Interprets the book through its key passages.</p>'
 '<p><a href="packet-revelation.html">Bible Book Companion — Revelation</a> Interprets the book through its key passages.</p></div></div></div>'
 '<p class="connection-guide-link"><a href="questions.html">See the Questions page →</a></p></div>')
main=(f'<main><section class="detail-hero"><div class="wrap detail-hero-grid"><div class="detail-cover"><picture><source srcset="assets/reader-questions-10-cover.webp" type="image/webp"><img src="assets/reader-questions-10-cover.jpg" alt="Reader Questions, Volume 10: Questions on Difficult Bible Verses cover"></picture></div><div><div class="eyebrow">READERS QUESTION SERIES · VOLUME&nbsp;10</div><h1>Reader Questions</h1><p class="detail-subtitle">Questions on Difficult Bible Verses</p><p class="detail-kicker">What did this passage say, and what does it leave unsaid?</p>'
 '<p class="detail-copy">A reader asks about one hard passage in the Gospels, Acts, the letters or Revelation: what the camel and the needle’s eye mean, why Jesus cursed the fig tree, why He told the disciples to buy a sword, who the man in Romans 7 is, what the third heaven is. Each entry gives the answer first, then walks through the passage and the chapter before it, and marks every point as stated, shown by the context or inferred.</p>'
 '<p class="detail-copy">The entries argue a position and say so. Where another reading is held, it is set beside the answer with the place where it strains.</p>'
 f'<div class="detail-buyline"><span class="detail-price">Free</span><span class="detail-format">Digital PDF · {PAGES} Pages</span><a class="detail-button" href="pdf-viewer.html?f={PDF}" {VIEWATTR}>Download the Free PDF</a></div></div></div></section> '
 '<section class="detail-section"><div class="wrap"><div class="eyebrow">ABOUT THIS VOLUME</div><h2>One Passage, Read in Its Own Chapter</h2>'
 '<p class="lead">Each entry answers one question about one passage in the Gospels, Acts, the letters or Revelation. It begins with the verse, reads it in its own passage and in the chapter before it, and lets the rest of Scripture support what the context shows.</p>'
 '<p class="lead">It is the tenth volume of the Readers Question Series. It is shorter than a Commentary Volume and takes one question at a time, and it is a different kind of book from a Digital Study, which reports what a passage says and leaves the question open. Scripture is quoted from the King James Version throughout.</p>'
 +rel+'<div class="eyebrow">WHAT THE VOLUME COVERS</div><h2>Ten Questions, Ten Passages</h2><div class="study-points">'+points+'</div> '
 '<div class="eyebrow" id="free">FREE SHORT ANSWERS</div><h2>The Ten Questions, Answered in Brief</h2><p class="lead">Open a question to read its short answer. Each question has its own page with the full entry, with the passage in its context, the evidence, the other readings and what the answer means, and the whole volume is a free PDF.</p><div class="rq-free">'+short_list()+'</div> '
 '<div class="eyebrow">KEY SCRIPTURES</div><h2>Read the Word in Its Context</h2><div class="scripture-grid">'+cards+'</div> '
 '<div class="eyebrow">FROM THE VOLUME</div><h2>How Each Entry Works</h2><div class="excerpt"><blockquote>Each entry marks what the text states, what the context shows, and what is inferred, so that the reader can see what carries the weight and judge it.</blockquote><p>The entries argue a position, and the other readings are set beside it with the places where each strains.</p></div> '
 '<div class="eyebrow" id="look-inside">A LOOK INSIDE</div><h2>Preview the Volume Before You Download</h2><p class="preview-instruction">Click any page to enlarge it for reading.</p><div class="preview-grid">'
 '<div class="preview-card"><a class="preview-image-link" data-preview-lightbox href="assets/reader-questions-10-page-1.jpg"><img src="assets/reader-questions-10-page-1.jpg" alt="Volume 10 title page, how to read this volume and contents"></a><div class="page-no">Interior Page 1</div><h3>How to Read This Volume</h3><p>See the plan of every entry and the ten questions the volume answers.</p></div>'
 '<div class="preview-card"><a class="preview-image-link" data-preview-lightbox href="assets/reader-questions-10-page-2.jpg"><img src="assets/reader-questions-10-page-2.jpg" alt="Volume 10 first entry opening, the answer, context and KJV passages"></a><div class="page-no">Interior Page 2</div><h3>The First Entry Opens</h3><p>See an entry begin with its answer, then the question’s setting and the passages quoted in full from the King James Version.</p></div></div> '
 '<div class="eyebrow">WHAT’S INCLUDED</div><h2>Ten Answers in One Volume</h2><div class="includes-grid">'
 f'<div class="include-item"><h3>{PAGES}-Page Free Digital PDF</h3><p>Cover and a fully numbered interior.</p></div>'
 '<div class="include-item"><h3>Ten Full Entries</h3><p>Each question answered from the passage’s own setting and the chapter before it.</p></div>'
 '<div class="include-item"><h3>Marked Evidence</h3><p>Every point marked as stated, shown by the context, or inferred.</p></div>'
 '<div class="include-item"><h3>KJV Tables</h3><p>The passages quoted in full, beside what to observe in each.</p></div>'
 '<div class="include-item"><h3>Other Readings</h3><p>The competing readings set beside the answer, with where each strains.</p></div>'
 '<div class="include-item"><h3>What It Means</h3><p>What each answer means for the reader.</p></div>'
 '<div class="include-item"><h3>Related Reading</h3><p>Commentaries and Bible Book Companions on the same passages.</p></div>'
 '<div class="include-item"><h3>Passages Quoted</h3><p>An index of every passage printed in the volume, by entry.</p></div></div> '
 f'<div class="final-buy" id="get-volume"><div><div class="eyebrow">READERS QUESTION SERIES · VOLUME&nbsp;10</div><h2>Reader Questions, Volume 10</h2><p>{PAGES}-page digital PDF · Free · For personal use</p></div><div class="final-offer"><div class="detail-price">Free</div><a class="detail-button" href="pdf-viewer.html?f={PDF}" {VIEWATTR}>Download the Free PDF</a></div></div><a class="back-link" href="questions.html">← Back to the Questions page</a></div></section> </main>')
open(R+VP,'w',encoding='utf-8').write(head+main+retag(foot))
# ---------- index
ix=json.load(open(R+'assets/reader-questions-index.json',encoding='utf-8'))
ix=[x for x in ix if x['v']!=10]+index
json.dump(ix,open(R+'assets/reader-questions-index.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(ix),'index entries')
json.dump([s[0] for s in slugs],open(os.path.dirname(os.path.abspath(__file__))+'/slugs.json','w'))
