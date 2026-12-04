"""Build an editable DOCX that matches the production PDF design (same text, via build_study.convert)."""
import re,sys,pathlib,html
from html.parser import HTMLParser
from docx import Document
from docx.shared import Pt,RGBColor,Inches,Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import build_study as B
H=lambda s:RGBColor.from_string(s.lstrip('#').upper())
BLUE,GREEN,INK,NAVY,MUTED=H(B.BLUE),H(B.GREEN),H(B.INK),H(B.NAVY),H('44566A')
FONT='Roboto'
def setfont(r,size=None,bold=None,italic=None,color=None,spacing=None):
    r.font.name=FONT
    rpr=r._r.get_or_add_rPr();rf=rpr.find(qn('w:rFonts'))
    if rf is None: rf=OxmlElement('w:rFonts');rpr.insert(0,rf)
    for a in('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),FONT)
    if size: r.font.size=Pt(size)
    if bold is not None: r.font.bold=bold
    if italic is not None: r.font.italic=italic
    if color is not None: r.font.color.rgb=color
    if spacing is not None:
        sp=OxmlElement('w:spacing');sp.set(qn('w:val'),str(int(spacing*20)));rpr.append(sp)
def border(p_or_cell_pr,side,sz,color,space=0):
    b=p_or_cell_pr.find(qn('w:pBdr'))
    if b is None: b=OxmlElement('w:pBdr');p_or_cell_pr.append(b)
    e=OxmlElement('w:'+side);e.set(qn('w:val'),'single');e.set(qn('w:sz'),str(int(sz*8)));e.set(qn('w:space'),str(space));e.set(qn('w:color'),color.lstrip('#'));b.append(e)
def pfmt(p,before=0,after=7,line=1.28,keep_next=False,left=None,keep_lines=False):
    f=p.paragraph_format;f.space_before=Pt(before);f.space_after=Pt(after);f.line_spacing=line;f.widow_control=True
    f.keep_with_next=keep_next;f.keep_together=keep_lines
    if left is not None: f.left_indent=Pt(left)
def shade(cell,fill):
    tcPr=cell._tc.get_or_add_tcPr();s=OxmlElement('w:shd');s.set(qn('w:val'),'clear');s.set(qn('w:color'),'auto');s.set(qn('w:fill'),fill.lstrip('#'));tcPr.append(s)
def cell_borders(cell,**kw):
    tcPr=cell._tc.get_or_add_tcPr();b=OxmlElement('w:tcBorders')
    for side in('top','left','bottom','right'):
        e=OxmlElement('w:'+side)
        if side in kw: sz,col=kw[side];e.set(qn('w:val'),'single');e.set(qn('w:sz'),str(int(sz*8)));e.set(qn('w:color'),col.lstrip('#'))
        else: e.set(qn('w:val'),'nil')
        b.append(e)
    tcPr.append(b)
def field(run,instr):
    for t in('begin','instr','end'):
        if t=='instr': e=OxmlElement('w:instrText');e.set(qn('xml:space'),'preserve');e.text=instr
        else: e=OxmlElement('w:fldChar');e.set(qn('w:fldCharType'),t)
        run._r.append(e)

class Inl(HTMLParser):
    """inline html -> list of (text,bold,italic,ref,first_strong)"""
    def __init__(s): super().__init__(convert_charrefs=True);s.out=[];s.b=0;s.i=0;s.r=0
    def handle_starttag(s,t,a):
        if t=='strong':s.b+=1
        elif t=='em':s.i+=1
        elif t=='span':s.r+=1
    def handle_endtag(s,t):
        if t=='strong':s.b-=1
        elif t=='em':s.i-=1
        elif t=='span':s.r-=1
    def handle_data(s,d): s.out.append((d,s.b>0,s.i>0,s.r>0))
def runs(p,inner,size=10.5,base_color=INK,italic=False,color_lead=True,bold=False):
    q=Inl();q.feed(inner);first=True
    for k,(t,b,i,ref) in enumerate(q.out):
        r=p.add_run(t);col=base_color
        if ref: col=MUTED
        if b and color_lead and k==0 and base_color==INK: col=BLUE
        setfont(r,size=size*(0.92 if ref else 1),bold=bool(b or bold),italic=bool(i or italic),color=col)

def build(md,out):
    kicker,name,subtitle,panel,sections=B.convert(md)
    plainname=B.plain(name)
    d=Document()
    sec=d.sections[0]
    sec.page_width=Inches(8.5);sec.page_height=Inches(11)
    sec.top_margin=Inches(0.8);sec.bottom_margin=Inches(0.95);sec.left_margin=sec.right_margin=Inches(0.9)
    sec.header_distance=Inches(0.4);sec.footer_distance=Inches(0.5)
    sec.different_first_page_header_footer=True
    width=sec.page_width-sec.left_margin-sec.right_margin
    st=d.styles['Normal'];st.font.name=FONT;st.font.size=Pt(10.5)
    rf=st.element.get_or_add_rPr().find(qn('w:rFonts'))
    if rf is None: rf=OxmlElement('w:rFonts');st.element.get_or_add_rPr().insert(0,rf)
    for a in('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),FONT)
    # footers (all pages) and running header (pages 2+)
    for ft in (sec.footer,sec.first_page_footer):
        p=ft.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.CENTER;pfmt(p,before=6,after=0,line=1.0)
        r=p.add_run('ZAY-MARIE PRESS FREE RESOURCES • ');setfont(r,8,color=MUTED,spacing=0.6)
        r2=p.add_run();setfont(r2,8,color=MUTED,spacing=0.6);field(r2,'PAGE')
    hp=sec.header.paragraphs[0];pfmt(hp,before=0,after=0,line=1.0)
    r=hp.add_run('BIBLE CHARACTER STUDY · '+plainname.upper());setfont(r,8,bold=True,color=BLUE,spacing=0.8)
    border(hp._p.get_or_add_pPr(),'bottom',0.75,'C5D1DD',space=6)
    # masthead table
    t=d.add_table(rows=1,cols=2);t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
    c0,c1=t.rows[0].cells;c0.width=Inches(3.0);c1.width=width-Inches(3.0)
    for c in(c0,c1): cell_borders(c,bottom=(2.5,B.BLUE)) if True else None
    p=c0.paragraphs[0];pfmt(p,after=2,line=1.0)
    pic=p.add_run().add_picture(str(B.LOGO),width=Pt(150))
    docPr=pic._inline.docPr;docPr.set('descr','Zay-Marie Press logo: ZM monogram with the tagline Where the Bible Means What It Says.');docPr.set('title','Zay-Marie Press logo')
    p=c1.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.RIGHT;pfmt(p,after=0,line=1.3)
    setfont(p.add_run('BIBLE CHARACTER STUDIES'),8.5,bold=True,color=BLUE,spacing=1.2)
    p.add_run().add_break()
    setfont(p.add_run('A Zay-Marie Press free resource'),8.5,color=MUTED,spacing=0.5)
    c1.vertical_alignment=1
    sp=d.add_paragraph();pfmt(sp,after=6,line=1.0)
    # kicker, name, subtitle
    p=d.add_paragraph();pfmt(p,after=4,line=1.0,keep_next=True)
    q=Inl();q.feed(B.inline(kicker));setfont(p.add_run(''.join(x[0] for x in q.out)),9,bold=True,color=GREEN,spacing=2.0)
    p=d.add_paragraph(style='Title');pfmt(p,after=6,line=1.05,keep_next=True)
    q=Inl();q.feed(B.inline(name));setfont(p.add_run(''.join(x[0] for x in q.out)),31,bold=True,color=BLUE)
    # strip title style borders
    ppr=p._p.get_or_add_pPr();
    nb=OxmlElement('w:pBdr');e=OxmlElement('w:bottom');e.set(qn('w:val'),'nil');nb.append(e);ppr.append(nb)
    p=d.add_paragraph();pfmt(p,after=14,line=1.25,keep_next=True)
    runs(p,B.inline(subtitle or ''),size=13.5,base_color=NAVY,italic=True,color_lead=False)
    # panel
    pt=d.add_table(rows=1,cols=1);pt.alignment=WD_TABLE_ALIGNMENT.CENTER;pt.autofit=False
    pc=pt.rows[0].cells[0];pc.width=width;shade(pc,'F0F4F8');cell_borders(pc,left=(4,B.BLUE))
    first=True
    for ph in panel:
        inner=re.sub(r'^<p>|</p>$','',ph)
        p=pc.paragraphs[0] if first else pc.add_paragraph();first=False
        pfmt(p,before=4,after=4,line=1.28,left=6,keep_lines=True);runs(p,inner)
    # sections
    class Frag(HTMLParser):
        def __init__(s): super().__init__(convert_charrefs=True);s.items=[];s.cur=None;s.stack=[]
        def handle_starttag(s,t,a):
            a=dict(a)
            if t in('p','h3','li'): s.cur=[t,a.get('class',''),'']
            elif t in('ul','ol'): s.stack.append(t)
            elif s.cur is not None: s.cur[2]+=f'<{t}>'
        def handle_endtag(s,t):
            if t in('p','h3','li') and s.cur:
                s.cur.append(s.stack[-1] if t=='li' else None);s.items.append(s.cur);s.cur=None
            elif t in('ul','ol'): s.stack.pop()
            elif s.cur is not None: s.cur[2]+=f'</{t}>'
        def handle_data(s,dt):
            if s.cur is not None: s.cur[2]+=html.escape(dt,quote=False)
    for title,content in sections:
        h=d.add_paragraph(style='Heading 2');pfmt(h,before=18,after=8,line=1.2,keep_next=True)
        for r in list(h.runs): r._r.getparent().remove(r._r)
        q=Inl();q.feed(B.inline(title));setfont(h.add_run(''.join(x[0] for x in q.out).upper()),11.5,bold=True,color=BLUE,spacing=1.0)
        ppr=h._p.get_or_add_pPr()
        for b in ppr.findall(qn('w:pBdr')): ppr.remove(b)
        border(ppr,'bottom',1,'C5D1DD',space=3)
        fr=Frag();fr.feed(''.join(content))
        n=len(fr.items)
        for k,it in enumerate(fr.items):
            tag,cls,inner=it[0],it[1],it[2]
            if tag=='h3':
                p=d.add_paragraph();pfmt(p,before=10,after=4,line=1.25,keep_next=True);runs(p,inner,size=10.5,base_color=NAVY,bold=True,color_lead=False)
            elif tag=='li':
                lt=it[3];p=d.add_paragraph(style='List Number' if lt=='ol' else 'List Bullet');pfmt(p,after=4,line=1.28,keep_lines=('short' in cls))
                runs(p,inner)
            else:
                p=d.add_paragraph()
                if cls=='sublead':
                    pfmt(p,before=8,after=3,line=1.28,keep_next=True);runs(p,inner,base_color=NAVY,italic=True,color_lead=False)
                elif cls=='closing':
                    pfmt(p,before=8,after=6,line=1.28,left=8);runs(p,inner,base_color=BLUE,italic=True,color_lead=False)
                    border(p._p.get_or_add_pPr(),'left',3,B.GREEN,space=6)
                elif cls=='imprint':
                    pfmt(p,before=18,after=0,line=1.25);runs(p,inner,size=8.5,base_color=MUTED,italic=True,color_lead=False)
                    border(p._p.get_or_add_pPr(),'top',1,'C5D1DD',space=6)
                else:
                    nxt=fr.items[k+1] if k+1<n else None
                    pfmt(p,after=7,line=1.28,keep_next=bool(nxt and nxt[1]=='closing'));runs(p,inner)
    # imprint if missing
    if not any('imprint' in ''.join(c) for _,c in sections):
        p=d.add_paragraph();pfmt(p,before=18,after=0,line=1.25)
        setfont(p.add_run("Copyright © 2026 Alexander S. Marien. All rights reserved. Published by Zay-Marie Press. Free for the personal use of the reader; no part may be reproduced or distributed without permission. Scripture quotations are from the King James Version (KJV)."),8.5,italic=True,color=MUTED)
        border(p._p.get_or_add_pPr(),'top',1,'C5D1DD',space=6)
    cp=d.core_properties;cp.title=f'Bible Character Study: {plainname}';cp.author='Alexander S. Marien';cp.language='en'
    d.save(out)
if __name__=='__main__':
    build(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'),sys.argv[2])
