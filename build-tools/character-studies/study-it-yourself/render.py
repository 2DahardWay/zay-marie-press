#!/usr/bin/env python3
"""Render the Guide and the Worksheet: HTML -> tagged PDF (Chromium), DOCX (python-docx), fillable PDF (pypdf overlay).
usage: python3 render.py <outdir>"""
import sys, re, html, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build_study as B
import guide_content as G
import ws_content as W

BLUE, GREEN, INK, NAVY, MUTED = B.BLUE, B.GREEN, B.INK, B.NAVY, "#44566A"
LINE_PT = 20.0   # writing-line pitch, points (about 7 mm)
DOCX_LINE = 17.5
PX = 96 / 72

def inl(s):
    s = B.smart(s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return s

EXTRA_CSS = """
.note{background:var(--tint);border:1pt solid var(--blue);border-left:5pt solid var(--green);padding:8pt 12pt 3pt;margin:10pt 0 10pt;break-inside:avoid}
.note .nt{font-size:9pt;font-weight:700;letter-spacing:.12em;color:var(--blue);margin:0 0 4pt}
.note p{margin:0 0 6pt}.note ul{margin:0 0 6pt}
table.t{width:100%;border-collapse:collapse;margin:4pt 0 12pt;font-size:9.5pt;line-height:1.4}
table.t th{background:var(--blue);color:#fff;text-align:left;font-weight:700;padding:5pt 7pt;border:1pt solid var(--blue)}
table.t td{padding:5pt 7pt;border:1pt solid var(--line);vertical-align:top}
table.t tr{break-inside:avoid}
table.t{break-inside:avoid}
article li{break-inside:avoid}
h3{break-after:avoid}
h2{break-after:avoid}
.imprint{margin-top:18pt}
"""

WS_CSS = """
.page{height:9.2in;overflow:hidden;padding-right:3pt;margin-right:-3pt;break-after:page;position:relative}
.page:last-child{break-after:auto}
.page:last-child .fld{margin-bottom:4pt}.page:last-child .blk{margin-bottom:5pt;padding-top:4pt}.page:last-child .intro{margin-bottom:5pt}
.page h2{margin-top:6pt}
.page h2.later{margin-top:14pt}
.fld{margin:0 0 8pt;padding-right:1.5pt}
.lbl{font-size:9.5pt;font-weight:700;color:var(--navy);margin:0 0 2pt;line-height:1.3}
.hint{font-weight:400;font-style:italic;color:var(--muted)}
.lines{border:.9pt solid #6F8498;background-color:#fff;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='8' height='%LPX%'><rect y='%LY%' width='8' height='.9' fill='%LC%'/></svg>");
  background-repeat:repeat}
.row{display:flex;gap:10pt}.row>.fld{min-width:0}
.chks{display:flex;flex-wrap:wrap;gap:3pt 16pt;margin:2pt 0 8pt}
.chks.v{flex-direction:column;gap:5pt}
.ck{display:inline-flex;align-items:flex-start;gap:6pt;font-size:10pt;line-height:1.3}
.box{display:inline-block;flex:none;width:11pt;height:11pt;border:1.3pt solid var(--ink);background:#fff;margin-top:1.2pt}
.blk{border:1pt solid var(--line);border-left:4pt solid var(--blue);padding:6pt 10pt 1pt;margin:0 0 7pt;break-inside:avoid}
.blk .bt{font-size:8.5pt;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--blue);margin:0 0 5pt}
.pp{font-size:9.5pt;color:var(--muted);margin:0 0 6pt}
.intro{font-size:9.5pt;color:var(--muted);margin:-3pt 0 7pt}
h3{margin:8pt 0 4pt;font-size:10.5pt}
.note.w{margin:0 0 9pt;padding:6pt 11pt 1pt}
"""

def css(header, extra=""):
    c = (B.CSS.replace("%FONTS%", B.font_faces()).replace("%BLUE%", BLUE).replace("%GREEN%", GREEN)
         .replace("%INK%", INK).replace("%NAVY%", NAVY).replace("%NAME_UC%", header))
    return c + EXTRA_CSS + extra

IMPRINT = ("Copyright © 2026 Alexander S. Marien. All rights reserved. Published by Zay-Marie Press. "
           "Free for the personal use of the reader; no part may be reproduced or distributed without permission. "
           "Scripture quotations are from the King James Version (KJV).")

def masthead():
    return (f'<header class="masthead"><img src="file://{B.LOGO}" alt="Zay-Marie Press logo: ZM monogram with the tagline Where the Bible Means What It Says.">'
            '<div class="tag">BIBLE CHARACTER STUDIES<span>A Zay-Marie Press free resource</span></div></header>')

def page_wrap(title, desc, style, body):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f'<meta name="author" content="Alexander S. Marien"><meta name="description" content="{html.escape(desc)}">'
            f'<style>{style}</style></head><body>{body}</body></html>')

