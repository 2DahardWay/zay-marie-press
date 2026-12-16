"""Generates who-do-you-say-that-i-am.html from the How Jesus Rightly Divided page template. Run from the repo root:
python3 -I build-tools/deity-monograph/gen_page.py"""
import re
t=open('how-jesus-rightly-divided-the-bible.html',encoding='utf-8').read()
SLUG='who-do-you-say-that-i-am'
TITLE='Who Do You Say That I Am? — Free Monograph | Zay-Marie Press'
DESC='A free monograph making the case for the deity of Christ from the Lord’s own words, John, the Synoptic Gospels, Hebrews and the prophets, with the KJV text and the Greek where it bears on the point.'
SUB='The Case for the Deity of Christ from His Own Words, His Hearers, Hebrews and the Prophets'
PDF='assets/Who_Do_You_Say_That_I_Am.pdf'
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
ld='{"@context":"https://schema.org","@type":"CreativeWork","name":"Who Do You Say That I Am?","alternateName":"'+SUB+'","author":{"@type":"Person","name":"Alexander S. Marien"},"publisher":{"@type":"Organization","name":"Zay-Marie Press"},"description":"'+DESC+'","image":"https://zaymariepress.com/assets/'+SLUG+'-cover.jpg","url":"https://zaymariepress.com/'+SLUG+'.html","inLanguage":"en","isAccessibleForFree":true}'
t=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+ld+'</script>',t,1,flags=re.S)
# hero
a=t.index('<section class="acts-hero">');b=t.index('<section class="acts-section">',a)
hero=f'''<section class="acts-hero"><div class="wrap acts-hero-grid"><div><div class="eyebrow">FREE MONOGRAPH · THE DEITY OF CHRIST</div><h1>Who Do You Say That I Am?</h1><p class="acts-subtitle">{SUB}</p><p class="acts-lead">The Lord asked His disciples, “But whom say ye that I am?” This monograph makes a case: that Jesus Christ is God, eternal and divine, the Creator, worthy of the worship that belongs to God alone. It argues from the Lord’s own claims, from what those who knew Him said, from Hebrews and from the names the prophets gave the coming King, reading each passage in its own setting.</p>
<div class="acts-meta">20 pages · PDF · Alexander S. Marien</div>
<div class="acts-actions"><a class="acts-action" href="pdf-viewer.html?f={PDF}" target="_blank" rel="noopener" onclick="if(window.open(this.href,'_blank')){{return false}}">Read or Download the PDF</a><a class="acts-action secondary" href="#reading-paths">Explore Related Reading</a></div></div>
<figure class="acts-preview"><a href="pdf-viewer.html?f={PDF}" target="_blank" rel="noopener" aria-label="Open the free monograph PDF" onclick="if(window.open(this.href,'_blank')){{return false}}"><picture><source srcset="assets/{SLUG}-cover.webp" type="image/webp"><img src="assets/{SLUG}-cover.jpg" alt="Cover of Who Do You Say That I Am?: The Case for the Deity of Christ, by Alexander S. Marien" width="1024" height="1535"></picture></a><figcaption>Open the PDF to read the complete monograph</figcaption></figure></div></section>
'''
t=t[:a]+hero+t[b:]
# find section
a=t.index('<section class="acts-section">');b=t.index('<section class="acts-section soft">',a)
find='''<section class="acts-section"><div class="wrap"><div class="eyebrow">WHAT YOU WILL FIND</div><h2>The Case, Passage by Passage</h2><p class="intro">Each section reads its passages in the King James Version, marks every point as Stated, Shown by the context or Inferred, and notes the Greek where it bears on the meaning. The monograph says plainly where the text stops and what it does not say.</p><div class="acts-grid"><article class="acts-card"><h3>The Lord’s own claims</h3><p>“Before Abraham was, I am” (John 8:58); “I and my Father are one” (John 10:30); the authority to forgive sins (Mark 2); and the answer before the high priest (Mark 14).</p></article><article class="acts-card"><h3>What those who knew Him said and did</h3><p>The Word who was God (John 1:1), Thomas’s “My Lord and my God” (John 20:28), and the worship offered to Him, set beside Peter and the angel who refused it.</p></article><article class="acts-card"><h3>Hebrews and the prophets</h3><p>The Son above the angels (Hebrews 1), the Lord passages applied to Him, and Isaiah 9:6, Micah 5:2 and Psalms 45 and 110, each read in its own setting.</p></article></div></div></section>
'''
t=t[:a]+find+t[b:]
# how to use
a=t.index('<section class="acts-section soft">');b=t.index('<section class="acts-section cream"',a)
how='''<section class="acts-section soft"><div class="wrap"><div class="eyebrow">HOW TO USE THE MONOGRAPH</div><h2>Read the Argument, Then Test It</h2><div class="acts-steps"><div class="acts-step"><strong>1 · Start with the question</strong><p>The first section states the argument plainly, so you can test each passage as it is laid out.</p></div><div class="acts-step"><strong>2 · Check the passages</strong><p>Every Scripture table gives the KJV text beside what to observe. Keep your Bible open to the chapter.</p></div><div class="acts-step"><strong>3 · Weigh the marks and the limits</strong><p>Notice which points the text states, which its context shows and which are inferred, and read the section on what the passages do not say.</p></div></div></div></section>
'''
t=t[:a]+how+t[b:]
# related reading
a=t.index('<section class="acts-section cream"');b=t.index('<section class="acts-section">',a+10)
rel='''<section class="acts-section cream" id="reading-paths"><div class="wrap"><div class="eyebrow">CONTINUE YOUR STUDY</div><h2>Related Reading</h2><p class="intro">Each of these takes up a neighbouring question.</p><div class="acts-grid"><article class="acts-card"><h3>Who is Christ in Paul’s letters?</h3><p>Pauline Doctrine Series, Volume 3, <em>The Person of Christ in Paul</em>, reads Paul’s sayings on who Christ is in Philippians, Colossians, 1 Timothy, Titus and Romans, which this monograph leaves to it.</p><a href="commentary-pauline-03-the-person-of-christ-in-paul.html">Explore the volume →</a></article><article class="acts-card"><h3>What does Isaiah 7:14 say in its own setting?</h3><p>Study 63, <em>Isaiah 7:13–16</em>, reads the sign given to the house of David, the passage Matthew applies to Jesus in Matthew 1:23.</p><a href="study-63-isaiah-7-13-16.html">Explore the study →</a></article><article class="acts-card"><h3>Is the “Everlasting Father” God the Father?</h3><p>Reader Questions, Volume 1, question 10, answers the Isaiah 9:6 title this monograph cites.</p><a href="reader-questions-v1-q10-everlasting-father-isaiah-9-6-god-father.html">Read the answer →</a></article></div><p class="intro" style="margin-top:24px">Further routes: the <a href="packet-john.html">Bible Book Companion on John</a> and the <a href="packet-hebrews.html">Bible Book Companion on Hebrews</a> set out those books’ key passages; <a href="how-jesus-rightly-divided-the-bible.html">How Jesus Rightly Divided the Bible</a> reads the Lord’s own handling of Scripture; and <a href="cults-and-world-religions.html">Cults and World Religions</a> sets the groups that deny His deity beside the biblical baseline.</p></div></section>
'''
t=t[:a]+rel+t[b:]
open(SLUG+'.html','w',encoding='utf-8').write(t)
print('wrote',len(t))
