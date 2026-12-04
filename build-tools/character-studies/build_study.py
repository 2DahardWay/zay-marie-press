#!/usr/bin/env python3
"""Zay-Marie Press Bible Character Study: visual master builder (prototype).

Markdown source (approved content, never edited here) -> HTML -> tagged PDF via Chromium.
Formatting only. Text is carried through character for character; the only
typographic change is curly quotes/apostrophes, and the integrity check
(check_integrity.py) normalizes those back and diffs the PDF text against the source.

usage: python3 build_study.py source/david.md out/david.pdf [--html out/david.html]
"""
import html, re, sys, pathlib, argparse
KEEP_STORY = False  # a source may add <!-- keep-storyline --> to hold Place in God's Storyline on one page
KEEP_LEN = 380  # list items shorter than this are kept on one page; a source may raise it with <!-- keep-len: N -->

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
FONTS = REPO / "fonts"
LOGO = REPO / "assets" / "zay-marie-press-logo.png"

BLUE, GREEN, INK, NAVY = "#0B4278", "#176536", "#1B2A3D", "#1B3350"

# ---------- typography helpers ----------
def smart(s):
    out = []
    for i, ch in enumerate(s):
        prev = s[i - 1] if i else " "
        if ch == '"':
            out.append("“" if prev in " \t\n([—–*/" else "”")
        elif ch == "'":
            out.append("‘" if (prev in " \t\n([—–*" and i + 1 < len(s) and s[i + 1].isalpha()) else "’")
        else:
            out.append(ch)
    return "".join(out)

REF = re.compile(r"\(((?:[1-3] )?(?:[A-Z][a-z]+ ){0,3}\d+:\d+[^()]*|\d+:\d+[^()]*)\)")