# ---------------- GUIDE HTML ----------------
def guide_html():
    out = [masthead(), '<main><article aria-labelledby="t">',
           f'<p class="kicker">{inl(G.KICKER)}</p><h1 id="t">{inl(G.TITLE)}</h1><p class="subtitle">{inl(G.SUBTITLE)}</p>',
           '<div class="panel">' + "".join(f"<p>{inl(p)}</p>" for p in G.PANEL) + "</div>"]
    for bi, b in enumerate(G.BLOCKS):
        k = b[0]
        nxt = G.BLOCKS[bi + 1][0] if bi + 1 < len(G.BLOCKS) else ""
        if k == "h2": out.append(f"<h2>{inl(b[1])}</h2>")
        elif k == "h3": out.append(f"<h3>{inl(b[1])}</h3>")
        elif k == "p":
            keep = nxt in ("table", "ul", "ol") or b[1].startswith(("**Purpose.", "**Put here.", "**Do not put here."))
            out.append(f'<p style="break-after:avoid">{inl(b[1])}</p>' if keep else f"<p>{inl(b[1])}</p>")
        elif k in ("ul", "ol"): out.append(f"<{k}>" + "".join(f'<li class="short">{inl(x)}</li>' for x in b[1]) + f"</{k}>")
        elif k == "note":
            inner = ""
            for x in b[2]:
                inner += (f"<p>{inl(x)}</p>" if isinstance(x, str) else "<ul>" + "".join(f"<li>{inl(y)}</li>" for y in x[1]) + "</ul>")
            out.append(f'<div class="note"><p class="nt">{inl(b[1])}</p>{inner}</div>')
        elif k == "table":
            w = b[3]
            th = "".join(f'<th scope="col" style="width:{int(x*100)}%">{inl(h)}</th>' for h, x in zip(b[1], w))
            tr = "".join("<tr>" + "".join(f"<td>{inl(c)}</td>" for c in r) + "</tr>" for r in b[2])
            out.append(f'<table class="t"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>')
    out.append(f'<p class="imprint">{inl(IMPRINT)}</p></article></main>')
    return page_wrap(G.TITLE + " — Zay-Marie Press",
                     "Study-It-Yourself Bible Character Study Guide. Zay-Marie Press free resource.",
                     css("STUDY-IT-YOURSELF GUIDE"), "".join(out))

# ---------------- WORKSHEET HTML ----------------
def lines_style(n):
    return f"height:{n*LINE_PT:.1f}pt"

def ws_item(it, fids, state):
    k = it[0]
    if k == "h2":
        cls = ' class="later"' if state["first_h2_seen"] and not state.get("page_start") else ""
        state["first_h2_seen"] = True
        s = f"<h2{cls}>{inl(it[1])}</h2>"
        if it[2]: s += f'<p class="intro">{inl(it[2])}</p>'
        return s
    if k == "h3": return f"<h3>{inl(it[1])}</h3>"
    if k == "p": return f'<p class="pp">{inl(it[1])}</p>'
    if k == "note":
        t = f'<p class="nt">{inl(it[1])}</p>' if it[1] else ""
        return f'<div class="note w">{t}<p>{inl(it[2])}</p></div>'
    if k == "f":
        _, label, n, fid = it[:4]; hint = it[4] if len(it) > 4 else None
        fids.append(dict(id=fid, kind="text", label=label, lines=n))
        h = f' <span class="hint">{inl(hint)}</span>' if hint else ""
        return (f'<div class="fld"><p class="lbl">{inl(label)}{h}</p>'
                f'<div class="lines" data-fid="{fid}" style="{lines_style(n)}"></div></div>')
    if k == "row":
        cells = []
        for label, n, fid, wgt in it[1]:
            fids.append(dict(id=fid, kind="text", label=label, lines=n))
            cells.append(f'<div class="fld" style="flex:{wgt}"><p class="lbl">{inl(label)}</p>'
                         f'<div class="lines" data-fid="{fid}" style="{lines_style(n)}"></div></div>')
        return f'<div class="row">{"".join(cells)}</div>'
    if k == "chk":
        _, label, opts, fid, lay = it
        s = f'<p class="lbl">{inl(label)}</p>' if label else ""
        items = []
        for i, o in enumerate(opts, 1):
            f2 = f"{fid}_{i}"
            fids.append(dict(id=f2, kind="check", label=(label + ": " if label else "") + o))
            items.append(f'<span class="ck"><span class="box" data-fid="{f2}"></span><span>{inl(o)}</span></span>')
        return s + f'<div class="chks {"v" if lay == "v" else ""}">{"".join(items)}</div>'
    if k == "blk":
        inner = "".join(ws_item(x, fids, state) for x in it[2])
        return f'<div class="blk"><p class="bt">{inl(it[1])}</p>{inner}</div>'
    raise ValueError(k)

