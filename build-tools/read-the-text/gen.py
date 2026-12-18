"""Generates read-the-text.html. Run from the repo root: python3 -I build-tools/read-the-text/gen.py
Head, header and footer are taken from start-here.html so the shared chrome stays identical."""
import re
S=open('start-here.html',encoding='utf-8').read()
head=S[:S.index('<style')]
URL='https://zaymariepress.com/read-the-text.html'
TITLE='How Well Do You Read In Context: A Free Bible Reading Game | Zay-Marie Press'
DESC='Five questions a day, plus unlimited practice, that test how carefully you read what a Bible passage says, leaves unsaid, and states in its surrounding context. Free, no account, with a link to the full Reader Question behind each.'
head=re.sub(r'<title>.*?</title>','<title>'+TITLE+'</title>',head)
head=re.sub(r'(<meta name="description" content=")[^"]*','\\1'+DESC,head)
head=re.sub(r'(<meta property="og:title" content=")[^"]*','\\1'+TITLE,head)
head=re.sub(r'(<meta name="twitter:title" content=")[^"]*','\\1'+TITLE,head)
head=re.sub(r'(<meta property="og:description" content=")[^"]*','\\1'+DESC,head)
head=re.sub(r'(<meta name="twitter:description" content=")[^"]*','\\1'+DESC,head)
head=head.replace('https://zaymariepress.com/start-here.html',URL)
ld='{"@context":"https://schema.org","@type":"WebApplication","name":"How Well Do You Read In Context","description":"'+DESC+'","url":"'+URL+'","applicationCategory":"EducationalApplication","operatingSystem":"Any","browserRequirements":"Requires JavaScript","inLanguage":"en","isAccessibleForFree":true,"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"publisher":{"@type":"Organization","name":"Zay-Marie Press"}}'
head+='<script type="application/ld+json">'+ld+'</script>'
hdr=S[S.index('</style></head><body>')+len('</style></head><body>'):S.index('<main')]
ftr=S[S.index('</main>')+len('</main>'):]
CSS=r'''
.rtt-hero{background:linear-gradient(135deg,#f8f5ec,#e3ece2);padding:48px 0 36px}.rtt-hero h1{font-size:clamp(2.2rem,5vw,3.6rem);color:#143823;margin:6px 0 10px;line-height:1.08}.rtt-hero .rtt-sub{font-size:1.2rem;color:#1d2520;margin:0 0 12px;max-width:760px}.rtt-hero p{max-width:760px;line-height:1.55;margin:0 0 8px}
.rtt-pill{font:700 .78rem Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#176b3a}
.rtt-main{padding:30px 0 56px}.rtt-wrap{max-width:820px;margin:0 auto;padding:0 20px}
.rtt-tabs{display:flex;gap:8px;margin:0 0 18px;flex-wrap:wrap}.rtt-tab{flex:1 1 200px;min-height:52px;padding:12px 16px;border:2px solid #0B4278;background:#fff;color:#0B4278;font:700 1rem Georgia,serif;border-radius:10px;cursor:pointer}.rtt-tab[aria-selected="true"]{background:#0B4278;color:#fff}
.rtt-panel{background:#fff;border:1px solid #9bb0a1;border-top:5px solid #176536;border-radius:10px;padding:22px}
.rtt-stats{display:flex;flex-wrap:wrap;gap:6px 32px;margin:0 0 14px;padding:0 0 12px;border-bottom:1px solid #e1e7e2}.rtt-stat{display:flex;flex-direction:column;gap:1px}.rtt-statl{font:700 .72rem Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#59645e}.rtt-stat b{font:700 1.2rem Georgia,serif;color:#143823}.rtt-date{font-weight:700;color:#143823;margin:0 0 4px}
#rtt-progress{display:flex;align-items:center;gap:14px;margin:0 0 16px;flex-wrap:wrap}.rtt-pn{font:700 .95rem Arial,sans-serif;color:#0B4278}.rtt-bar{display:block;flex:1 1 140px;height:10px;background:#e6ebe7;border-radius:6px;overflow:hidden}.rtt-bar span{display:block;height:100%;background:#176536}
.rtt-cat{margin:0 0 6px;font:700 .8rem Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#59645e}.rtt-catname{color:#176b3a}
.rtt-stem{font:700 1.3rem/1.35 Georgia,serif;color:#143823;margin:0 0 14px}
.rtt-open{min-height:44px;padding:9px 16px;border:1px solid #0B4278;background:#fff;color:#0B4278;border-radius:8px;font:600 .95rem Georgia,serif;cursor:pointer}.rtt-open:hover{background:#eef3f7}
.rtt-passage{margin:12px 0 0;padding:14px 16px;background:#f6f2e8;border-left:4px solid #b98519;border-radius:6px}.rtt-passage p{margin:0 0 8px;line-height:1.55}.rtt-kjvnote{font-size:.82rem;color:#59645e;margin:4px 0 0!important}
.rtt-hint{font-size:.88rem;color:#59645e;margin:8px 0 14px}
.rtt-choices{display:grid;gap:10px}.rtt-choice{display:flex;align-items:flex-start;gap:12px;text-align:left;width:100%;min-height:56px;padding:12px 14px;background:#fff;border:2px solid #cbd5cc;border-radius:10px;font:400 1.02rem/1.4 Georgia,serif;color:#1d2520;cursor:pointer}
.rtt-choice:hover:not(:disabled){border-color:#0B4278;background:#f3f7fb}.rtt-choice:disabled{cursor:default;color:#1d2520;opacity:1}
.rtt-letter{flex:0 0 28px;height:28px;border-radius:50%;background:#e6ebe7;color:#143823;font:700 .85rem Arial,sans-serif;display:flex;align-items:center;justify-content:center}
.rtt-ctext{flex:1}.rtt-mark{flex:0 0 auto;font:700 .78rem Arial,sans-serif;text-transform:uppercase;letter-spacing:.04em}
.rtt-choice.is-right{border-color:#176536;background:#e8f3ea;border-width:3px}.rtt-choice.is-right .rtt-mark{color:#176536}.rtt-choice.is-wrong{border-color:#8a2d1d;background:#fbeeea;border-style:dashed;border-width:3px}.rtt-choice.is-wrong .rtt-mark{color:#8a2d1d}
button:focus-visible,a:focus-visible,select:focus-visible,summary:focus-visible,.rtt-reveal:focus-visible{outline:3px solid #b98519;outline-offset:2px}
.rtt-reveal{margin:18px 0 0;padding:18px;background:#f8f5ec;border:1px solid #d8d1bf;border-radius:8px}.rtt-reveal h5{margin:14px 0 4px;font:700 .8rem Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#59645e}.rtt-reveal p{margin:0 0 8px;line-height:1.55}
.rtt-verdict{margin:0 0 6px;font:700 1.4rem Georgia,serif}.rtt-verdict.ok{color:#176536}.rtt-verdict.no{color:#8a2d1d}
.rtt-reveal blockquote{margin:6px 0;padding:8px 12px;border-left:3px solid #b98519;background:#fff;line-height:1.55}
.rtt-evid{font:700 .9rem Arial,sans-serif;letter-spacing:.1em;color:#0B4278}.rtt-more{font-style:italic;margin-top:12px!important}
.rtt-rq{display:inline-block;min-height:44px;line-height:44px;font-weight:700;color:#0B4278}
.rtt-next,.rtt-btn{min-height:48px;padding:12px 22px;margin-top:10px;background:#143823;color:#fff;border:0;border-radius:8px;font:700 1rem Georgia,serif;cursor:pointer}.rtt-btn.alt{background:#fff;color:#0B4278;border:2px solid #0B4278}.rtt-next:hover,.rtt-btn:hover{filter:brightness(1.15)}
.rtt-done h3{margin:0 0 10px;color:#143823;font-size:1.5rem}.rtt-score{color:#176536}.rtt-syms{display:flex;gap:8px;margin:0 0 12px;padding:0}.rtt-sym{display:flex;flex-direction:column;align-items:center;justify-content:center;width:44px;height:52px;border-radius:8px;font:700 1.2rem Arial,sans-serif}.rtt-sym.ok{background:#e8f3ea;color:#176536;border:2px solid #176536}.rtt-sym.no{background:#fbeeea;color:#8a2d1d;border:2px dashed #8a2d1d}.rtt-symn{font-size:.65rem;color:#59645e}
.rtt-actions{display:flex;gap:10px;flex-wrap:wrap}.rtt-sharemsg{min-height:1.4em;margin:8px 0 0;font-weight:700;color:#176536}.rtt-sharepre{margin:8px 0 18px;padding:12px;background:#f6f2e8;border:1px solid #d8d1bf;border-radius:6px;white-space:pre-wrap;font:.95rem/1.5 Arial,sans-serif}
.rtt-review h4{margin:6px 0 8px;color:#143823}.rtt-rev{border-top:1px solid #d8d1bf;padding:8px 0}.rtt-rev summary{cursor:pointer;min-height:44px;line-height:1.4;padding:8px 0}.rtt-revv{font:700 .8rem Arial,sans-serif;margin-right:6px}.rtt-revv.ok{color:#176536}.rtt-revv.no{color:#8a2d1d}.rtt-was{background:#fff;padding:8px 10px;border-radius:6px}
.rtt-filters{display:flex;gap:12px;flex-wrap:wrap;margin:0 0 14px}.rtt-filters label{display:flex;flex-direction:column;gap:4px;font:700 .8rem Arial,sans-serif;color:#59645e;flex:1 1 220px}.rtt-filters select{min-height:46px;padding:8px 10px;font:1rem Georgia,serif;border:1px solid #8a98a6;border-radius:8px;background:#fff;color:#1d2520}
.rtt-pinfo{font-size:.9rem;color:#59645e;margin:0 0 14px}.rtt-empty{padding:16px;background:#f6f2e8;border-radius:8px}
.rtt-nostore{margin:0 0 14px;padding:10px 14px;background:#fff6dc;border:1px solid #b98519;border-radius:8px;font-size:.92rem}
.rtt-how{margin:22px 0 0}.rtt-how h2{color:#143823}.rtt-how p{line-height:1.6;max-width:760px}.rtt-how ul{line-height:1.6}
.rtt-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
@media(max-width:600px){.rtt-wrap{padding:0 12px}.rtt-panel{padding:16px}.rtt-stem{font-size:1.15rem}.rtt-choice{padding:12px}.rtt-mark{display:block;flex-basis:100%;order:3;margin-left:40px}.rtt-choice{flex-wrap:wrap}.rtt-ctext{flex:1 1 70%}.rtt-hero{padding:34px 0 26px}}
@media(prefers-reduced-motion:no-preference){.rtt-bar span{transition:width .3s}}@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important;scroll-behavior:auto!important}}
'''
BODY='''<main>
<section class="rtt-hero"><div class="wrap"><div class="rtt-pill">Free Resource · Reader Questions</div><h1>How Well Do You Read In Context</h1><p class="rtt-sub">How carefully do you read what Scripture actually says?</p><p>Each question asks you to look closely at Scripture: what a passage says, what it leaves unsaid, what the surrounding verses state, or who is speaking to whom. The passage is one tap away, and opening it never costs you anything. This is a game of careful reading, not memory.</p></div></section>
<section class="rtt-main"><div class="rtt-wrap">
<p class="rtt-nostore" id="rtt-nostore" hidden>Your browser is not saving progress, so your streak and today’s answers will be kept only until you close this page.</p>
<div class="rtt-tabs" role="tablist" aria-label="Game mode"><button class="rtt-tab" id="rtt-tab-daily" role="tab" aria-selected="true" aria-controls="rtt-daily" type="button">Today’s Five</button><button class="rtt-tab" id="rtt-tab-practice" role="tab" aria-selected="false" aria-controls="rtt-practice" tabindex="-1" type="button">Practice</button></div>
<div id="rtt-app">
<div class="rtt-panel" id="rtt-daily" role="tabpanel" aria-labelledby="rtt-tab-daily"><p class="rtt-date" id="rtt-date"></p><div class="rtt-stats"><span class="rtt-stat"><span class="rtt-statl">Streak</span><b id="rtt-streak">0 days</b></span><span class="rtt-stat"><span class="rtt-statl">Best score</span><b id="rtt-best">0 / 5</b></span></div><div id="rtt-progress"></div><div id="rtt-daily-host"></div></div>
<div class="rtt-panel" id="rtt-practice" role="tabpanel" aria-labelledby="rtt-tab-practice" hidden><p class="rtt-pinfo">Practice never changes Today’s Five, your streak or your history. <span id="rtt-pcount">168 questions match.</span> <span id="rtt-psession"></span></p><div class="rtt-filters"><label>Category<select id="rtt-fcat"></select></label><label>Volume<select id="rtt-fvol"></select></label></div><div id="rtt-practice-host"></div></div>
</div>
<div id="rtt-live" class="rtt-sr" role="status" aria-live="assertive"></div>
<div class="rtt-how"><h2>How it works</h2><p>Today’s Five is the same five questions for everyone each day, with no timer, no speed bonus and no account. Practice draws from the same questions without limit. Every correct answer is established by the words of the passage itself.</p><ul><li>Open the passage whenever you like. It costs nothing.</li><li>After you answer, the passage and a short note on what to notice appear.</li><li>Each question comes from a free Reader Question. Where the Reader Question takes the interpretation further, a link takes you to the full answer.</li></ul><p>Your progress is saved only in this browser. Nothing is sent to a server. Scripture is quoted from the King James Version. <a href="questions.html">Browse all the Reader Questions →</a></p></div>
</div></section></main>'''
tail='<script src="read-the-text-data.js?v=20261212-rt2"></script><script src="read-the-text.js?v=20261218-rt4"></script>'
html=head+'<style>'+CSS+'</style></head><body>'+hdr+BODY+ftr
html=html.replace('<script src="site.js"></script>','<script src="site.js"></script>'+tail,1)
open('read-the-text.html','w',encoding='utf-8').write(html)
print(len(html),'<script src="read-the-text.js' in html)
