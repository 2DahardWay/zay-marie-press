import sys
from playwright.sync_api import sync_playwright
R='/home/claude/zay-marie-press/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for f in ['resources-mockup','resources-mockup-24']:
        for w,h in [(320,700),(375,800),(768,1000),(1280,900)]:
            pg=b.new_page(viewport={'width':w,'height':h}); pg.goto('file://'+R+'build-tools/character-studies/preview/'+f+'.html'); pg.wait_for_timeout(600)
            ov=pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
            pg.add_style_tag(content='header,.site-header,.back-to-top,#back-to-top-float{visibility:hidden!important}'); el=pg.query_selector('#bible-character-studies'); el.scroll_into_view_if_needed()
            if f=='resources-mockup' or w in(320,1280): el.screenshot(path=R+f'build-tools/character-studies/shots/{f}-{w}.png')
            bad=pg.evaluate("[...document.querySelectorAll('#bible-character-studies *')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!='visible').length")
            small=pg.evaluate("[...document.querySelectorAll('.cs-btn,.cs-chip,#cs-q')].filter(e=>e.offsetHeight<44).length")
            print(f,w,'hscroll',ov,'clipped',bad,'targets<44',small)
            pg.close()
    b.close()
