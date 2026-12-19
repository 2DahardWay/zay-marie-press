# -*- coding: utf-8 -*-
"""Builds assets/The_Tabernacle_Types_Shadows_Christ_Fulfillment_ZayMariePress.pdf (5 landscape pages, Roboto only)
from the same data and artwork as the page. Run from the repo root: python3 -I build-tools/tabernacle-guide/build_pdf.py"""
import sys,os,io,html,base64
sys.path.insert(0,'build-tools/tabernacle-guide')
import data,svgs,gen,json,glob
from data import *
from playwright.sync_api import sync_playwright
e=html.escape
F=os.path.abspath('fonts');ROOT=os.path.abspath('.')
OUT='assets/The_Tabernacle_Types_Shadows_Christ_Fulfillment_ZayMariePress.pdf'
TITLE='The Tabernacle: Types, Shadows & Fulfillment in Christ'
css=f'''@font-face{{font-family:R;src:url(file://{F}/Roboto-Regular.ttf)}}@font-face{{font-family:R;font-weight:700;src:url(file://{F}/Roboto-Bold.ttf)}}@font-face{{font-family:R;font-style:italic;src:url(file://{F}/Roboto-Italic.ttf)}}@font-face{{font-family:R;font-weight:700;font-style:italic;src:url(file://{F}/Roboto-BoldItalic.ttf)}}
@page{{size:11in 8.5in;margin:0.45in 0.5in 0.62in}}
*{{box-sizing:border-box}}body{{font:7.4pt/1.22 R;color:#000;margin:0}}svg text{{font-family:R!important}}
.pg{{page-break-after:always;break-after:page}}.pg:last-child{{page-break-after:auto}}
.hd{{display:flex;justify-content:space-between;align-items:center;border-bottom:1.4pt solid #B8871C;padding-bottom:3pt;margin-bottom:6pt;font:700 7.4pt R;letter-spacing:.09em;color:#1B3350}}
.hd img{{height:20pt}}h1{{font:700 21pt/1.1 R;color:#1B3350;margin:4pt 0 3pt}}h2{{font:700 13pt R;color:#1B3350;margin:0 0 2pt}}.sub{{font-style:italic;font-size:9pt;margin:0 0 5pt}}
.eb{{font:700 7.5pt R;letter-spacing:.14em;color:#8a6d1b}}p{{margin:0 0 4pt}}
.map{{width:100%;margin:3pt 0}}.map svg{{width:100%;height:auto;display:block}}
.hs .dot{{fill:#14223a;stroke:#d4af37;stroke-width:2}}.hs text{{fill:#f7f7f2;font:700 13px R}}.hs .hit{{fill:transparent}}.hs title{{display:none}}
table{{width:100%;border-collapse:collapse;table-layout:fixed}}th{{background:#3B6E91;color:#fff;text-align:left;padding:3.5pt 5pt;font-size:7.6pt}}
td{{vertical-align:top;padding:3pt 5pt;border:.6pt solid #3B6E91}}tr{{break-inside:avoid}}td.n{{font:700 10pt R;color:#1B3350;text-align:center}}td b{{color:#1B3350}}
.th{{width:100%;display:block;border-radius:2pt}}td.ph{{padding:2pt}}.z{{font-size:6.6pt;color:#555}}.tag{{font-weight:700;font-size:7pt}}.note{{border:1pt solid #1B3350;background:#EAF1F7;padding:4pt 6pt;margin:3pt 0 5pt;font-size:7.6pt}}
.kv{{display:flex;gap:16pt;margin-top:6pt}}.kv>div{{flex:1}}.sw{{display:inline-block;width:8pt;height:8pt;border:.5pt solid #555;margin-right:4pt;vertical-align:-1pt}}
.imp{{font-size:7pt;margin-top:8pt;border-top:.6pt solid #999;padding-top:4pt}}ul{{margin:0 0 4pt 12pt;padding:0}}'''
FB=base64.b64encode(open(F+'/Roboto-Regular.ttf','rb').read()).decode()
def hd(): return '<div class="hd"><span>ZAY-MARIE PRESS \u00b7 FREE STUDY RESOURCE</span><span>THE TABERNACLE: TYPES, SHADOWS &amp; FULFILLMENT IN CHRIST</span></div>'
SLUG={int(k):v for k,v in json.load(open('build-tools/tabernacle-guide/photo_slugs.json')).items()}
def thumb(i):
    return f'<img class="th" src="file:///tmp/thumbs/tabernacle-photo-{i:02d}-{SLUG[i]}.jpg"/>'
