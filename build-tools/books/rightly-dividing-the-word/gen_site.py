#!/usr/bin/env python3
"""Generate the Rightly Dividing the Word journal page and its Books-page block.
Run from the repo root: python3 build-tools/books/rightly-dividing-the-word/gen_site.py"""
import re, json
from PIL import Image
SLUG='rightly-dividing-the-word'
URL='https://zaymariepress.com/%s.html'%SLUG
TITLE='Rightly Dividing the Word'
SUB='A 90-Study Guided Journal Through Prophecy, the Acts Overlap, and the Mystery'
DESC=('Rightly Dividing the Word by Alexander S. Marien: a 90-study guided journal for examining Scripture through context, '
      'audience, textual evidence and careful doctrinal placement. Paperback, 248 pages, 8 × 10 in, from Zay-Marie Press.')
ISBN='979-8-9978856-6-3'
# --- cover images from the provisional wrap (front panel only; spine does not affect it)
w=Image.open('/tmp/bc/wrap_nobleedmarks.png').convert('RGB')
front=w.crop((2612,38,5012,3037)).resize((1024,1280),Image.LANCZOS)
front.save('assets/%s-front-cover.jpg'%SLUG,quality=90,optimize=True)
front.save('assets/%s-front-cover.webp'%SLUG,quality=86)
COV='assets/%s-front-cover.webp'%SLUG
ff=open('full-framework.html',encoding='utf-8').read()
import re as _re
st=[m.start() for m in _re.finditer('<style',ff)]; en=[m.end() for m in _re.finditer('</style>',ff)]
head_css=ff[st[0]:en[0]]+ff[st[1]:en[1]]
css_start=st[0]
foot=ff[ff.index('</main>'):]
# lightbox image + alt
foot=foot.replace('The Full Framework book cover, enlarged','%s book cover, enlarged'%TITLE).replace('assets/full-framework-front-cover.webp',COV)
ld={"@context":"https://schema.org","@type":"Book","name":TITLE,"alternativeName":SUB,
 "author":{"@type":"Person","name":"Alexander S. Marien"},"publisher":{"@type":"Organization","name":"Zay-Marie Press"},
 "description":DESC,"image":"https://zaymariepress.com/"+'assets/%s-front-cover.jpg'%SLUG,"url":URL,"inLanguage":"en",
 "numberOfPages":248,"bookFormat":"https://schema.org/Paperback","isbn":ISBN.replace('-',''),
 "offers":{"@type":"Offer","price":"24.99","priceCurrency":"USD","availability":"https://schema.org/ComingSoon","url":URL}}
head=('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"/><meta content="width=device-width,initial-scale=1" name="viewport"/>'
 '<title>%s — Zay-Marie Press</title><link href="styles.css" rel="stylesheet"/><link href="interior-hero.css" rel="stylesheet"/>'
 '<link href="assets/zay-marie-press-favicon.png" rel="icon" type="image/png"/><meta content="%s" name="description"/>'
 '<link href="%s" rel="canonical"/><script type="application/ld+json">%s</script>'%(TITLE,DESC,URL,json.dumps(ld,ensure_ascii=False,separators=(',',':'))))