def ws_html():
    fids = []
    pages = []
    for pi, items in enumerate(W.PAGES):
        state = {"first_h2_seen": False, "page_start": True}
        body = ""
        if pi == 0:
            body += (masthead() + f'<p class="kicker">{inl(W.KICKER)}</p><h1 id="t" style="font-size:25pt">{inl(W.TITLE)}</h1>'
                     f'<p class="subtitle" style="margin-bottom:10pt">{inl(W.SUBTITLE)}</p>')
        for it in items:
            body += ws_item(it, fids, state)
            state["page_start"] = False
        pages.append(f'<section class="page" aria-label="Worksheet page {pi+1}">{body}</section>')
    lc = "#8FA3B6"
    style = css("WORKSHEET", WS_CSS).replace("%LPX%", f"{LINE_PT*PX:.3f}").replace("%LY%", f"{LINE_PT*PX-0.9*PX:.3f}").replace("%LC%", "%238FA3B6")
    # the last page carries the imprint
    pages[-1] = pages[-1].replace("</section>", f'<p class="imprint" style="margin-top:8pt;margin-bottom:0;padding-top:5pt;font-size:8pt;line-height:1.35">{inl(IMPRINT)}</p></section>')
    return page_wrap(W.TITLE + " — Zay-Marie Press", "Reusable Bible Character Study Worksheet. Zay-Marie Press free resource.",
                     style, "<main>" + "".join(pages) + "</main>"), fids

# ---------------- PDF + geometry ----------------
def to_pdf(htm, pdf, htmlpath, geometry=None):
    from playwright.sync_api import sync_playwright
    hp = pathlib.Path(htmlpath); hp.write_text(htm, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": round(6.7 * 96), "height": 1000})
        pg.goto("file://" + str(hp.resolve())); pg.evaluate("document.fonts.ready")
        pg.emulate_media(media="print")
        geo = None
        if geometry:
            geo = pg.evaluate("""()=>{const out={fields:{},pages:[],over:[]};
              const pgs=[...document.querySelectorAll('.page')];
              pgs.forEach((P,i)=>{const r=P.getBoundingClientRect();out.pages.push([r.top,r.height]);
                if(P.scrollHeight>P.clientHeight+1) out.over.push([i+1,P.scrollHeight,P.clientHeight]);
                P.querySelectorAll('[data-fid]').forEach(e=>{const q=e.getBoundingClientRect();
                  out.fields[e.dataset.fid]={page:i,x:q.left-r.left,y:q.top-r.top,w:q.width,h:q.height}})});
              return out}""")
        pg.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True, tagged=True, outline=True)
        b.close()
    return geo