def rows(ids):
    out=''
    for i,name,z,dims,refs,typ,ful,tg,ak in [x for x in ITEMS if x[0] in ids]:
        out+=f'<tr><td class="n">{i}</td><td class="ph">{thumb(i)}</td><td><b>{e(name)}</b><br><span class="z">{ZNAME[z]} \u00b7 {e(dims)}</span><br><span class="z">{e(refs)}</span></td><td>{e(typ)}</td><td>{e(ful)}</td><td class="tag">{TAGN[tg]}</td></tr>'
    return out
def tbl(ids): return '<table><colgroup><col style="width:3%"><col style="width:13%"><col style="width:14%"><col style="width:29%"><col style="width:34%"><col style="width:7%"></colgroup><tr><th>#</th><th>Image</th><th>Component &amp; Scripture</th><th>Old Testament Type / Shadow</th><th>New Testament Fulfillment in Jesus Christ</th><th>Evidence</th></tr>'+rows(ids)+'</table>'
plan=gen.plan('file:///home/claude/zay-marie-press/')
P1=f'''<div class="pg">{hd()}<div class="eb">BIBLICAL TYPOLOGY &amp; RIGHT DIVISION \u00b7 EXODUS 25\u201340 \u00b7 HEBREWS 8\u201310</div><h1>{e(TITLE)}</h1><p class="sub">The 15 tabernacle components, the high priest\u2019s garments, and their fulfillment in Jesus Christ \u2014 a printable summary of the interactive guide</p>
<div class="map">{plan}</div>
<p>The wilderness tabernacle was built after the pattern shown to Moses (Exod. 25:40; Heb. 8:5), \u201ca shadow of good things to come\u201d (Heb. 10:1; Col. 2:17). It belonged to Israel under the Law. The numbers on the plan match the tables on the next pages (items 0\u201315, then the high priest\u2019s garments, 16\u201322). In the tables, <b>Stated</b> means a New Testament passage names Christ or heaven as the fulfillment; <b>Shown by the context</b> means it follows from the passage\u2019s own argument; <b>Inferred</b> means a pattern reading set beside the text that the Bible does not state. The Body\u2019s own temple language (1 Cor. 3:16; Eph. 2:21\u201322) is a separate matter and is not a transfer of Israel\u2019s types.</p></div>'''
def pg(title,ids): return f'<div class="pg">{hd()}<h2>{title}</h2>{tbl(ids)}</div>'
P2=pg('The Tabernacle and the Outer Court (items 0\u20135)',range(0,6))
P3=pg('Tabernacle Structure, Holy Place and Furniture (items 6\u201311)',range(6,12))
P4=pg('The Most Holy Place and the High Priest\u2019s Garments (items 12\u201317)',range(12,18))
P4=P4+pg('The High Priest\u2019s Garments &amp; Ministry, continued (items 18\u201322)',range(18,23))
comp=('<table><colgroup><col style="width:14%"><col style="width:43%"><col></colgroup><tr><th></th><th>Aaron\u2019s Levitical priesthood</th><th>Jesus Christ, after the order of Melchizedek</th></tr>'
 '<tr><td><b>Tribe</b></td><td>From Levi (Exod. 28:1; Heb. 7:11)</td><td>\u201cOur Lord sprang out of Juda\u201d (Heb. 7:14)</td></tr>'
 '<tr><td><b>Appointment</b></td><td>Made without an oath (Heb. 7:20\u201321)</td><td>Made with an oath: \u201cThou art a priest for ever\u201d (Heb. 7:21)</td></tr>'
 '<tr><td><b>Duration</b></td><td>Many priests, \u201cnot suffered to continue by reason of death\u201d (Heb. 7:23)</td><td>\u201cBecause he continueth ever, hath an unchangeable priesthood\u201d (Heb. 7:24)</td></tr>'
 '<tr><td><b>Offering</b></td><td>First for his own sins, then the people\u2019s (Lev. 16:11\u201317; Heb. 7:27)</td><td>\u201cThis he did once, when he offered up himself\u201d (Heb. 7:27)</td></tr>'
 '<tr><td><b>Sanctuary</b></td><td>The holy place made with hands, a pattern (Heb. 9:1\u20132, 24)</td><td>Heaven itself, \u201cnow to appear in the presence of God for us\u201d (Heb. 9:24)</td></tr></table>')
