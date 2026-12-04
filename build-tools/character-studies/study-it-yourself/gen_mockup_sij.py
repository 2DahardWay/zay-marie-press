#!/usr/bin/env python3
"""Local mockup only: copy of bible-character-studies.html with the Study It Yourself companion block. Never edits the repo page."""
import pathlib,sys
R=pathlib.Path(__file__).resolve().parents[3]; out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
s=(R/'bible-character-studies.html').read_text(encoding='utf-8')
O=out.parent  # study-it-yourself/out
D=O/'final'; G='file://'+str(D/'Bible_Character_Study_It_Yourself_Guide.pdf'); GD='file://'+str(D/'Bible_Character_Study_It_Yourself_Guide.docx'); W='file://'+str(D/'Bible_Character_Study_Worksheet_Printable.pdf'); E_='file://'+str(D/'Bible_Character_Study_Worksheet_Editable.docx')
css="""<style>.sij{max-width:1040px;margin:0 auto 26px;background:#fff;border:1px solid #cbd5cc;border-left:6px solid #0B4278;padding:20px 24px;display:grid;grid-template-columns:1.4fr 1fr;gap:18px 28px;align-items:center}
.sij .eyebrow{color:#0B4278;font-size:.72rem;letter-spacing:.14em;font-weight:700;margin-bottom:4px}.sij h2{margin:0 0 8px;color:#143823;font-size:1.35rem}.sij p{margin:0 0 6px;color:#26342d;line-height:1.5}
.sij .cs-actions{display:flex;flex-wrap:wrap;gap:10px}.sij .cs-btn{flex:1 1 150px}.sij .note{font-size:.88rem;color:#44566A}
@media(max-width:760px){.sij{grid-template-columns:1fr}}</style>"""
block=f'''<section class="sij" aria-labelledby="sij-t"><div><div class="eyebrow">COMPANION RESOURCE</div><h2 id="sij-t">Study It Yourself</h2>
<p>Learn to study any person in Scripture the way these studies do: start with the passages, keep context and boundaries in view, and reach a conclusion only after the evidence. A short Guide explains the method, and a reusable Worksheet lets you work through any person.</p>
<p class="note">A blank field can be a correct answer. Scripture may simply not tell us.</p></div>
<div class="cs-actions"><a class="cs-btn cs-read" href="{G}" aria-label="Read the Study-It-Yourself Guide in the PDF viewer">Read the Guide</a>
<a class="cs-btn cs-dl" href="{G}" download aria-label="Download the Study-It-Yourself Guide (PDF)">Download the Guide</a>
<a class="cs-btn cs-dl" href="{W}" download aria-label="Download the printable Worksheet (PDF)">Download Printable Worksheet</a>
<a class="cs-btn cs-dl" href="{E_}" download aria-label="Download the editable Worksheet (Word document)">Download Editable Worksheet</a></div>
<p class="note" style="grid-column:1/-1;margin:0">The editable Word version is formatted in Roboto. If Roboto is not installed, Word may substitute another font.</p></section>'''
marker='<div class="cs-tools">'
assert marker in s
s=s.replace('</head>',css+'</head>',1).replace(marker,block+marker,1)
s=s.replace('<head>','<head><base href="file://'+str(R)+'/">',1)
(out/'bible-character-studies-mockup.html').write_text(s,encoding='utf-8'); print('ok')