def inline(s):
    s = smart(s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = REF.sub(lambda m: '<span class="ref">' + m.group(0) + "</span>", s)
    return s

def plain(s):
    return re.sub(r"\*+", "", s)

# ---------- markdown -> HTML ----------
def convert(md):
    lines = [l.rstrip() for l in md.split("\n")]
    kicker = name = subtitle = None
    body, panel = [], []
    sections = []   # list of (title, [html])
    cur = None
    i, state = 0, "head"
    pending_list = None

    def flush_list():
        nonlocal pending_list
        if pending_list:
            tag, items = pending_list
            lis = "".join(
                f'<li class="{"short" if len(plain(t)) < KEEP_LEN else "long"}">{inline(t)}</li>' for t in items)
            (cur if cur is not None else body).append(f"<{tag}>{lis}</{tag}>")
            pending_list = None

    for raw in lines:
        l = raw.strip()
        if l.startswith("<!--"):      # completion marker / comments are never reader text
            continue
        if not l or l == "---":
            flush_list(); continue
        if l.startswith("# "):
            if kicker is None:
                kicker = l[2:].strip()
            else:
                name = l[2:].strip(); state = "sub"
            continue
        if l.startswith("## "):
            flush_list()
            t = l[3:].strip()
            if name is None:
                name = t; state = "sub"; continue
            cur = []; sections.append((t, cur)); state = "body"; continue
        if l.startswith("### "):
            flush_list()
            (cur if cur is not None else body).append(f'<h3>{inline(l[4:].strip())}</h3>'); continue
        if state == "sub" and subtitle is None and l.startswith("*") and l.endswith("*"):
            subtitle = l.strip("*"); state = "panel"; continue
        if state == "panel":
            panel.append(f"<p>{inline(l)}</p>"); continue
        m = re.match(r"^(\d+)\.\s+(.*)", l)
        if m:
            if not pending_list or pending_list[0] != "ol":
                flush_list(); pending_list = ("ol", [])
            pending_list[1].append(m.group(2)); continue
        if l.startswith("- "):
            if not pending_list or pending_list[0] != "ul":
                flush_list(); pending_list = ("ul", [])
            pending_list[1].append(l[2:]); continue
        flush_list()
        cls = ""
        if re.fullmatch(r"\*[^*].*[^*]\*", l) and not l.startswith("*Copyright") and not l.startswith("*One God"):
            cls = ' class="sublead"'
        elif l.startswith("*One God"):
            cls = ' class="closing"'
        elif l.startswith("*Copyright"):
            cls = ' class="imprint"'
        (cur if cur is not None else body).append(f"<p{cls}>{inline(l)}</p>")
    flush_list()
    return kicker, name, subtitle, panel, sections

def font_faces():
    f = lambda n, w, s: (f"@font-face{{font-family:'Roboto';src:url('file://{FONTS}/{n}');"
                         f"font-weight:{w};font-style:{s};}}")
    return "".join([f("Roboto-Regular.ttf", 400, "normal"), f("Roboto-Italic.ttf", 400, "italic"),
                    f("Roboto-Bold.ttf", 700, "normal"), f("Roboto-BoldItalic.ttf", 700, "italic")])

CSS = """
%FONTS%
:root{--blue:%BLUE%;--green:%GREEN%;--ink:%INK%;--navy:%NAVY%;--muted:#44566A;--line:#C5D1DD;--tint:#F0F4F8}
*{box-sizing:border-box}
html{font-family:'Roboto',sans-serif;color:var(--ink);font-size:10.5pt;line-height:1.5;
  font-variant-numeric:lining-nums;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0}
@page{size:Letter;margin:0.8in 0.9in 0.95in 0.9in;
  @bottom-center{content:"ZAY-MARIE PRESS FREE RESOURCES \\2022  " counter(page);
    font:400 8pt 'Roboto',sans-serif;letter-spacing:.08em;color:#44566A;vertical-align:top;padding-top:10pt}
  @top-left{content:"BIBLE CHARACTER STUDY \\00B7  %NAME_UC%";font:700 8pt 'Roboto',sans-serif;
    letter-spacing:.1em;color:%BLUE%;vertical-align:bottom;padding-bottom:8pt;border-bottom:.75pt solid #C5D1DD}
  @top-right{content:"";border-bottom:.75pt solid #C5D1DD}
}
@page :first{@top-left{content:none;border:0}@top-right{content:none;border:0}}
.masthead{display:flex;align-items:center;justify-content:space-between;
  border-bottom:2.5pt solid var(--blue);padding-bottom:4pt;margin-bottom:18pt;position:relative}
.masthead::after{content:"";position:absolute;left:0;bottom:-2.5pt;width:64pt;height:2.5pt;background:var(--green)}
.masthead img{display:block;width:150pt;height:auto;margin:-10pt 0 -8pt 0}
.masthead .tag{text-align:right;font-size:8.5pt;letter-spacing:.14em;font-weight:700;color:var(--blue);line-height:1.5}
.masthead .tag span{display:block;font-weight:400;letter-spacing:.06em;color:var(--muted)}
.kicker{font-size:9pt;font-weight:700;letter-spacing:.2em;color:var(--green);margin:0 0 4pt}
h1{font-size:31pt;line-height:1.08;font-weight:700;color:var(--blue);margin:0 0 6pt;overflow-wrap:break-word}
.subtitle{font-size:13.5pt;line-height:1.35;font-style:italic;color:var(--navy);margin:0 0 14pt}
.panel{background:var(--tint);border-left:4pt solid var(--blue);padding:9pt 13pt 3pt;margin:0 0 6pt;break-inside:avoid}
.panel p{margin:0 0 7pt}
h2{font-size:11.5pt;line-height:1.25;font-weight:700;text-transform:uppercase;letter-spacing:.09em;
  color:var(--blue);margin:22pt 0 9pt;padding-bottom:4pt;border-bottom:1pt solid var(--line);
  position:relative;break-after:avoid;break-inside:avoid}
h2::after{content:"";position:absolute;left:0;bottom:-1.5pt;width:44pt;height:3pt;background:var(--green)}
h3{font-size:10.5pt;font-weight:700;color:var(--navy);margin:12pt 0 4pt;break-after:avoid}
p{margin:0 0 7pt;orphans:3;widows:3}
strong{font-weight:700}
p>strong:first-child,li>strong:first-child,.panel strong:first-child{color:var(--blue)}
.ref{font-size:.92em;color:var(--muted);white-space:normal}
p.sublead{font-style:italic;color:var(--navy);margin:9pt 0 3pt;break-after:avoid}
ul,ol{margin:0 0 8pt;padding-left:17pt}
li{margin:0 0 4.5pt;padding-left:3pt;orphans:3;widows:3}
li.short{break-inside:avoid}
ul>li:last-child,ol>li:last-child{break-before:avoid}
ul,ol{break-before:avoid}
ul li::marker{color:var(--green);font-size:1.05em}
ol li::marker{color:var(--blue);font-weight:700}
p.closing{font-style:italic;color:var(--blue);border-left:3pt solid var(--green);padding:2pt 0 2pt 10pt;margin:10pt 0 6pt}
.keep{break-inside:avoid}
p:has(+p.closing){break-after:avoid}
p.imprint{font-size:8.5pt;line-height:1.45;font-style:italic;color:var(--muted);border-top:1pt solid var(--line);
  padding-top:8pt;margin:22pt 0 0}
"""

def build_html(md, title_override=None):
    global KEEP_STORY
    KEEP_STORY = '<!-- keep-storyline -->' in md
    kicker, name, subtitle, panel, sections = convert(md)
    tail = [s for s in sections if s[0].upper() in ("GO DEEPER",)]
    parts = []
    for idx, (t, content) in enumerate(sections):
        inner = "".join(content)
        sid = "s%d" % idx
        sec = f'<section aria-labelledby="{sid}"><h2 id="{sid}">{inline(t)}</h2>{inner}</section>'
        if KEEP_STORY and t.upper().startswith("PLACE IN GOD"):
            sec = f'<div class="keep">{sec}</div>'
        parts.append(sec)
    # keep Go Deeper together with the imprint that closes it
    IMPRINT = ("Copyright \u00a9 2026 Alexander S. Marien. All rights reserved. Published by Zay-Marie Press. "
               "Free for the personal use of the reader; no part may be reproduced or distributed without permission. "
               "Scripture quotations are from the King James Version (KJV).")
    if parts and not any('class="imprint"' in x for x in parts):
        parts[-1] = parts[-1].replace('</section>', f'<p class="imprint">{IMPRINT}</p></section>')
    if parts:
        last = parts[-1]
        m = re.search(r'<p class="imprint">.*?</p>', last)
        if m:
            imprint = m.group(0)
            last = last.replace(imprint, "")
            parts[-1] = f'<div class="keep">{last}{imprint}</div>'
    css = (CSS.replace("%FONTS%", font_faces()).replace("%BLUE%", BLUE).replace("%GREEN%", GREEN)
           .replace("%INK%", INK).replace("%NAVY%", NAVY)
           .replace("%NAME_UC%", plain(name).upper().replace('"', '\\"')))
    title = title_override or f"Bible Character Study: {plain(name)} — Zay-Marie Press"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{html.escape(title)}</title><meta name="author" content="Alexander S. Marien">
<meta name="description" content="Bible Character Study: {html.escape(plain(name))}. Zay-Marie Press free resource.">
<style>{css}</style></head><body>
<header class="masthead"><img src="file://{LOGO}" alt="Zay-Marie Press logo: ZM monogram with the tagline Where the Bible Means What It Says.">
<div class="tag">BIBLE CHARACTER STUDIES<span>A Zay-Marie Press free resource</span></div></header>
<main><article aria-labelledby="study-title">
<p class="kicker">{inline(kicker)}</p><h1 id="study-title">{inline(name)}</h1>
<p class="subtitle">{inline(subtitle or '')}</p>
<div class="panel">{''.join(panel)}</div>
{''.join(parts)}
</article></main></body></html>"""

def to_pdf(html_text, pdf_path, html_path=None):
    from playwright.sync_api import sync_playwright
    hp = pathlib.Path(html_path or str(pdf_path).replace(".pdf", ".html"))
    hp.write_text(html_text, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto("file://" + str(hp.resolve()))
        pg.evaluate("document.fonts.ready")
        pg.pdf(path=str(pdf_path), prefer_css_page_size=True, print_background=True,
               tagged=True, outline=True)
        b.close()

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("pdf"); ap.add_argument("--html")
    a = ap.parse_args()
    md = pathlib.Path(a.src).read_text(encoding="utf-8")
    _m = re.search(r"<!-- keep-len: (\d+) -->", md)
    if _m:
        globals()["KEEP_LEN"] = int(_m.group(1))
    to_pdf(build_html(md), a.pdf, a.html)
    print("built", a.pdf)