# ---------------- fillable overlay ----------------
def make_fillable(src_pdf, out_pdf, geo, fids):
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import (NameObject, DictionaryObject, ArrayObject, FloatObject, NumberObject, TextStringObject,
                               BooleanObject, StreamObject, DecodedStreamObject, ArrayObject)
    from fontTools.ttLib import TTFont
    w = PdfWriter(clone_from=str(src_pdf))
    n_pages = len(w.pages)
    assert n_pages == len(geo["pages"]), (n_pages, len(geo["pages"]))
    # Roboto Regular as an embedded simple TrueType font for typed text
    fp = B.FONTS / "Roboto-Regular.ttf"
    tt = TTFont(str(fp)); cmap = tt.getBestCmap(); hmtx = tt["hmtx"]; upm = tt["head"].unitsPerEm
    cp1252 = bytes(range(32, 256)).decode("cp1252", errors="replace")
    widths = []
    for ch in cp1252:
        g = cmap.get(ord(ch)); widths.append(int(round(hmtx[g][0] * 1000 / upm)) if g else 0)
    ff = DecodedStreamObject(); ff.set_data(fp.read_bytes()); ff[NameObject("/Length1")] = NumberObject(fp.stat().st_size)
    ff_ref = w._add_object(ff)
    desc = DictionaryObject({NameObject("/Type"): NameObject("/FontDescriptor"), NameObject("/FontName"): NameObject("/Roboto-Regular"),
        NameObject("/Flags"): NumberObject(32), NameObject("/FontBBox"): ArrayObject([NumberObject(x) for x in (-737, -271, 1100, 1056)]),
        NameObject("/ItalicAngle"): NumberObject(0), NameObject("/Ascent"): NumberObject(927), NameObject("/Descent"): NumberObject(-244),
        NameObject("/CapHeight"): NumberObject(711), NameObject("/StemV"): NumberObject(80), NameObject("/FontFile2"): ff_ref})
    font = DictionaryObject({NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/TrueType"),
        NameObject("/BaseFont"): NameObject("/Roboto-Regular"), NameObject("/FirstChar"): NumberObject(32), NameObject("/LastChar"): NumberObject(255),
        NameObject("/Widths"): ArrayObject([NumberObject(x) for x in widths]), NameObject("/FontDescriptor"): w._add_object(desc),
        NameObject("/Encoding"): NameObject("/WinAnsiEncoding")})
    font_ref = w._add_object(font)
    def ap(stream_src, bbox):
        s = DecodedStreamObject(); s.set_data(stream_src.encode())
        s.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"),
                  NameObject("/BBox"): ArrayObject([FloatObject(x) for x in bbox])})
        return w._add_object(s)
    MX, MY = 0.9 * 72, 0.8 * 72
    fields = ArrayObject(); per_page = {}
    order = {f["id"]: i for i, f in enumerate(fids)}
    for f in sorted(fids, key=lambda f: (geo["fields"][f["id"]]["page"], order[f["id"]])):
        g = geo["fields"][f["id"]]; pg = w.pages[g["page"]]
        x0 = MX + g["x"] * 0.75; y1 = 792 - (MY + g["y"] * 0.75); wd = g["w"] * 0.75; ht = g["h"] * 0.75
        rect = ArrayObject([FloatObject(round(v, 2)) for v in (x0, y1 - ht, x0 + wd, y1)])
        d = DictionaryObject({NameObject("/Type"): NameObject("/Annot"), NameObject("/Subtype"): NameObject("/Widget"),
            NameObject("/Rect"): rect, NameObject("/F"): NumberObject(4), NameObject("/P"): pg.indirect_reference,
            NameObject("/T"): TextStringObject(f["id"]), NameObject("/TU"): TextStringObject(re.sub(r"\*", "", f["label"]))})
        if f["kind"] == "text":
            d.update({NameObject("/FT"): NameObject("/Tx"), NameObject("/Ff"): NumberObject(4096 if f["lines"] > 1 else 0),
                      NameObject("/DA"): TextStringObject("/Rb 11 Tf 0 g"), NameObject("/V"): TextStringObject(""),
                      NameObject("/MK"): DictionaryObject()})
        else:
            bw, bh = wd, ht
            on = ap(f"q 0.1 0.2 0.35 RG 1.6 w 1.8 {bh*0.5:.2f} m {bw*0.4:.2f} 2 l {bw-1.6:.2f} {bh-1.8:.2f} l S Q", (0, 0, bw, bh))
            off = ap("", (0, 0, bw, bh))
            d.update({NameObject("/FT"): NameObject("/Btn"), NameObject("/Ff"): NumberObject(0), NameObject("/V"): NameObject("/Off"),
                      NameObject("/AS"): NameObject("/Off"),
                      NameObject("/AP"): DictionaryObject({NameObject("/N"): DictionaryObject({NameObject("/Yes"): on, NameObject("/Off"): off})}),
                      NameObject("/MK"): DictionaryObject()})
        ref = w._add_object(d); fields.append(ref)
        per_page.setdefault(g["page"], ArrayObject()).append(ref)
    for i, pg in enumerate(w.pages):
        pg[NameObject("/Annots")] = per_page.get(i, ArrayObject()); pg[NameObject("/Tabs")] = NameObject("/S")
    af = DictionaryObject({NameObject("/Fields"): fields, NameObject("/NeedAppearances"): BooleanObject(True),
        NameObject("/DA"): TextStringObject("/Rb 11 Tf 0 g"),
        NameObject("/DR"): DictionaryObject({NameObject("/Font"): DictionaryObject({NameObject("/Rb"): font_ref})})})
    w._root_object[NameObject("/AcroForm")] = af
    w.add_metadata({"/Title": "Reusable Bible Character Study Worksheet (fillable) — Zay-Marie Press", "/Author": "Alexander S. Marien"})
    with open(out_pdf, "wb") as fh: w.write(fh)