cols=''.join(f'<li><span class="sw" style="background:{c}"></span><b>{e(n)}</b>: {e(m)}</li>' for n,m,c in COLORS)
mats=''.join(f'<li><span class="sw" style="background:{c}"></span><b>{e(n)}</b>: {e(m)}</li>' for (n,m),c in zip(MATERIALS,('#8b5a2b','#d4af37','#c9ced6','#b87333')))
P5=f'''<div class="pg">{hd()}<h2>Aaron and Christ, Colors and Materials</h2>{comp}
<div class="kv"><div><h2 style="font-size:10pt;margin-top:6pt">Colors</h2><ul style="list-style:none;margin-left:0">{cols}</ul></div><div><h2 style="font-size:10pt;margin-top:6pt">Materials</h2><ul style="list-style:none;margin-left:0">{mats}</ul></div></div>
<p class="z">These meanings are the guide\u2019s readings. The New Testament does not assign them color by color, so entries that rest on them are marked Inferred.</p>
<h2 style="font-size:10pt;margin-top:6pt">Go Deeper</h2><ul><li>Typology Commentary Series, Volume 1: <b>Tabernacle &amp; Temple Typology</b></li><li>Typology Commentary Series, Volume 3: <b>Priesthood Typology: Aaron, Melchizedek &amp; Christ</b></li><li>Digital Study 4: <b>Israel and the Body of Christ</b></li><li>Digital Study 42: <b>One Baptism</b></li><li>The interactive version of this guide, with a clickable floor plan: zaymariepress.com, Resources</li></ul>
<p class="imp">Copyright \u00a9 2026 Alexander S. Marien. All rights reserved. Published by Zay-Marie Press. Free for the personal use of the reader; no part may be reproduced or distributed without permission. Scripture quotations are from the King James Version (KJV). The photographs are AI-generated artist\u2019s renderings; Scripture gives the dimensions and materials, not every detail of form.</p></div>'''
def main():
    body=svgs.DEFS+P1+P2+P3+P4+P5
    open('/tmp/tab_pdf.html','w',encoding='utf-8').write(f'<!doctype html><meta charset=utf-8><title>{e(TITLE)}</title><style>{css}</style>'+body)
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page();pg.goto('file:///tmp/tab_pdf.html');pg.wait_for_timeout(500)
        pg.pdf(path='/tmp/tab_raw.pdf',prefer_css_page_size=True,print_background=True);b.close()
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from pypdf import PdfReader,PdfWriter
    pdfmetrics.registerFont(TTFont('Roboto',F+'/Roboto-Regular.ttf'))
    rd=PdfReader('/tmp/tab_raw.pdf');wr=PdfWriter()
    for i,pgx in enumerate(rd.pages,1):
        w=float(pgx.mediabox.width);h=float(pgx.mediabox.height)
        buf=io.BytesIO();c=canvas.Canvas(buf,pagesize=(w,h),initialFontName='Roboto',initialFontSize=7.5);c.setFont('Roboto',7.5);c.drawCentredString(w/2,0.36*72,f'ZAY-MARIE PRESS FREE RESOURCES \u2022 {i}');c.save();buf.seek(0)
        pgx.merge_page(PdfReader(buf).pages[0]);wr.add_page(pgx)
    wr.add_metadata({'/Title':TITLE+' | Zay-Marie Press','/Author':'Alexander S. Marien'});wr.write(OUT)
    print('pages',len(rd.pages))
main()