extra_css='''<style>
.rdw-steps{counter-reset:s;list-style:none;margin:30px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.rdw-steps li{border:1px solid var(--line);background:#fff;padding:20px 22px 22px;line-height:1.6;position:relative;border-top:4px solid var(--gold)}
.rdw-steps li:before{counter-increment:s;content:"STEP 0" counter(s);display:block;font:700 .72rem Arial,sans-serif;letter-spacing:.14em;color:var(--gold);margin-bottom:6px}
.rdw-steps strong{color:var(--green);display:block;margin-bottom:4px;font-size:1.08rem}
.rdw-part-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:30px}
.rdw-part{border:1px solid var(--line);background:#fff;padding:24px 24px 26px;border-top:4px solid var(--green)}
.rdw-part .ff-program-kicker{display:block;font:700 .74rem Arial,sans-serif;letter-spacing:.14em;color:var(--gold);margin-bottom:6px}
.rdw-part h3{margin:0 0 8px;color:var(--green);font-size:1.22rem}.rdw-part p{margin:0 0 8px;line-height:1.6}
.rdw-part ul{margin:8px 0 0;padding-left:1.1em;line-height:1.6}
@media(max-width:820px){.rdw-steps{grid-template-columns:1fr}.rdw-part-grid{grid-template-columns:1fr}}
.while-wait .wait-grid{grid-template-columns:repeat(3,minmax(0,1fr))}@media(max-width:820px){.while-wait .wait-grid{grid-template-columns:1fr}}
.rdw-cover .cover{width:100%%;max-width:390px;height:auto}
</style>'''
ogs=('<meta property="og:type" content="website"><meta property="og:site_name" content="Zay-Marie Press"><meta property="og:title" content="%s — Zay-Marie Press">'
 '<meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="https://zaymariepress.com/assets/share-site-default.jpg">'
 '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
 '<meta name="twitter:title" content="%s — Zay-Marie Press"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="https://zaymariepress.com/assets/share-site-default.jpg">')%(TITLE,DESC,URL,TITLE,DESC)
