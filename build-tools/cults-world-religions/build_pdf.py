"""Builds assets/christianity-cults-and-world-religions-chart.pdf (the 32 non-denominational groups) and assets/us-christian-denominations-chart.pdf (the 10 U.S. denominational families) from data.json (Chromium print, Roboto only).
Run from the repo root: python3 -I build-tools/cults-world-religions/build_pdf.py"""
import json,html,os,base64
from playwright.sync_api import sync_playwright
d=json.load(open('build-tools/cults-world-religions/data.json'));B=d['baseline'];C=d['cats'];e=html.escape
F=os.path.abspath('fonts')
css=f'''@font-face{{font-family:R;src:url(file://{F}/Roboto-Regular.ttf)}}@font-face{{font-family:R;font-weight:700;src:url(file://{F}/Roboto-Bold.ttf)}}@font-face{{font-family:R;font-style:italic;src:url(file://{F}/Roboto-Italic.ttf)}}
body{{font:7.3pt/1.2 R;color:#000;margin:0}}h1{{font:700 24pt R;color:#1B3350;margin:90pt 0 6pt}}h2{{font:700 15pt R;color:#1B3350;margin:0 0 4pt}}
.sub{{font-style:italic;margin:0 0 14pt}}p{{margin:0 0 6pt}}table{{width:100%;border-collapse:collapse;table-layout:fixed;margin-top:8pt}}th{{background:#3B6E91;color:#fff;text-align:left;padding:4pt 5pt;font-size:8pt}}td{{vertical-align:top;padding:2.5pt 4pt;border:.6pt solid #3B6E91}}td.q{{font-weight:700}}
.cover{{page-break-after:always}}.cv{{text-align:center;padding-top:1.1in}}.lg{{width:2.0in;margin:0 auto 1.0in;display:block}}.tg{{font:700 9.5pt R;color:#2E6B3A;letter-spacing:.08em;margin:0 0 10pt}}.ct{{font:700 24pt/1.15 R;color:#1B3350;margin:0 0 12pt;text-align:center}}.rb{{border-top:2pt solid #3B6E91;margin-top:4pt}}.rg{{border-top:2pt solid #B8871C}}.cs{{font:italic 12pt R;color:#3B6E91;margin:9pt 0}}.ca{{font:700 11pt R;color:#1B3350;margin:20pt 0 30pt}}.cf{{font:700 9.5pt R;color:#2E6B3A;margin:0 0 3pt}}.cu{{font:10.5pt R;margin:0 0 2pt}}.ck{{font:9pt R;color:#555;margin:0}}.pb{{page-break-before:always}}h2.ab{{margin-top:0}}.imp{{font-size:8pt;margin-top:40pt}}tr{{page-break-inside:avoid}}'''
FB=base64.b64encode(open(F+'/Roboto-Regular.ttf','rb').read()).decode()
foot=f'<div style="font:7.5pt R;width:100%;text-align:center"><style>@font-face{{font-family:R;src:url(data:font/ttf;base64,{FB})}}</style>ZAY-MARIE PRESS FREE RESOURCES • <span class="pageNumber"></span></div>'
hdr=f'<div style="font:1px R"><style>@font-face{{font-family:R;src:url(data:font/ttf;base64,{FB})}}</style></div>'
IMP='<p class="imp">Copyright © 2026 Alexander S. Marien. All rights reserved. Published by Zay-Marie Press. Free for the personal use of the reader; no part may be reproduced or distributed without permission. Scripture quotations are from the King James Version (KJV).</p>'
def cover(tag,title,sub):
    return f'<div class="cover"><div class="cv"><img src="file://{os.path.abspath(".")}/assets/zay-marie-press-logo-hq.png" alt="Zay-Marie Press" class="lg"/><p class="tg">{e(tag)}</p><h1 class="ct">{e(title).upper()}</h1><div class="rb"></div><p class="cs">{e(sub)}</p><div class="rg"></div><p class="ca">ALEXANDER S. MARIEN</p><p class="cf">A FREE ZAY-MARIE PRESS RESOURCE</p><p class="cu">zaymariepress.com</p><p class="ck">King James Version</p></div></div>'
def baseline():
    return f'<div class="pb"><h2>The Biblical Baseline</h2><p class="sub">{e(B["tag"])}</p><table><colgroup><col style="width:27%"><col></colgroup><tr><th>Question</th><th>Biblical Christianity</th></tr>'+''.join(f'<tr><td class="q">{e(c)}</td><td>{e(B["cells"][i])}</td></tr>' for i,c in enumerate(C))+'</table></div>'
def pages(gs):
    out=[]
    for k,g in enumerate(gs,1):
        out.append(f'<div class="pb"><h2>{k}. {e(g["name"])}</h2><p class="sub">{e(g["org"])}</p><table><colgroup><col style="width:14%"><col style="width:42%"><col></colgroup><tr><th>Question</th><th>Biblical Christianity</th><th>{e(g["name"])}</th></tr>'+''.join(f'<tr><td class="q">{e(c)}</td><td>{e(B["cells"][i])}</td><td>{e(g["cells"][i])}</td></tr>' for i,c in enumerate(C))+'</table></div>')
    return out
