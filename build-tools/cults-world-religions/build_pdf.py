"""Builds assets/christianity-cults-and-world-religions-chart.pdf from data.json (Chromium print, Roboto only).
Run from the repo root: python3 -I build-tools/cults-world-religions/build_pdf.py"""
import json,html,os,base64
from playwright.sync_api import sync_playwright
d=json.load(open('build-tools/cults-world-religions/data.json'));B=d['baseline'];C=d['cats'];e=html.escape
F=os.path.abspath('fonts')
css=f'''@font-face{{font-family:R;src:url(file://{F}/Roboto-Regular.ttf)}}@font-face{{font-family:R;font-weight:700;src:url(file://{F}/Roboto-Bold.ttf)}}@font-face{{font-family:R;font-style:italic;src:url(file://{F}/Roboto-Italic.ttf)}}
body{{font:7.3pt/1.2 R;color:#000;margin:0}}h1{{font:700 24pt R;color:#1B3350;margin:90pt 0 6pt}}h2{{font:700 15pt R;color:#1B3350;margin:0 0 4pt}}
.sub{{font-style:italic;margin:0 0 14pt}}p{{margin:0 0 6pt}}table{{width:100%;border-collapse:collapse;table-layout:fixed;margin-top:8pt}}th{{background:#3B6E91;color:#fff;text-align:left;padding:4pt 5pt;font-size:8pt}}td{{vertical-align:top;padding:2.5pt 4pt;border:.6pt solid #3B6E91}}td.q{{font-weight:700}}
.pb{{page-break-before:always}}.imp{{font-size:8pt;margin-top:40pt}}tr{{page-break-inside:avoid}}'''
H=[f'<h1>Christianity, Cults and World Religions</h1><p class="sub">A Side-by-Side Reference Chart: 25 Groups Compared with Biblical Christianity</p><p>Each group is set beside the Biblical baseline on eight questions: founder, writings and authority, God, Jesus, the Holy Spirit, how a person is saved, what happens after death, and practice. The standard is the Bible alone, rightly divided, in the King James Version (2 Timothy 2:15; Acts 17:11).</p><p>Each group is described as its own founders, writings and teachers describe it. Followers of the same group vary, so the chart states each group’s main teaching, not every individual’s belief. The Christian-professing, world-religion and non-Christian groupings are a finding aid, not a verdict.</p><p class="imp">Copyright © 2026 Alexander S. Marien. All rights reserved. Published by Zay-Marie Press. Free for the personal use of the reader; no part may be reproduced or distributed without permission. Scripture quotations are from the King James Version (KJV).</p>']
H.append(f'<div class="pb"><h2>The Biblical Baseline</h2><p class="sub">{e(B["tag"])}</p><table><colgroup><col style="width:27%"><col></colgroup><tr><th>Question</th><th>Biblical Christianity</th></tr>'+''.join(f'<tr><td class="q">{e(c)}</td><td>{e(B["cells"][i])}</td></tr>' for i,c in enumerate(C))+'</table></div>')
for g in d['groups']:
    H.append(f'<div class="pb"><h2>{g["n"]}. {e(g["name"])}</h2><p class="sub">{e(g["org"])}</p><table><colgroup><col style="width:14%"><col style="width:42%"><col></colgroup><tr><th>Question</th><th>Biblical Christianity</th><th>{e(g["name"])}</th></tr>'+''.join(f'<tr><td class="q">{e(c)}</td><td>{e(B["cells"][i])}</td><td>{e(g["cells"][i])}</td></tr>' for i,c in enumerate(C))+'</table></div>')
open('/tmp/cwchart.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+''.join(H))
FB=base64.b64encode(open(F+'/Roboto-Regular.ttf','rb').read()).decode()
foot=f'<div style="font:7.5pt R;width:100%;text-align:center"><style>@font-face{{font-family:R;src:url(data:font/ttf;base64,{FB})}}</style>ZAY-MARIE PRESS FREE RESOURCES • <span class="pageNumber"></span></div>'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('file:///tmp/cwchart.html');pg.wait_for_timeout(500)
    pg.pdf(path='assets/christianity-cults-and-world-religions-chart.pdf',width='6.7201in',height='10.0799in',display_header_footer=True,header_template='<div style="font-size:1px;font-family:serif"></div>',footer_template=foot,print_background=True,margin={'top':'0.597in','bottom':'0.847in','left':'0.708in','right':'0.708in'})
    b.close()