# ---------------- DOCX ----------------
def docx_common():
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.oxml.ns import qn
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = Inches(0.9); s.top_margin = Inches(0.8); s.bottom_margin = Inches(0.8)
    st = d.styles["Normal"]; st.font.name = "Roboto"; st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Roboto"); st.element.rPr.rFonts.set(qn("w:cs"), "Roboto")
    st.paragraph_format.space_after = Pt(6)
    for name, size, color in (("Title", 26, BLUE), ("Heading 1", 13, BLUE), ("Heading 2", 11, NAVY)):
        h = d.styles[name]; h.font.name = "Roboto"; h.font.size = Pt(size); h.font.bold = True
        h.font.color.rgb = RGBColor.from_string(color.lstrip("#"))
        h.element.rPr.rFonts.set(qn("w:ascii"), "Roboto"); h.element.rPr.rFonts.set(qn("w:hAnsi"), "Roboto")
    d.styles["Heading 1"].paragraph_format.space_before = Pt(14); d.styles["Heading 1"].paragraph_format.keep_with_next = True
    d.styles["Heading 2"].paragraph_format.space_before = Pt(9); d.styles["Heading 2"].paragraph_format.keep_with_next = True
    return d

def add_runs(p, text, size=None, color=None, bold_all=False):
    from docx.shared import Pt, RGBColor
    text = B.smart(text)
    for part in re.split(r"(\*\*.+?\*\*|(?<![\w*])\*(?!\s).+?(?<!\s)\*(?![\w*]))", text):
        if not part: continue
        b = i = False
        if part.startswith("**"): part, b = part[2:-2], True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2: part, i = part[1:-1], True
        r = p.add_run(part); r.bold = b or bold_all; r.italic = i
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = RGBColor.from_string(color.lstrip("#"))

def shade(cell, hexcolor):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcolor.lstrip("#")); tcPr.append(sh)

def borders(cell, **kw):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    tcPr = cell._tc.get_or_add_tcPr(); tb = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        v = kw.get(edge)
        e = OxmlElement(f"w:{edge}")
        if v: e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(v[0])); e.set(qn("w:color"), v[1])
        else: e.set(qn("w:val"), "nil")
        tb.append(e)
    tcPr.append(tb)

def set_props(d, title, subject):
    from docx.oxml.ns import qn
    d.core_properties.title = title; d.core_properties.author = "Alexander S. Marien"; d.core_properties.subject = subject
    d.core_properties.language = "en-US"
    from docx.oxml import OxmlElement
    rpr = d.styles["Normal"].element.get_or_add_rPr(); lang = OxmlElement("w:lang"); lang.set(qn("w:val"), "en-US"); rpr.append(lang)

def docx_header(d, label):
    from docx.shared import Pt, Inches
    sec = d.sections[0]
    hp = sec.header.paragraphs[0]; hp.text = ""
    r = hp.add_run("BIBLE CHARACTER STUDY · " + label); r.font.size = Pt(8); r.bold = True
    fp = sec.footer.paragraphs[0]; fp.alignment = 1
    r = fp.add_run("ZAY-MARIE PRESS FREE RESOURCES • "); r.font.size = Pt(8)
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    run = fp.add_run(); run.font.size = Pt(8)
    for t, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if t:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t); run._r.append(e)
        else:
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt; run._r.append(e)

