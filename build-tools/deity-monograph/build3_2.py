"""Builds the REVISED review copy (v2) as PDF (tagged, Roboto only, footer by @page margin box) and DOCX.
Run: python3 build2.py   Writes /tmp/deity/v2/ ... Never touches the approved v1 review copy."""
import os,re,sys,html,base64,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kjvlib,content_v3 as content
from playwright.sync_api import sync_playwright
e=html.escape;ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));F=ROOT+'/fonts'
OUT='/tmp/deity/v3_2';os.makedirs(OUT,exist_ok=True)
def it(s): return re.sub(r'\*([^*]+)\*',r'<i>\1</i>',e(s))
def plain(s): return s.replace('*','')
def kjv(ref):
    r=ref.replace('–','-');out=[];cur=None
    for sg in [x.strip() for x in r.split(';')]:
        m=re.match(r'^((?:\d\s)?[A-Za-z]+)\s+(\d+:.+)$',sg)
        if m: cur=m.group(1); out.append(kjvlib.text(sg))
        else: out.append(kjvlib.text(cur+' '+sg))
    return ' '.join(out)
def rows_for(items): return [(a,kjv(a),b) for a,b in items]
CSS=f'''@font-face{{font-family:R;src:url(file://{F}/Roboto-Regular.ttf)}}@font-face{{font-family:R;font-weight:700;src:url(file://{F}/Roboto-Bold.ttf)}}@font-face{{font-family:R;font-style:italic;src:url(file://{F}/Roboto-Italic.ttf)}}@font-face{{font-family:R;font-weight:700;font-style:italic;src:url(file://{F}/Roboto-BoldItalic.ttf)}}
@page{{size:6.7201in 10.0799in;margin:0.597in 0.708in 0.847in 0.708in}}
body{{font:10pt/1.32 R;color:#000;margin:0}}.cv{{text-align:center;padding-top:1.1in}}.lg{{width:2.0in;margin:0 auto 1.1in;display:block}}.ct{{font:700 24pt/1.15 R;color:#1B3350;margin:0 0 12pt;text-align:center}}.rb{{border-top:2pt solid #3B6E91;margin-top:4pt}}.rg{{border-top:2pt solid #B8871C}}.cs{{font:italic 12pt R;color:#3B6E91;margin:9pt 0}}.ca{{font:700 11pt R;color:#1B3350;margin:20pt 0 30pt}}.cf{{font:700 9.5pt R;color:#2E6B3A;margin:0 0 3pt}}.cu{{font:10.5pt R;margin:0 0 2pt}}.ck{{font:9pt R;color:#555;margin:0}}.cr{{font:italic 8pt R;color:#777;margin-top:2.2in}}
h1{{font:700 17pt R;color:#1B3350;margin:14pt 0 8pt;break-after:avoid}}h1.t{{font-size:26pt;margin-top:120pt}}p{{margin:0 0 6pt}}.sub{{font-style:italic;font-size:12pt;margin-bottom:24pt}}
table{{width:100%;border-collapse:collapse;margin:10pt 0}}th{{background:#3B6E91;color:#fff;text-align:left;padding:4pt 5pt;font-size:9.5pt}}td{{vertical-align:top;padding:3pt 5pt;border:.6pt solid #3B6E91;font-size:9pt}}td.r{{font-weight:700}}thead{{display:table-header-group}}tr{{break-inside:avoid}}tbody tr:first-child{{break-after:avoid}}tbody tr:last-child{{break-before:avoid}}table.pl{{break-inside:avoid}}
.box{{border:1pt solid #1B3350;background:#EAF2FA;padding:7pt 9pt;margin:10pt 0}}.box b{{display:block;font-size:10pt;color:#1B3350;text-transform:uppercase;margin-bottom:3pt}}ul{{margin:0 0 6pt 16pt;padding:0}}li{{margin:0 0 3pt}}
.toc div{{display:flex;margin:0 0 6pt}}.toc span.l{{flex:1;border-bottom:1pt dotted #666;margin:0 4pt 3pt}}.pb{{break-before:page}}.imp{{font-size:8.5pt;margin-top:20pt}}.rev{{font-size:9pt;color:#444;font-style:italic}}.wm p{{padding-left:14pt;text-indent:-14pt;break-inside:avoid}}'''
def build(pages):
    H=[f'<div class="cover"><div class="cv"><img src="file://{ROOT}/assets/zay-marie-press-logo-hq.png" alt="Zay-Marie Press" class="lg"/><h1 class="ct">{e(content.TITLE).upper()}</h1><div class="rb"></div><p class="cs">{e(content.SUB)}</p><div class="rg"></div><p class="ca">ALEXANDER S. MARIEN</p><p class="cf">A FREE ZAY-MARIE PRESS RESOURCE</p><p class="cu">zaymariepress.com</p><p class="ck">King James Version</p><p class="cr">Review copy (v3.2). Remove this line for production.</p></div></div>']
    toc=['<div class="pb"></div><h1>Contents</h1><div class="toc">']
    for el in content.C:
        if el[0]=='h': toc.append(f'<div><span>{e(el[1])}</span><span class="l"></span><span>{pages.get(el[1],"")}</span></div>')
    toc.append('</div>');H.append(''.join(toc));first=True
    for el in content.C:
        k=el[0]
        if k=='h': H.append(f'<h1 {"class=pb" if first else ""}>{e(el[1])}</h1>');first=False
        elif k in('p','gn'): H.append(f'<p>{it(el[1])}</p>')
        elif k=='box': H.append(f'<div class="box"><b>{e(el[1])}</b>{it(el[2])}</div>')
        elif k=='bul': H.append('<ul>'+''.join(f'<li>{it(x)}</li>' for x in el[1])+'</ul>')
        elif k=='wm': H.append('<div class="wm">'+''.join(f'<p>{it(x)}</p>' for x in el[1])+'</div>')
        elif k=='t': H.append('<table><colgroup><col style="width:17%"><col style="width:46%"><col></colgroup><thead><tr><th scope="col">Verse</th><th scope="col">KJV text</th><th scope="col">What to observe</th></tr></thead><tbody>'+''.join(f'<tr><td class="r">{e(a)}</td><td>{e(b)}</td><td>{it(c)}</td></tr>' for a,b,c in rows_for(el[1]))+'</tbody></table>')
        elif k=='s': H.append('<table><colgroup><col style="width:24%"><col></colgroup><thead><tr><th scope="col">Passage</th><th scope="col">What it says of Him</th></tr></thead><tbody>'+''.join(f'<tr><td class="r">{e(a)}</td><td>{it(b)}</td></tr>' for a,b in el[1])+'</tbody></table>')
        elif k=='pl': H.append('<table class="pl"><colgroup><col style="width:22%"><col></colgroup><thead><tr><th scope="col">Book</th><th scope="col">Passages</th></tr></thead><tbody>'+''.join(f'<tr><td class="r">{e(a)}</td><td>{e(b)}</td></tr>' for a,b in el[1])+'</tbody></table>')
    H.append('<p class="imp">Copyright © 2026 Alexander S. Marien. All rights reserved. Published by Zay-Marie Press. Free for the personal use of the reader; no part may be reproduced or distributed without permission. Scripture quotations are from the King James Version (KJV).</p>')
    return ''.join(H)
