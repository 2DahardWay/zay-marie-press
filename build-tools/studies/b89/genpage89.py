"""Generate study-89-the-twelve-tribes-why-the-lists-differ.html from the Study 88 page by segment replacement (run from repo root)."""
import re
SRC='study-88-unequally-yoked.html'; DST='study-89-the-twelve-tribes-why-the-lists-differ.html'
s=open(SRC,encoding='utf-8').read()
def sub(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
DESC='Study 89 sets the Bible’s lists of Israel’s twelve tribes side by side and reads each in its own chapter, separating what a passage itself says about a difference, what Scripture elsewhere records, and where the text gives no reason. Preview the 21-page digital study.'
old=re.search(r'<meta name="description" content="([^"]*)"',s).group(1)
s=s.replace(old,DESC)
s=s.replace('Unequally Yoked | Zay-Marie Press','The Twelve Tribes | Zay-Marie Press')
s=s.replace('study-88-unequally-yoked.html','study-89-the-twelve-tribes-why-the-lists-differ.html').replace('study-88-','study-89-').replace('share-study-88','share-study-89').replace('#study-88','#study-89')
SUB='How the Bible Lists Israel’s Tribes, and What the Text Says About Why'
sub('"name":"Unequally Yoked"','"inLanguage"','"name":"The Twelve Tribes","alternativeName":"Why the Lists Differ: '+SUB+'","author":{"@type":"Person","name":"Alexander S. Marien"},"publisher":{"@type":"Organization","name":"Zay-Marie Press"},"description":"The Bible’s lists of Israel’s twelve tribes do not agree in names or order. This study reads each list in its own chapter and separates what the passage says, what Scripture elsewhere records, and where the text gives no reason.","image":"https://zaymariepress.com/assets/study-89-cover.jpg","url":"https://zaymariepress.com/study-89-the-twelve-tribes-why-the-lists-differ.html",')
s=s.replace('"position":88','"position":89').replace('"numberOfPages":15','"numberOfPages":21')
s=s.replace('STUDY 88 · DIGITAL STUDY','STUDY 89 · DIGITAL STUDY')
s=s.replace('<h1>Unequally Yoked</h1>','<h1>The Twelve Tribes</h1>').replace('alt="Unequally Yoked cover"','alt="The Twelve Tribes cover"')
sub('<p class="detail-subtitle">','<div class="detail-buyline">','<p class="detail-subtitle">Why the Lists Differ</p><p class="detail-kicker">How do the Bible’s lists of Israel’s twelve tribes differ from one another, and what does the text itself say about why?</p><p class="detail-copy">Genesis, Numbers, Deuteronomy, Joshua, Chronicles, Ezekiel and Revelation all list the tribes of Israel, and no two lists match. Levi is present in one and absent in the next, Joseph becomes Ephraim and Manasseh, and some tribes are left unnamed. Readers are left to guess whether the differences are errors, or have reasons.</p><p class="detail-copy">This study sets the lists side by side and reads each in the chapter where it stands. It keeps three answers to “why?” apart: what the passage itself says, what Scripture elsewhere records that bears on the difference, and where the text gives no reason at all.</p>')
s=s.replace('Digital PDF · 15 Pages','Digital PDF · 21 Pages')
ABOUT='''<h2>Read Each List in Its Own Chapter First</h2><p class="lead">You will read the lists as the passages give them, from Genesis 29–35 and 46 through Numbers 1, 2, 13, 26 and 34, Deuteronomy 27 and 33, Joshua, Judges 5 and 1 Chronicles 2–8 and 27, to Ezekiel 48 and Revelation 7. Each list is read for its own purpose (a birth record, a blessing, a census, a camp, a land division, a genealogy, a vision) before it is compared with another, and each difference is tested against what the text states and what it leaves unsaid.</p><p class="lead">Readers who already own Study 23 (The 144,000), Study 87 (The Last Days), Study 71 (The Genealogies of Jesus) or Study 9 (The Remnant) will recognize adjoining ground. Study 23 reads who the sealed of Revelation 7 are and what Revelation 7 and 14 say of them, while this study compares the names only; Study 87 traces the phrase “the last days,” and this study reads Genesis 49 for names and order only; Study 71 reads the genealogies of Jesus, and this study does not follow any line of descent; Study 9 reads the remnant theme, and this study does not. The question this study alone answers: how do the lists of the twelve tribes differ, and what does the text itself say about why?</p>
'''
sub('<h2>Keep the Command, the Quotation','<div class="study-distinction">',ABOUT)
rel='''<div class="study-distinction"><h3>Related Reading</h3><div class="rel-cols"><div class="rel-stack"><div class="rel-col o1"><h4>Digital Studies</h4><p><a href="study-23-the-144000.html">Study 23 — The 144,000</a> Read who the sealed of Revelation 7 are and what Revelation 7 and 14 say of them; Study 89 compares the names only.</p><p><a href="study-87-the-last-days.html">Study 87 — The Last Days</a> Trace the phrase “the last days,” including Genesis 49:1; Study 89 reads Genesis 49 for names and order only.</p><p><a href="study-71-the-genealogies-of-jesus.html">Study 71 — The Genealogies of Jesus</a> Read the genealogies of Jesus in Matthew and Luke; Study 89 follows no line of descent.</p></div></div><div class="rel-stack"><div class="rel-col o2"><h4>Commentary Series</h4><p><a href="commentary-identity-02-the-remnant.html">Prophetic Identity Commentary Series, Volume 2 — The Remnant</a> Argues the remnant as Scripture presents it; Study 89 compares the tribe lists and does not argue the remnant.</p><p><a href="commentary-typology-03-priesthood-typology.html">Typology Commentary Series, Volume 3 — Priesthood Typology</a> Argues the priesthood in Israel’s Scriptures; Study 89 reports where Levi is set apart and does not argue the priesthood.</p><p><a href="commentary-prophecy-mystery-03-the-kingdom-program.html">Prophecy &amp; Mystery Commentary Series, Volume 3 — The Kingdom Program</a> Argues the kingdom promised to Israel; Study 89 reads the tribal allotments of Ezekiel 48 as a list and does not argue the kingdom.</p></div></div></div><p class="connection-guide-link"><a href="study-connections.html#study-89">Explore the full connection guide for Study 89 →</a></p></div>
'''
sub('<div class="study-distinction">','<div class="eyebrow">WHAT YOU’LL STUDY</div>',rel)
s=s.replace('<h2>Follow Command, Quotation and Application</h2>','<h2>Compare the Lists, Then Ask Why</h2>')
pts=[('The Lists Compared','Compare the tribe lists of Genesis, Numbers, Deuteronomy, Joshua, Judges, Chronicles, Ezekiel and Revelation name by name and order by order.'),
('How Each List Reaches Twelve','Trace how each passage reaches the number twelve and note which names it uses to get there.'),
('Where the Text States a Reason','Locate the places where the text itself states why a tribe is placed, counted or left out.'),
('Three Kinds of “Why”','Separate a reason the passage states, relevant context elsewhere in Scripture, and a silence the text leaves.'),
('Each List in Its Own Chapter','Read each list for its own purpose before comparing it with another.'),
('Testing an Explanation','Test an explanation offered for a difference against the passages, without adding to what they say.')]
h=''.join(f'<div class="study-point"><h3>{a}</h3><p>{b}</p></div>' for a,b in pts)
sub('<div class="study-points">','</div>\n<div class="eyebrow">KEY SCRIPTURES','<div class="study-points">'+h)
cards=[('Genesis 35:22–26','“Now the sons of Jacob were twelve,” followed by the sons grouped by their mothers.'),
('Genesis 49:28','“All these are the twelve tribes of Israel,” closing Jacob’s blessing of his sons.'),
('Numbers 1:20–47','The census of those able to go to war, with Levi not numbered among the tribes.'),
('Numbers 2:3–31','The camp arranged by standards on four sides, with the Levites “in the midst of the camp.”'),
('Deuteronomy 33:6–25','Moses’ blessing of the tribes before his death, in which one tribe is not named.'),
('Joshua 14:3–4','“The children of Joseph were two tribes, Manasseh and Ephraim,” and the Levites receive no land share.'),
('Ezekiel 48:1–7, 23–29','The tribal portions in the restored land, in an order that follows none of the earlier lists.'),
('Revelation 7:4–8','The sealed of the twelve tribes, with Joseph and Manasseh named and Dan and Ephraim not named.')]
def slug(t): return 'sc-'+re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')
h=''.join(f'<div class="scripture-card" id="{slug(a)}"><h3>{a}</h3><p>{b}</p></div>' for a,b in cards)
sub('<div class="scripture-grid">','</div>\n<div class="eyebrow">FROM THE STUDY','<div class="scripture-grid">'+h)
sub('<blockquote>','</div>\n<div class="eyebrow">A LOOK INSIDE','<blockquote>The question “why?” can receive three different kinds of answer: the passage itself explains, broader Scripture supplies context, or Scripture records the difference without a definite reason. Keep the three apart in your notes as you read.</blockquote><p>The study keeps those three answers apart from the first section to the last.</p>')
prev=[(1,'Table of Contents','See the full structure and the passages examined.','Study 89 table of contents'),
(2,'What You Will Learn','See the study’s scope and reading procedure.','Study 89 learning outcomes'),
(3,'The Lists Side by Side','See how the study sets the lists in KJV tables, in the order each passage gives them, with what to observe.','Study 89 tribe lists of Genesis and Exodus in a table')]
h=''.join(f'<div class="preview-card"><a class="preview-image-link" data-preview-lightbox href="assets/study-89-page-{n}.jpg"><img loading="lazy" decoding="async" src="assets/study-89-page-{n}.jpg" alt="{alt}"></a><div class="page-no">Interior Page {n}</div><h3>{t}</h3><p>{d}</p></div>' for n,t,d,alt in prev)
sub('<div class="preview-grid">','</div>\n<div class="eyebrow">WHAT’S INCLUDED','<div class="preview-grid">'+h)
s=s.replace('A Focused Study of One Passage, Verse by Verse','A Focused Study of Every List of the Tribes, Side by Side')
s=s.replace('<h3>15-Page Digital PDF</h3><p>Approved cover and 14-page numbered interior.</p>','<h3>21-Page Digital PDF</h3><p>Approved cover and 20-page numbered interior.</p>')
s=re.sub(r'<h3>7 Teaching Sections</h3><p>[^<]*</p>','<h3>7 Teaching Sections</h3><p>A text-driven walk from the lists side by side to the tribes of Ezekiel 48 and Revelation 7.</p>',s)
s=s.replace('<h2>Unequally Yoked</h2><p>15-page','<h2>The Twelve Tribes</h2><p>21-page')
s=re.sub(r'<a class="detail-button" href="https://shop\.zaymariepress\.com/buy\?s=1&amp;cart_links%5B%5D=kTbQe[^"]*"[^>]*>Buy Now</a>','<span class="detail-format">Checkout Coming Soon</span>',s)  # no Payhip product yet for Study 89
open(DST,'w',encoding='utf-8').write(s)
bad=[w for w in ['Unequally','2 Corinthians','Study 88','study-88','15 Pages','15-page','Paul commands','Framework','PAM','firewall','packet'] if w in s]
print('leftovers:',bad)
