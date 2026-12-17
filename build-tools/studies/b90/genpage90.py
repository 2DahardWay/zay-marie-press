"""Generate study-90-the-first-day.html from the Study 89 page by segment replacement (run from the repo root)."""
import re
SRC='study-89-the-twelve-tribes-why-the-lists-differ.html'; DST='study-90-the-first-day.html'
s=open(SRC,encoding='utf-8').read()
def sub(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
DESC='Study 90 reports what Paul, the churches he founded and the early writers record about the first day of the week, dating each source three ways and keeping a first-day gathering, Sunday rest and a claim of Sabbath transfer apart. Preview the 15-page digital study.'
old=re.search(r'<meta name="description" content="([^"]*)"',s).group(1)
s=s.replace(old,DESC)
s=s.replace('The Twelve Tribes | Zay-Marie Press','The First Day | Zay-Marie Press')
s=s.replace('study-89-the-twelve-tribes-why-the-lists-differ.html','study-90-the-first-day.html').replace('study-89-','study-90-').replace('share-study-89','share-study-90').replace('#study-89','#study-90')
sub('"name":"The Twelve Tribes"','"inLanguage"','"name":"The First Day","alternativeName":"What the Sources Record from Paul to the Fourth Century","author":{"@type":"Person","name":"Alexander S. Marien"},"publisher":{"@type":"Organization","name":"Zay-Marie Press"},"description":"A study of what Paul, the churches he founded and the early writers record about the first day of the week, dating each source three ways and keeping a first-day gathering, Sunday rest and a claim of Sabbath transfer apart.","image":"https://zaymariepress.com/assets/study-90-cover.jpg","url":"https://zaymariepress.com/study-90-the-first-day.html",')
s=s.replace('"position":89','"position":90').replace('"numberOfPages":21','"numberOfPages":15').replace('"availability":"https://schema.org/InStock"','"availability":"https://schema.org/PreOrder"')
s=s.replace('STUDY 89 · DIGITAL STUDY','STUDY 90 · DIGITAL STUDY')
s=s.replace('<h1>The Twelve Tribes</h1>','<h1>The First Day</h1>').replace('alt="The Twelve Tribes cover"','alt="The First Day cover"')
sub('<p class="detail-subtitle">','<div class="detail-buyline">','<p class="detail-subtitle">What the Sources Record from Paul to the Fourth Century</p><p class="detail-kicker">What do the surviving sources record about the first day of the week, from Paul and the churches he founded to the fourth century, and what does each say about gathering, rest and the Sabbath?</p><p class="detail-copy">Christians gather on Sunday, and many readers assume that Scripture says why. This study sets the New Testament texts beside the earliest writers and the fourth-century laws and councils, and asks what each one actually states: a day named, a reason given, a rest commanded or a Sabbath said to have moved.</p><p class="detail-copy">Each source is dated three ways (the event, its composition and its earliest manuscript), and its words are attributed to its author. Paul’s synagogue reasoning, his recorded practices, his churches’ gatherings and his instructions to Gentile churches are kept apart.</p>')
s=s.replace('Digital PDF · 21 Pages','Digital PDF · 15 Pages')
s=re.sub(r'<a class="detail-button" href="https://shop\.zaymariepress\.com/buy\?s=1&amp;cart_links%5B%5D=U29NJ[^"]*"[^>]*>Buy Now</a>','<span class="detail-format">Checkout Coming Soon</span>',s)
ABOUT='''<h2>Read Each Source in Its Own Setting First</h2><p class="lead">You will read what Luke records of Paul in the synagogues and at Troas, Paul’s instruction at 1 Corinthians 16:1–2, the other New Testament texts that name the first day, and then the early writers in the order they wrote: the Didache, Pliny, Ignatius, the Epistle of Barnabas, Justin, Tertullian, Clement, Origen, Eusebius, and the fourth-century laws and councils. Each source is read in its own setting before it is compared with another, and where a text or date is disputed the study says so and does not choose.</p><p class="lead">Readers who already own Study 78 (The Sabbath and Its Meanings), Study 47 (Giving Under Grace) or Study 38 (Why Acts Is Not a Universal Experience Manual) will recognize adjoining ground. Study 78 reads the Sabbath passages of Scripture, including Romans 14, Galatians 4 and Colossians 2, and this study does not read them again; Study 47 reads Paul’s teaching on giving, while this study reads only the day that 1 Corinthians 16:2 names; Study 38 tests when an event in Acts becomes a rule, and this study reports Acts 20:7 without drawing one. The question this study alone answers: what do the surviving sources record about the first day of the week, and what does each say about gathering, rest and the Sabbath?</p>
'''
sub('<h2>Read Each List in Its Own Chapter First</h2>','<div class="study-distinction">',ABOUT)
rel='''<div class="study-distinction"><h3>Related Reading</h3><div class="rel-cols"><div class="rel-stack"><div class="rel-col o1"><h4>Digital Studies</h4><p><a href="study-78-the-sabbath-and-its-meanings.html">Study 78 — The Sabbath and Its Meanings</a> Read every passage that names the Sabbath, including Romans 14, Galatians 4 and Colossians 2; Study 90 reports what the later sources say about the first day and does not read those passages again.</p><p><a href="study-47-giving-under-grace.html">Study 47 — Giving Under Grace</a> Read Paul’s teaching on giving; Study 90 reads only the day that 1 Corinthians 16:2 names for setting something aside.</p><p><a href="study-38-why-acts-is-not-a-universal-experience-manual.html">Study 38 — Why Acts Is Not a Universal Experience Manual</a> Test when an event in Acts teaches without becoming a rule; Study 90 reports the Troas gathering of Acts 20:7 and draws no rule from it.</p></div></div><div class="rel-stack"><div class="rel-col o2"><h4>Commentary Series</h4><p><a href="commentary-acts-03-paul-called-and-sent.html">Acts Commentary Series, Volume 3 — Paul Called and Sent</a> Argues Paul’s calling and sending in Acts 9, 13, 22 and 26; Study 90 reports his synagogue reasoning and argues neither his commission nor its place in Acts.</p><p><a href="commentary-acts-05-acts-28-the-close-of-the-book.html">Acts Commentary Series, Volume 5 — Acts 28: The Close of the Book</a> Argues how Acts closes; Study 90 reads no part of Acts 28 as a statement about a day of worship.</p><p><a href="commentary-pauline-04-the-assembly-in-order.html">Pauline Doctrine Series, Volume 4 — The Assembly in Order</a> Argues the order of the assembly in 1 Corinthians 11 and 14; Study 90 reports those gatherings, which name no day, and argues no order.</p></div></div></div><p class="connection-guide-link"><a href="study-connections.html#study-90">Explore the full connection guide for Study 90 →</a></p></div>
'''
sub('<div class="study-distinction"><h3>Related Reading</h3>','<div class="eyebrow">WHAT YOU’LL STUDY</div>',rel)
s=s.replace('<h2>Compare the Lists, Then Ask Why</h2>','<h2>Date the Source, Then Read What It Says</h2>')
pts=[('Four Claims Kept Apart','Separate a first-day gathering, Sunday observance, Sunday rest and a claim that the Sabbath was transferred.'),
('Four Kinds of Evidence About Paul','Read Paul’s synagogue reasoning, his recorded personal practices, his churches’ gatherings and his instructions to Gentile churches as four different kinds of evidence.'),
('Three Dates for Every Source','Date each source three ways: when the event occurred, when the source was composed and when its earliest manuscript was produced.'),
('Wording, Translation and Text','Weigh a source’s wording, translation and textual history before treating it as evidence for a day.'),
('Statement, Reason and Silence','Compare what each writer explicitly says with the reason he gives and with what he leaves unsaid.'),
('Testing an Origin','Test a proposed origin of Sunday worship against the sources without adding a cause they do not state.')]
h=''.join(f'<div class="study-point"><h3>{a}</h3><p>{b}</p></div>' for a,b in pts)
sub('<div class="study-points">','</div>\n<div class="eyebrow">KEY SCRIPTURES','<div class="study-points">'+h)
cards=[('Acts 13:14–16, 42–44','Paul and Barnabas in the synagogue at Pisidian Antioch on the sabbath, and the request to hear these words “the next sabbath.”'),
('Acts 17:2; 18:4','Paul reasoning in the synagogue “as his manner was,” and “every sabbath,” in Thessalonica and Corinth.'),
('Acts 20:6–12','A seven-day stay at Troas and a gathering “upon the first day of the week” to break bread.'),
('1 Corinthians 16:1–2','The order given to the churches of Galatia and to Corinth about setting something aside on the first day of the week.'),
('Acts 21:23–26; 1 Corinthians 9:19–22','Paul’s vow and purification in Jerusalem, and his own words about becoming “as a Jew.”'),
('Acts 15:28–29; 21:25','The Jerusalem letter to Gentile believers and the four abstentions it names.'),
('John 20:19, 26','An appearance on the evening of “the first day of the week,” and a second “after eight days.”'),
('Revelation 1:10','The single use in the New Testament of the expression “the Lord’s day.”')]
def slug(t): return 'sc-'+re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')
h=''.join(f'<div class="scripture-card" id="{slug(a)}"><h3>{a}</h3><p>{b}</p></div>' for a,b in cards)
sub('<div class="scripture-grid">','</div>\n<div class="eyebrow">FROM THE STUDY','<div class="scripture-grid">'+h)
s=s.replace('<h2>A Rule for Reading This Subject</h2>','<h2>Four Claims Kept Apart</h2>')
sub('<blockquote>','</div>\n<div class="eyebrow">A LOOK INSIDE','<blockquote>A first-day gathering is a record that believers met on the first day of the week. Sunday observance is the regular keeping of that day. Sunday rest is abstaining from work or business on it. A claim of Sabbath transfer is a statement that the duties or meaning of the Sabbath passed to another day. A source may speak to one of these and say nothing of the others.</blockquote><p>The study keeps those four claims apart from the first section to the last.</p>')
prev=[(1,'Table of Contents','See the full structure, from Paul and the churches to the fourth century.','Study 90 table of contents'),
(2,'What You Will Learn','See the study’s scope and reading procedure.','Study 90 learning outcomes'),
(3,'How the Sources Are Read','See how the study dates each source three ways and sets out the boundaries that govern the reading.','Study 90 introduction and the opening of the section on Paul and the churches')]
h=''.join(f'<div class="preview-card"><a class="preview-image-link" data-preview-lightbox href="assets/study-90-page-{n}.jpg"><img loading="lazy" decoding="async" src="assets/study-90-page-{n}.jpg" alt="{alt}"></a><div class="page-no">Interior Page {n}</div><h3>{t}</h3><p>{d}</p></div>' for n,t,d,alt in prev)
sub('<div class="preview-grid">','</div>\n<div class="eyebrow">WHAT’S INCLUDED','<div class="preview-grid">'+h)
s=s.replace('A Focused Study of Every List of the Tribes, Side by Side','A Focused Study of the Sources on the First Day, in Order')
s=s.replace('<h3>21-Page Digital PDF</h3><p>Approved cover and 20-page numbered interior.</p>','<h3>15-Page Digital PDF</h3><p>Approved cover and 14-page numbered interior.</p>')
s=re.sub(r'<h3>7 Teaching Sections</h3><p>[^<]*</p>','<h3>6 Teaching Sections</h3><p>A chronological walk from Paul and the churches to the fourth-century laws and councils.</p>',s)
s=s.replace('<h3>KJV Tables</h3><p>Tables setting out the key passages for observation.</p>','<h3>KJV and Source Tables</h3><p>Tables setting out the key passages and a comparison of the sources.</p>')
s=s.replace('<h2>The Twelve Tribes</h2><p>21-page','<h2>The First Day</h2><p>15-page')
s=re.sub(r'<a class="detail-button" href="https://shop\.zaymariepress\.com/buy\?s=1&amp;cart_links%5B%5D=U29NJ[^"]*"[^>]*>Buy Now</a>','<span class="detail-format">Checkout Coming Soon</span>',s)
open(DST,'w',encoding='utf-8').write(s)
bad=[w for w in ['Twelve','tribes','Tribes','study-89','Study 89','21 Pages','21-page','U29NJ','Framework','PAM','firewall','packet'] if w in s]
print('leftovers:',bad)
