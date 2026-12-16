"""Generates one-god-three-persons.html from the How Jesus Rightly Divided page template. Run from the repo root:
python3 -I build-tools/trinity-monograph/gen_page.py"""
import re
t=open('how-jesus-rightly-divided-the-bible.html',encoding='utf-8').read()
SLUG='one-god-three-persons'
TITLE='One God, Three Persons — Free Monograph | Zay-Marie Press'
DESC='A free monograph making the case for the Trinity from Scripture: one God, and the Father, the Son and the Holy Spirit each called God and distinct from one another, with the KJV text, six objections answered and a section on what the text does not say.'
SUB='The Case for the Trinity from Scripture'
PDF='assets/One_God_Three_Persons.pdf'
def sub(a,b,count=0):
    global t
    assert a in t,a[:70]
    t=t.replace(a,b) if not count else t.replace(a,b,count)
# head
sub('<title>How Jesus Rightly Divided the Bible — Free Monograph | Zay-Marie Press</title>','<title>'+TITLE+'</title>')
t=re.sub(r'(<meta name="description" content=")[^"]*(">)',r'\g<1>'+DESC+r'\2',t,1)
sub('https://zaymariepress.com/how-jesus-rightly-divided-the-bible.html','https://zaymariepress.com/'+SLUG+'.html')
sub('How Jesus Rightly Divided the Bible — Free Monograph | Zay-Marie Press',TITLE)
t=re.sub(r'(<meta (?:property="og:description"|name="twitter:description") content=")[^"]*(">)',r'\g<1>'+DESC+r'\2',t)
ld='{"@context":"https://schema.org","@type":"CreativeWork","name":"One God, Three Persons","alternateName":"'+SUB+'","author":{"@type":"Person","name":"Alexander S. Marien"},"publisher":{"@type":"Organization","name":"Zay-Marie Press"},"description":"'+DESC+'","image":"https://zaymariepress.com/assets/'+SLUG+'-cover.jpg","url":"https://zaymariepress.com/'+SLUG+'.html","inLanguage":"en","isAccessibleForFree":true}'
t=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+ld+'</script>',t,1,flags=re.S)
# hero
a=t.index('<section class="acts-hero">');b=t.index('<section class="acts-section">',a)
hero=f'''<section class="acts-hero"><div class="wrap acts-hero-grid"><div><div class="eyebrow">FREE MONOGRAPH · THE TRINITY</div><h1>One God, Three Persons</h1><p class="acts-subtitle">{SUB}</p><p class="acts-lead">Scripture says there is one God, and it calls the Father, the Son and the Holy Spirit each God while keeping the three distinct. This monograph makes the case that these statements belong together, and that the position called the Trinity is the sum of what the passages say. It reads each passage in its own setting, marks how firmly each point is made, and answers six objections.</p>
<div class="acts-meta">21 pages · PDF · Alexander S. Marien</div>
<div class="acts-actions"><a class="acts-action" href="pdf-viewer.html?f={PDF}" target="_blank" rel="noopener" onclick="if(window.open(this.href,'_blank')){{return false}}">Read or Download the PDF</a><a class="acts-action secondary" href="#reading-paths">Explore Related Reading</a></div></div>
<figure class="acts-preview"><a href="pdf-viewer.html?f={PDF}" target="_blank" rel="noopener" aria-label="Open the free monograph PDF" onclick="if(window.open(this.href,'_blank')){{return false}}"><picture><source srcset="assets/{SLUG}-cover.webp" type="image/webp"><img src="assets/{SLUG}-cover.jpg" alt="Cover of One God, Three Persons: The Case for the Deity of Christ, by Alexander S. Marien" width="1024" height="1535"></picture></a><figcaption>Open the PDF to read the complete monograph</figcaption></figure></div></section>
'''
t=t[:a]+hero+t[b:]
# find section
a=t.index('<section class="acts-section">');b=t.index('<section class="acts-section soft">',a)
find='''<section class="acts-section"><div class="wrap"><div class="eyebrow">WHAT YOU WILL FIND</div><h2>The Case, Passage by Passage</h2><p class="intro">Each section reads its passages in the King James Version, marks every point as Stated, Shown by the context or Inferred, and notes the Greek where it bears on the meaning. The monograph says plainly where the text stops and what it does not say.</p><div class="acts-grid"><article class="acts-card"><h3>One God, spoken of in the plural</h3><p>Deuteronomy 6:4, Isaiah 43–45 and 1 Corinthians 8:4–6 on one God, and the plural speech of Genesis 1:26, 3:22, 11:7 and Isaiah 6:8, each read for what it does and does not establish.</p></article><article class="acts-card"><h3>The Father, the Son and the Spirit</h3><p>The Father called God, the Son called God, and the Holy Spirit lied to, grieved and resisted: the Spirit shown as God and as a person, in the verses themselves.</p></article><article class="acts-card"><h3>The three together, and six objections</h3><p>Matthew 3:16–17, 2 Corinthians 13:14 and Ephesians 4:4–6, then replies to Oneness, Arian, Jehovah’s Witness and Christadelphian objections.</p></article></div></div></section>
'''
t=t[:a]+find+t[b:]
# how to use
a=t.index('<section class="acts-section soft">');b=t.index('<section class="acts-section cream"',a)
how='''<section class="acts-section soft"><div class="wrap"><div class="eyebrow">HOW TO USE THE MONOGRAPH</div><h2>Read the Argument, Then Test It</h2><div class="acts-steps"><div class="acts-step"><strong>1 · Start with the question</strong><p>The first section states the argument plainly, so you can test each passage as it is laid out.</p></div><div class="acts-step"><strong>2 · Check the passages</strong><p>Every Scripture table gives the KJV text beside what to observe. Keep your Bible open to the chapter.</p></div><div class="acts-step"><strong>3 · Weigh the marks and the limits</strong><p>Notice which points the text states, which its context shows and which are inferred, and read the section on what the passages do not say.</p></div></div></div></section>
'''
t=t[:a]+how+t[b:]
# related reading
a=t.index('<section class="acts-section cream"');b=t.index('<section class="acts-section">',a+10)
rel='''<section class="acts-section cream" id="reading-paths"><div class="wrap"><div class="eyebrow">CONTINUE YOUR STUDY</div><h2>Related Reading</h2><p class="intro">Each of these takes up a neighbouring question.</p><div class="acts-grid"><article class="acts-card"><h3>Is Jesus God?</h3><p><em>Who Do You Say That I Am?</em> (free) makes the case for the deity of Christ from His own words, His hearers, Hebrews and the prophets, which this monograph summarizes in one section.</p><a href="who-do-you-say-that-i-am.html">Read the monograph →</a></article><article class="acts-card"><h3>Who is Christ in Paul’s letters?</h3><p>Pauline Doctrine Series, Volume 3, <em>The Person of Christ in Paul</em>, reads Paul’s sayings on who Christ is, which this monograph leaves to it.</p><a href="commentary-pauline-03-the-person-of-christ-in-paul.html">Explore the volume →</a></article><article class="acts-card"><h3>Is the “Everlasting Father” God the Father?</h3><p>Reader Questions, Volume 1, question 10, answers the Isaiah 9:6 title.</p><a href="reader-questions-v1-q10-everlasting-father-isaiah-9-6-god-father.html">Read the answer →</a></article></div><p class="intro" style="margin-top:24px">Further routes: the <a href="packet-john.html">Bible Book Companion on John</a>, the <a href="packet-matthew.html">Bible Book Companion on Matthew</a> and the <a href="packet-hebrews.html">Bible Book Companion on Hebrews</a>; <a href="cults-and-world-religions.html">Cults and World Religions</a>, which sets the groups behind the objections beside the biblical baseline.</p></div></section>
'''
t=t[:a]+rel+t[b:]
open(SLUG+'.html','w',encoding='utf-8').write(t)
print('wrote',len(t))