def footer(path):
    from pypdf import PdfReader,PdfWriter
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    import io
    pdfmetrics.registerFont(TTFont('Roboto',F+'/Roboto-Regular.ttf'))
    r=PdfReader(path);w=PdfWriter(clone_from=r);W=float(r.pages[0].mediabox.width);Hh=float(r.pages[0].mediabox.height)
    for i,pgx in enumerate(w.pages):
        if i==0: continue
        buf=io.BytesIO();c=canvas.Canvas(buf,pagesize=(W,Hh),initialFontName='Roboto',initialFontSize=7.5);c.setFont('Roboto',7.5)
        c.drawCentredString(W/2,0.45*72,f'ZAY-MARIE PRESS FREE RESOURCES • {i}');c.save();buf.seek(0)
        pgx.merge_page(PdfReader(buf).pages[0])
    w.add_metadata({'/Title':content.TITLE+' (review copy v3.2)','/Author':'Alexander S. Marien'})
    w.write(path)
def render(pages,path):
    open(OUT+'/m.html','w').write(f'<!doctype html><html lang="en"><meta charset=utf-8><title>{e(content.TITLE)}</title><style>{CSS}</style><body>'+build(pages))
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page();pg.goto('file://'+OUT+'/m.html');pg.wait_for_timeout(500)
        pg.pdf(path=path,prefer_css_page_size=True,print_background=True,tagged=True,outline=True)
        b.close()
    footer(path)