def docx_top(d, kicker, title, subtitle):
    from docx.shared import Pt, Inches, RGBColor
    d.add_picture(str(B.LOGO), width=Inches(2.0))
    p = d.add_paragraph(); add_runs(p, kicker, 9, GREEN, True)
    d.add_paragraph(B.smart(title), style="Title")
    p = d.add_paragraph(); add_runs(p, "*" + subtitle + "*", 13, NAVY)

def callout(d, title, paras, bullets=None, fill="F0F4F8"):
    t = d.add_table(rows=1, cols=1); c = t.cell(0, 0); shade(c, fill)
    borders(c, top=(8, BLUE.lstrip("#")), bottom=(8, BLUE.lstrip("#")), right=(8, BLUE.lstrip("#")), left=(36, GREEN.lstrip("#")))
    c.paragraphs[0].text = ""
    first = True
    if title:
        p = c.paragraphs[0]; add_runs(p, title, 9, BLUE, True); first = False
    for x in paras:
        p = c.paragraphs[0] if first else c.add_paragraph(); first = False
        if isinstance(x, str): add_runs(p, x)
        else:
            for y in x[1]:
                pp = c.add_paragraph(style="List Bullet"); add_runs(pp, y)
            if not p.text and not p.runs: p._p.getparent().remove(p._p)
    spacer(d, 4)

def docx_guide(path):
    from docx.shared import Pt, Inches
    d = docx_common(); set_props(d, G.TITLE + " — Zay-Marie Press", "Bible Character Studies")
    docx_header(d, "STUDY-IT-YOURSELF GUIDE")
    docx_top(d, G.KICKER, G.TITLE, G.SUBTITLE)
    callout(d, None, G.PANEL)
    for b in G.BLOCKS:
        k = b[0]
        if k == "h2": d.add_heading(B.smart(b[1]), level=1)
        elif k == "h3": d.add_heading(B.smart(b[1]), level=2)
        elif k == "p": add_runs(d.add_paragraph(), b[1])
        elif k in ("ul", "ol"):
            for x in b[1]: add_runs(d.add_paragraph(style="List Bullet" if k == "ul" else "List Number"), x)
        elif k == "note": callout(d, b[1], b[2])
        elif k == "table":
            t = d.add_table(rows=1, cols=len(b[1])); t.style = "Table Grid"; t.autofit = False
            for i, h in enumerate(b[1]):
                c = t.rows[0].cells[i]; shade(c, BLUE); c.paragraphs[0].text = ""
                add_runs(c.paragraphs[0], h, 9.5, "#FFFFFF", True)
            for r in b[2]:
                cells = t.add_row().cells
                for i, x in enumerate(r): cells[i].paragraphs[0].text = ""; add_runs(cells[i].paragraphs[0], x, 9.5)
            for row in t.rows:
                for i, wf in enumerate(b[3]): row.cells[i].width = Inches(6.7 * wf)
            d.add_paragraph().paragraph_format.space_after = 0
    p = d.add_paragraph(); add_runs(p, "*" + IMPRINT + "*", 8.5, MUTED)
    d.save(path)

def spacer(d,pt=3):
    from docx.shared import Pt
    p=d.add_paragraph(); p.paragraph_format.space_after=Pt(0); p.paragraph_format.space_before=Pt(0)
    r=p.add_run(' '); r.font.size=Pt(pt); p.paragraph_format.line_spacing=Pt(pt+1); return p

def ruled(container_cell_or_doc, n, width_in, doc):
    """n ruled lines as a one-column table (outer box + horizontal rules)."""
    from docx.shared import Pt, Inches
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    t = doc.add_table(rows=n, cols=1); t.autofit = False
    for i, row in enumerate(t.rows):
        trPr = row._tr.get_or_add_trPr(); h = OxmlElement("w:trHeight"); h.set(qn("w:val"), str(int(DOCX_LINE * 20))); h.set(qn("w:hRule"), "exact"); trPr.append(h)
        c = row.cells[0]; c.width = Inches(width_in)
        col = "6F8498"
        borders(c, left=(8, col), right=(8, col), bottom=(4 if i < n - 1 else 8, "8FA3B6" if i < n - 1 else col), top=((8, col) if i == 0 else None))
        c.paragraphs[0].paragraph_format.space_after = 0
    return t