def build(out,H):
    open('/tmp/cwchart.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+''.join(H))
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page();pg.goto('file:///tmp/cwchart.html');pg.wait_for_timeout(500)
        pg.pdf(path='/tmp/cw_raw.pdf',width='6.7201in',height='10.0799in',print_background=True,margin={'top':'0.597in','bottom':'0.847in','left':'0.708in','right':'0.708in'})
        b.close()
    # footer overlaid in Roboto (the Chromium footer field falls back to Inter)
    import io
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from pypdf import PdfReader,PdfWriter
    pdfmetrics.registerFont(TTFont('Roboto',F+'/Roboto-Regular.ttf'))
    rd=PdfReader('/tmp/cw_raw.pdf');wr=PdfWriter()
    for i,pgx in enumerate(rd.pages):
        if i==0:
            wr.add_page(pgx);continue
        w=float(pgx.mediabox.width);h=float(pgx.mediabox.height)
        buf=io.BytesIO();c=canvas.Canvas(buf,pagesize=(w,h),initialFontName='Roboto',initialFontSize=7.5);c.setFont('Roboto',7.5);c.drawCentredString(w/2,0.45*72,f'ZAY-MARIE PRESS FREE RESOURCES \u2022 {i}');c.save();buf.seek(0)
        pgx.merge_page(PdfReader(buf).pages[0]);wr.add_page(pgx)
    wr.add_metadata({'/Title':'Zay-Marie Press: '+os.path.basename(out)});wr.write(out)
cults=[g for g in d['groups'] if g['fam']!='d'];dens=[g for g in d['groups'] if g['fam']=='d']
assert len(cults)==32 and len(dens)==10
H=[cover('REFERENCE CHART · 32 GROUPS','Cults and World Religions','A Side-by-Side Reference Chart: 32 Groups Compared with Biblical Christianity'),f'<h2 class="ab">About This Chart</h2><p class="sub">32 Groups Compared with Biblical Christianity</p><p>Each group is set beside the Biblical baseline on eight questions: founder, writings and authority, God, Jesus, the Holy Spirit, how a person is saved, what happens after death, and practice. The standard is the Bible alone, rightly divided, in the King James Version (2 Timothy 2:15; Acts 17:11).</p><p>Each group is described as its own founders, writings and teachers describe it. Followers of the same group vary, so the chart states each group’s main teaching, not every individual’s belief. The Christian-professing, world-religion and non-Christian groupings are a finding aid, not a verdict.</p><p>The 10 major U.S. Christian denominational families are charted in a separate PDF, U.S. Christian Denominations.</p>'+IMP]
H.append(baseline());H+=pages(cults)
build('assets/christianity-cults-and-world-religions-chart.pdf',H)
idx=''.join(f'<tr><td class="q">{k}</td><td class="q">{e(g["name"])}</td><td>{e(g["org"])}</td></tr>' for k,g in enumerate(dens,1))
H=[cover('REFERENCE CHART · 10 FAMILIES','U.S. Christian Denominations','A Side-by-Side Reference Chart: 10 Major Denominational Families Compared with Biblical Christianity'),f'<h2 class="ab">About This Chart</h2><p class="sub">10 Major Denominational Families Compared with Biblical Christianity</p><p>Each family is set beside the Biblical baseline on eight questions: founder, writings and authority, God, Jesus, the Holy Spirit, how a person is saved, what happens after death, and practice. The standard is the Bible alone, rightly divided, in the King James Version (2 Timothy 2:15; Acts 17:11).</p><p>Each family is described as its own churches and teachers describe it. Churches within a family differ, so the chart states the family’s main teaching, not every congregation’s. The “Right-Division Contrast” in each entry states how the family’s teaching differs from the distinction between Israel’s Prophecy Program and Paul’s Mystery Program; it is a comparison, not a verdict on any believer. Catholicism and Eastern Orthodoxy are charted in the Cults and World Religions PDF.</p><table><colgroup><col style="width:7%"><col style="width:33%"><col></colgroup><tr><th>#</th><th>Family</th><th>Examples</th></tr>{idx}</table>'+IMP]
H.append(baseline());H+=pages(dens)
build('assets/us-christian-denominations-chart.pdf',H)

allg=cults+dens
H=[cover('REFERENCE CHART · ALL 42 GROUPS','Cults, World Religions and U.S. Denominations','A Side-by-Side Reference Chart: All 42 Groups Compared with Biblical Christianity'),f'<h2 class="ab">About This Chart</h2><p class="sub">All 42 Groups Compared with Biblical Christianity</p><p>Each group is set beside the Biblical baseline on eight questions: founder, writings and authority, God, Jesus, the Holy Spirit, how a person is saved, what happens after death, and practice. The standard is the Bible alone, rightly divided, in the King James Version (2 Timothy 2:15; Acts 17:11).</p><p>Each group is described as its own founders, writings and teachers describe it. Followers of the same group vary, so the chart states each group\u2019s main teaching, not every individual\u2019s belief. The Christian-professing, world-religion, non-Christian and U.S. denominational groupings are a finding aid, not a verdict.</p><p>The 32 groups outside the U.S. denominational families come first, then the 10 major U.S. Christian denominational families.</p>'+IMP]
H.append(baseline());H+=pages(allg)
build('assets/cults-world-religions-and-us-denominations-chart.pdf',H)