nav_start=ff.index('</style>',css_start)  # not used
hdr=ff[ff.index('</head>'):ff.index('<main>')]
print('hdr',len(hdr))
hdr=hdr.replace('</head>','</head>',1)
main='''<main>
<section class="ff-premium-hero"><div class="wrap ff-hero-grid"><div class="ff-cover-column rdw-cover"><button aria-controls="cover-lightbox" aria-expanded="false" aria-label="Enlarge the Rightly Dividing the Word book cover" class="cover-enlarge" data-cover-alt="Rightly Dividing the Word book cover, enlarged" data-cover-src="%(COV)s" type="button"><img alt="Rightly Dividing the Word cover" class="cover" src="%(COV)s" width="1024" height="1280"/></button><div aria-hidden="true" class="ff-cover-rule"></div></div>
<div class="ff-hero-copy"><div class="ff-series-id">GUIDED JOURNAL</div><p class="ff-series-line">Slow down. Observe carefully. Let the passage establish its own boundaries.</p><h1>RIGHTLY DIVIDING THE WORD</h1><p class="ff-subtitle">%(SUB)s</p>
<p class="ff-hook">Context, audience, textual evidence. Then conclusions.</p><p class="ff-audience" style="margin-bottom:14px">A guided journal for examining Scripture through context, audience, textual evidence, cross-references and careful doctrinal placement. Across ninety numbered Studies in three Parts, you identify who is speaking and to whom, record what the passage says, note what it leaves unstated, and only then consider placement, doctrine and response. It gives you a method and room to write, not an answer key.</p>
<p class="ff-author"><strong>Alexander S. Marien</strong></p><p class="ff-facts">248 pages · 8 × 10 in · 90 Studies · Paperback · Scripture references printed, Bible text not</p><p class="ff-audience">Written for Bible readers, teachers and students who want to work through a passage in writing, at their own pace.</p>
<table class="ff-ed-table"><caption class="sr-only">Edition of Rightly Dividing the Word</caption><thead><tr><th scope="col">Edition</th><th scope="col">Price</th></tr></thead><tbody><tr><th scope="row">Paperback</th><td>$24.99</td></tr></tbody></table>
<div class="ff-hero-actions"><span class="ff-status">AVAILABLE FEBRUARY 2027</span><a class="ff-notify" href="#availability">Get notified when it is available</a></div></div></div></section>
<section class="ff-establishes"><div class="wrap"><div class="ff-establishes-intro"><div class="eyebrow">WHAT THIS JOURNAL IS</div><h2>A Method for Reading Carefully</h2><p class="ff-establishes-lead"><em>Rightly Dividing the Word</em> does not give you an answer key or a completed theological chart. It gives you a method, generous writing space, twelve Reviews, three Part Capstones and a Final Capstone, designed to help you build your conclusions from the passages themselves.</p></div>
<div class="ff-pillar-grid"><article class="ff-pillar"><span class="ff-pillar-kicker">90 STUDIES</span><h3>One passage at a time</h3><p>Each of the ninety numbered Studies takes you through a passage or group of passages, one at a time. Complete one Study a day or move at your own pace; the journal is intentionally undated.</p></article>
<article class="ff-pillar"><span class="ff-pillar-kicker">THREE PARTS</span><h3>Prophecy, the Acts Overlap, and the Mystery</h3><p>The Studies move through three Parts, each with its own divider, Reviews and Part Capstone, so the distinctions you learn in one Part carry into the next.</p></article>
<article class="ff-pillar"><span class="ff-pillar-kicker">TWO-PAGE SPREAD</span><h3>Observation on the left, response on the right</h3><p>The left page is for observation; the right page is for the question, the comparison, the placement and your response. You read the passage in a Bible; the journal prints the reference and the space to write.</p></article>
<article class="ff-pillar"><span class="ff-pillar-kicker">EVIDENCE FIRST</span><h3>Conclusions come last</h3><p>Textual silence is part of the evidence. “Need more evidence” is a legitimate answer whenever the passage and its context do not yet support a placement, and the Reviews and Capstones ask you to look back over your own notes.</p></article></div></div></section>
<section class="ff-inside"><div class="wrap"><div class="eyebrow">THE TWO-PAGE PROCESS</div><h2>How Each Study Works</h2><p class="ff-inside-lead">Every Study leads you through the same disciplined sequence, so the habit of careful reading becomes your own.</p>
<ol class="rdw-steps"><li><strong>Identify who is speaking, and to whom</strong>Everything depends on the speaker and the audience, so you settle them first.</li><li><strong>Establish the setting</strong>Place the passage in its own context before you ask what it means.</li><li><strong>Record what the passage actually says</strong>Distinguish quotation from paraphrase, and write the passage’s own words as its own.</li><li><strong>Note what remains unstated</strong>Record what the passage does not say. Silence is part of the evidence.</li><li><strong>Examine a purposeful cross-reference</strong>Compare one chosen passage and see what the comparison does and does not establish.</li><li><strong>Only then consider placement, doctrine and response</strong>Placement comes after the evidence, not before it.</li></ol></div></section>
<section class="ff-programs"><div class="wrap"><div class="ff-programs-head"><div class="eyebrow">THE SHAPE OF THE BOOK</div><h2>Three Parts, Ninety Studies</h2><p>Each Part has thirty Studies, four Reviews and a Part Capstone. A Final Capstone brings the whole journal together.</p></div>
<div class="rdw-part-grid"><article class="rdw-part"><span class="ff-program-kicker">PART ONE · STUDIES 1–30</span><h3>Prophecy: Israel, Covenant, and Kingdom</h3><ul><li>Thirty Studies</li><li>Four Reviews</li><li>Part One Capstone</li></ul></article>
<article class="rdw-part"><span class="ff-program-kicker">PART TWO · STUDIES 31–60</span><h3>The Acts Overlap: Two Programs in View</h3><ul><li>Thirty Studies</li><li>Four Reviews</li><li>Part Two Capstone</li></ul></article>
<article class="rdw-part"><span class="ff-program-kicker">PART THREE · STUDIES 61–90</span><h3>The Mystery: The Body of Christ</h3><ul><li>Thirty Studies</li><li>Four Reviews</li><li>Part Three Capstone</li></ul></article></div></div></section>
<section class="ff-inside"><div class="wrap"><div class="eyebrow">INSIDE THE BOOK</div><h2>Built for Written Study and Repeated Reference</h2><p class="ff-inside-lead">The journal is designed to be written in, returned to and used again, with a directory and indexes at the back.</p>
<div class="ff-inside-grid"><div><strong>90</strong><span>Studies</span><p>Numbered passage studies in three Parts.</p></div><div><strong>12</strong><span>Reviews</span><p>Four in each Part, looking back over your own notes.</p></div><div><strong>4</strong><span>Capstones</span><p>One for each Part and a Final Capstone.</p></div><div><strong>248</strong><span>Pages, 8 × 10 in</span><p>Paperback, with generous writing space.</p></div></div><p class="ff-inside-note">Back matter includes a 90-Study passage directory, a Scripture index and an index of key terms and subjects. Scripture quotations are from the King James Version (KJV).</p></div></section>
<section class="ff-author-strip"><div class="wrap"><div class="ff-author-box"><div aria-hidden="true" class="ff-author-mono">ASM</div><div><div class="eyebrow">ABOUT THE AUTHOR</div><h2>Alexander S. Marien</h2><p class="ff-author-role">Minister · Theologian · Teacher · Author</p><p>Alexander S. Marien is a minister, theologian, teacher and author whose work centers on doctrinal clarity, biblical architecture, and pastoral formation. A seminary graduate with a Master of Divinity (M.Div) and advanced graduate studies in pastoral counseling, he writes with a blend of theological precision and shepherding insight.</p><p><a href="about.html">More about the author →</a></p></div></div></div></section>
<section class="ff-publication" id="availability"><div class="wrap"><div class="ff-publication-panel"><div class="ff-publication-copy"><div class="eyebrow">PUBLICATION STATUS</div><h2>Publication &amp; Availability</h2><p><em>Rightly Dividing the Word</em> is planned for publication in February 2027. Leave your email address below and we will notify you when purchasing becomes available.</p><form action="https://formspree.io/f/myezplwz" class="release-form" id="release-form" method="POST"><label class="sr-only" for="release-email">Email address</label><input aria-label="Email address" autocomplete="email" id="release-email" name="email" placeholder="you@example.com" required type="email"/><input name="source" type="hidden" value="Journal page: Rightly Dividing the Word release notice"/><input name="_subject" type="hidden" value="Release notice signup: Rightly Dividing the Word"/><input name="_gotcha" style="display:none" tabindex="-1" autocomplete="off" type="text"/><button type="submit">NOTIFY ME</button></form><p class="release-note" id="release-note">We will email you once when <em>Rightly Dividing the Word</em> becomes available for purchase. No additional emails will be sent from this list. <a href="privacy-policy.html">Privacy Policy</a></p><p class="release-error" id="release-error" role="alert" hidden>Something went wrong. Please try again, or email info@zaymariepress.com.</p><p class="release-success" id="release-success" role="status" hidden>Thank you. We will notify you when <em>Rightly Dividing the Word</em> becomes available for purchase.</p></div>
<aside class="ff-edition-status" aria-label="Edition status"><span class="ff-coming-soon">AVAILABLE FEBRUARY 2027</span><div class="ff-edition-label">EDITION</div><p><strong>Paperback</strong> · $24.99<br/>ISBN %(ISBN)s</p><div class="ff-edition-label">PUBLISHER</div><p>Zay-Marie Press</p></aside></div></div></section>
<section class="white while-wait" id="free-resources"><div class="wrap"><div class="eyebrow">WHILE YOU WAIT</div><h2>Start Reading Carefully Now</h2><div class="wait-grid"><a class="wait-card" href="start-here.html"><h3>Start Here</h3><p>A free reading path through the distinction between Prophecy and Mystery, with the free charts and the first studies to read.</p><span>Open the reading path →</span></a><a class="wait-card" href="digital-studies.html"><h3>Digital Studies</h3><p>Focused studies that walk one passage or subject in the order the text gives it.</p><span>Browse the studies →</span></a><a class="wait-card" href="full-framework.html"><h3>The Full Framework</h3><p>Book 1 of the Acts Overlap Theology Series, the complete statement of the Acts Overlap Model.</p><span>View the book →</span></a></div></div></section>
'''%dict(COV=COV,SUB=SUB,ISBN=ISBN)
page=head+head_css+extra_css+ogs+hdr+main+foot
open('%s.html'%SLUG,'w',encoding='utf-8').write(page)
print('page',len(page))