def ck_par(d, label, opts, lay):
    from docx.shared import Pt
    if label: p = d.add_paragraph(); add_runs(p, label, 9.5, NAVY, True); p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
    if lay == "v":
        for o in opts:
            p = d.add_paragraph(); p.paragraph_format.space_after = Pt(3); add_runs(p, "☐  " + o, 10)
    else:
        p = d.add_paragraph(); add_runs(p, "     ".join("☐  " + o for o in opts), 10)

def docx_item(d, it, width=6.7):
    from docx.shared import Pt, Inches
    k = it[0]
    if k == "h2":
        d.add_heading(B.smart(it[1]), level=1)
        if it[2]: p = d.add_paragraph(); add_runs(p, it[2], 9.5, MUTED)
    elif k == "h3": d.add_heading(B.smart(it[1]), level=2)
    elif k == "p": p = d.add_paragraph(); add_runs(p, it[1], 9.5, MUTED)
    elif k == "note": callout(d, it[1], [it[2]])
    elif k == "f":
        p = d.add_paragraph(); add_runs(p, it[1], 9.5, NAVY, True)
        if len(it) > 4 and it[4]: add_runs(p, " " + it[4], 9, MUTED)
        p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
        ruled(None, it[2], width, d); spacer(d, 5)
    elif k == "row":
        cols = len(it[1]); t = d.add_table(rows=2, cols=cols); t.autofit = False
        tot = sum(x[3] for x in it[1])
        for i, (label, n, fid, wg) in enumerate(it[1]):
            wi = (width - 0.1 * (cols - 1)) * wg / tot
            c = t.cell(0, i); c.width = Inches(wi); c.paragraphs[0].text = ""; add_runs(c.paragraphs[0], label, 9.5, NAVY, True)
            c.paragraphs[0].paragraph_format.keep_with_next = True
            c2 = t.cell(1, i); c2.width = Inches(wi); borders(c2, left=(8, "6F8498"), right=(8, "6F8498"), top=(8, "6F8498"), bottom=(8, "6F8498"))
            from docx.oxml import OxmlElement
            from docx.oxml.ns import qn
            trPr = t.rows[1]._tr.get_or_add_trPr()
            if i == 0:
                h = OxmlElement("w:trHeight"); h.set(qn("w:val"), str(int(DOCX_LINE * 20 * it[1][0][1]))); h.set(qn("w:hRule"), "exact"); trPr.append(h)
        spacer(d, 5)
    elif k == "chk": ck_par(d, it[1], it[2], it[4])
    elif k == "blk":
        p = d.add_paragraph(); add_runs(p, it[1].upper(), 8.5, BLUE, True); p.paragraph_format.keep_with_next = True
        for x in it[2]: docx_item(d, x, width)

def docx_ws(path):
    from docx.shared import Pt, Inches
    d = docx_common(); set_props(d, W.TITLE + " — Zay-Marie Press", "Bible Character Studies")
    docx_header(d, "WORKSHEET")
    for pi, items in enumerate(W.PAGES):
        if pi == 0: docx_top(d, W.KICKER, W.TITLE, W.SUBTITLE)
        n0 = len(d.paragraphs)
        for it in items: docx_item(d, it)
        if pi > 0: d.paragraphs[n0].paragraph_format.page_break_before = True

    p = d.add_paragraph(); add_runs(p, "*" + IMPRINT + "*", 8.5, MUTED)
    d.save(path)

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    gh = guide_html(); to_pdf(gh, out / "Study_It_Yourself_Guide.pdf", out / "Study_It_Yourself_Guide.html")
    wh, fids = ws_html()
    geo = to_pdf(wh, out / "Character_Study_Worksheet.pdf", out / "Character_Study_Worksheet.html", geometry=True)
    json.dump(dict(geo=geo, fids=fids), open(out / "geo.json", "w"))
    print("overflow pages:", geo["over"])
    make_fillable(out / "Character_Study_Worksheet.pdf", out / "Character_Study_Worksheet_Fillable.pdf", geo, fids)
    docx_guide(out / "Study_It_Yourself_Guide.docx"); docx_ws(out / "Character_Study_Worksheet.docx")
    print("done", len(fids), "fields")