P=OUT+'/Who_Do_You_Say_That_I_Am_v3_2_REVIEW_COPY.pdf'
pages={};render(pages,P)
for _ in range(2):
    n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',P],capture_output=True,text=True).stdout).group(1));pages={}
    heads=[el[1] for el in content.C if el[0]=='h']
    for pn in range(2,n+1):
        t=subprocess.run(['pdftotext','-f',str(pn),'-l',str(pn),P,'-'],capture_output=True,text=True).stdout
        for h in heads:
            if h not in pages and pn>2 and (re.search(r'^'+re.escape(h)+r'\s*$',t,re.M) if not h[0].isdigit() else re.search(r'^'+re.escape(h[:22]),t,re.M)): pages[h]=pn-1
    render(pages,P)
print(n,'pages;',len(pages),'toc numbers')
# DOCX
from docx import Document
from docx.shared import Pt,Inches,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document();sec=d.sections[0];sec.page_width=Inches(6.72);sec.page_height=Inches(10.08)
for a,v in (('left_margin',.708),('right_margin',.708),('top_margin',.6),('bottom_margin',.85)): setattr(sec,a,Inches(v))
st=d.styles['Normal'];st.font.name='Roboto';st.font.size=Pt(10);st.element.rPr.rFonts.set(qn('w:eastAsia'),'Roboto')
def runs(par,s,bold=False):
    for i,part in enumerate(re.split(r'\*([^*]+)\*',s)):
        if not part: continue
        r=par.add_run(part);r.italic=(i%2==1);r.bold=bold;r.font.name='Roboto'
def shade(cell,hexc):
    tcPr=cell._tc.get_or_add_tcPr();sh=OxmlElement('w:shd');sh.set(qn('w:val'),'clear');sh.set(qn('w:fill'),hexc);tcPr.append(sh)
def H1(t):
    p=d.add_heading(level=1);r=p.add_run(t);r.font.name='Roboto';r.font.size=Pt(17);r.font.color.rgb=RGBColor(0x1B,0x33,0x50);r.bold=True
def table(head,rows,widths):
    t=d.add_table(rows=1,cols=len(head));t.style='Table Grid'
    for i,h in enumerate(head):
        c=t.rows[0].cells[i];c.text='';runs(c.paragraphs[0],h,True);c.paragraphs[0].runs[0].font.color.rgb=RGBColor(255,255,255);shade(c,'3B6E91')
    trPr=t.rows[0]._tr.get_or_add_trPr();th=OxmlElement('w:tblHeader');th.set(qn('w:val'),'true');trPr.append(th)
    for row in rows:
        cs=t.add_row().cells
        for i,v in enumerate(row): cs[i].text='';runs(cs[i].paragraphs[0],v,i==0);[setattr(x.font,'size',Pt(9.5)) for x in cs[i].paragraphs[0].runs]
    for r in t.rows:
        for i,w in enumerate(widths): r.cells[i].width=Inches(w)
    d.add_paragraph()
d.add_heading(content.TITLE,0);p=d.add_paragraph();runs(p,content.SUB);d.add_paragraph('Alexander S. Marien');d.add_paragraph('A free Zay-Marie Press resource');d.add_paragraph('Editable manuscript (v3.2). Review copy; the cover is not yet made.')
for el in content.C:
    k=el[0]
    if k=='h': H1(el[1])
    elif k in('p','gn'): runs(d.add_paragraph(),el[1])
    elif k=='box': p=d.add_paragraph();runs(p,el[1].upper()+'. ',True);runs(p,el[2])
    elif k=='bul':
        for x in el[1]: runs(d.add_paragraph(style='List Bullet'),x)
    elif k=='wm':
        for x in el[1]: runs(d.add_paragraph(),x)
    elif k=='t': table(['Verse','KJV text','What to observe'],[(a,b,c) for a,b,c in rows_for(el[1])],[1.0,2.8,2.2])
    elif k=='s': table(['Passage','What it says of Him'],el[1],[1.4,4.6])
    elif k=='pl': table(['Book','Passages'],el[1],[1.3,4.7])
d.add_paragraph('Copyright © 2026 Alexander S. Marien. All rights reserved. Published by Zay-Marie Press. Free for the personal use of the reader; no part may be reproduced or distributed without permission. Scripture quotations are from the King James Version (KJV).')
d.save(OUT+'/Who_Do_You_Say_That_I_Am_v3_2_EDITABLE_MANUSCRIPT.docx');print('docx ok')
