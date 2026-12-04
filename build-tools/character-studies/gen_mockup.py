#!/usr/bin/env python3
"""Local-only mockup of a 'Bible Character Studies' section inside a copy of resources.html.
Writes preview/resources-mockup.html (never touches resources.html). N = number of cards (10 or 24 stress)."""
import re,sys,html,pathlib
R=pathlib.Path(__file__).resolve().parents[2]; N=int(sys.argv[1]) if len(sys.argv)>1 else 10
out=sys.argv[2] if len(sys.argv)>2 else 'preview/resources-mockup.html'
P='[approved text to be supplied]'
import re as _re
def _src(slug):
    m=open(str(R/'build-tools/character-studies/source'/(slug+'.md')),encoding='utf-8').read()
    return _re.search(r'^\*(.+)\*$',m,_re.M).group(1), _re.search(r'\*\*Primary Scripture:\*\*\s*(.+)',m).group(1).strip()
NR='APPROVED SOURCE NOT RECOVERABLE'
def keyscr(r):
    # rule: the references that precede 'with' in the Primary Scripture line, first three semicolon items
    head=_re.split(r';?\s*with\s',r)[0].rstrip('.,; ')
    return '; '.join([x.strip() for x in head.split(';')][:3])
def rec(name,slug,g):
    s,r=_src(slug); return (name,s,keyscr(r),g,slug)
E=[rec("Abraham","abraham","Israel's line"),
rec("Joseph","joseph","Israel's line"),
rec("Moses","moses","Israel's line"),
rec("Rahab","rahab","Israel's line"),
rec("Ruth","ruth","Israel's line"),
rec("David","david","Israel's line"),
rec("John the Baptist","jtb","Israel's line"),
rec("Peter","peter","Israel's line"),
rec("Cornelius","cornelius","The Hinge: Acts"),
rec("Paul","paul","The Mystery Line")]
extra=[("Placeholder Name %d"%i,None,None,"Israel's line",None) for i in range(11,25)]
E=(E+extra)[:N]
cards=[]
for n,sub,ref,g,pdf in E:
    ph = sub is None
    subh = html.escape(sub) if sub else '<span class="cs-ph">'+NR+'</span>'
    nm=html.escape(n)
    FN={'paul':'Paul','joseph':'Joseph','rahab':'Rahab','peter':'Peter','moses':'Moses','ruth':'Ruth','abraham':'Abraham','david':'David','jtb':'John_the_Baptist','cornelius':'Cornelius'}
    fn='Bible_Character_Study_'+FN[pdf]+'.pdf' if pdf in FN else None
    read = (f'<a class="cs-btn cs-read" href="pdf-viewer.html?f=assets/{fn}" aria-label="Read the {nm} study in the PDF viewer">Read Study</a>' if fn else
            f'<span class="cs-btn cs-read cs-off" aria-disabled="true">Read Study (pending source)</span>')
    dl = (f'<a class="cs-btn cs-dl" href="assets/{fn}" download aria-label="Download the {nm} study (PDF)">Download PDF</a>' if fn else
          f'<span class="cs-btn cs-dl cs-off" aria-disabled="true">Download PDF (pending source)</span>')
    cards.append(f'''<li class="cs-card" data-group="{html.escape(g)}" data-name="{nm.lower()}"><span class="cs-grp">{html.escape(g)}</span>
<h3>{nm}</h3><p class="cs-sub">{subh}</p><p class="cs-ref"><span>Key Scripture</span> {html.escape(ref) if ref else '<span class="cs-ph2">'+NR+'</span>'}</p>
<div class="cs-actions">{read}{dl}</div></li>''')
CSS='''<style>
.cs-sec{padding:58px 0;background:#fff;border-top:1px solid #d5ddd6}.cs-sec .wrap{max-width:1240px}
.cs-head{max-width:820px;margin:0 auto 24px;text-align:center}.cs-head .eyebrow{color:#176536;margin-bottom:8px}
.cs-head h2{color:#0B4278;margin:0 0 12px}.cs-head p{color:#26342d;line-height:1.6;margin:0}
.cs-tools{display:flex;flex-wrap:wrap;gap:12px 16px;align-items:end;justify-content:center;margin:0 0 20px}
.cs-tools label{display:block;font-weight:700;font-size:.82rem;color:#1B3350;margin-bottom:4px}
.cs-tools input{min-height:44px;width:min(320px,100%);box-sizing:border-box;border:1px solid #8a9aa8;border-radius:4px;padding:8px 12px;font:inherit}
.cs-chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.cs-chip{min-height:44px;padding:8px 14px;border:1px solid #0B4278;background:#fff;color:#0B4278;border-radius:4px;font:inherit;font-weight:700;cursor:pointer}
.cs-chip[aria-pressed="true"]{background:#0B4278;color:#fff}
.cs-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px}
.cs-card{display:flex;flex-direction:column;min-width:0;border:1px solid #c5d1dd;border-top:5px solid #0B4278;background:#fff;padding:18px 18px 16px}
.cs-card[hidden]{display:none!important}
.cs-grp{font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:#176536;margin-bottom:6px}
.cs-card h3{margin:0 0 6px;color:#0B4278;font-size:1.3rem;line-height:1.15;overflow-wrap:anywhere}
.cs-sub{margin:0 0 10px;font-style:italic;color:#1B3350;line-height:1.4;font-size:.95rem}.cs-ph2{font-weight:400!important;color:#59645e!important;margin:0!important}.cs-ph{font-style:normal;color:#59645e}
.cs-ref{margin:0 0 16px;color:#26342d;font-size:.9rem}.cs-ref span{font-weight:700;color:#0B4278;margin-right:4px}
.cs-actions{margin-top:auto;display:flex;flex-wrap:wrap;gap:10px}
.cs-btn{flex:1 1 120px;min-height:44px;display:inline-flex;align-items:center;justify-content:center;border-radius:4px;padding:8px 12px;font-weight:700;text-decoration:none;box-sizing:border-box;text-align:center}
.cs-read{background:#0B4278;color:#fff!important;border:1px solid #0B4278}.cs-dl{background:#fff;color:#0B4278!important;border:1px solid #0B4278}
.cs-btn:focus-visible,.cs-chip:focus-visible,.cs-tools input:focus-visible{outline:3px solid #176536;outline-offset:2px}
.cs-off{background:#eef1f4!important;color:#44566A!important;border:1px dashed #8a9aa8!important;cursor:not-allowed;font-weight:400}
.cs-btn:hover{filter:brightness(.92)}
.cs-none{text-align:center;color:#26342d;margin:20px 0}
.cs-future{margin:28px auto 0;max-width:900px;border:2px dashed #8a9aa8;padding:14px 18px;background:#f6f8fa;color:#26342d}
.cs-future b{color:#1B3350}.cs-future .tag{display:inline-block;background:#1B3350;color:#fff;font-size:.7rem;letter-spacing:.1em;padding:2px 8px;margin-right:8px;font-weight:700}
.cs-mock{background:#fff3cd;border-bottom:1px solid #c9a227;color:#3d2e00;padding:8px 14px;text-align:center;font-weight:700;font-size:.85rem}
</style>'''
SEC=f'''<section class="cs-sec" id="bible-character-studies" aria-labelledby="cs-title"><div class="wrap">
<div class="cs-head"><div class="eyebrow">FREE STUDIES</div><h2 id="cs-title">Bible Character Studies</h2>
<p>These studies examine biblical people in context. Each one distinguishes what Scripture says about a person from what it does not say, and locates that person within the biblical storyline.</p></div>
<div class="cs-tools"><div><label for="cs-q">Find a person</label><input id="cs-q" type="search" placeholder="Name or Scripture" autocomplete="off"></div>
<div role="group" aria-label="Filter by place in the storyline" class="cs-chips"><button type="button" class="cs-chip" aria-pressed="true" data-g="All">All</button><button type="button" class="cs-chip" aria-pressed="false" data-g="Israel's line">Israel's line</button><button type="button" class="cs-chip" aria-pressed="false" data-g="The Hinge: Acts">The Hinge: Acts</button><button type="button" class="cs-chip" aria-pressed="false" data-g="The Mystery Line">The Mystery Line</button></div></div>
<p class="cs-none" id="cs-count" role="status" aria-live="polite">{N} studies</p>
<ul class="cs-grid" id="cs-grid">{"".join(cards)}</ul>
<div class="cs-future" role="note"><span class="tag">INTERNAL · FUTURE</span><b>Study It Yourself — Bible Character Study Worksheet.</b> Reserved slot. Not built, not linked, not public.</div>
</div></section>
<script>(function(){{var q=document.getElementById('cs-q'),cs=[].slice.call(document.querySelectorAll('.cs-card')),ch=[].slice.call(document.querySelectorAll('.cs-chip')),g='All',c=document.getElementById('cs-count');
function f(){{var s=q.value.trim().toLowerCase(),n=0;cs.forEach(function(x){{var ok=(g==='All'||x.dataset.group===g)&&(!s||x.textContent.toLowerCase().indexOf(s)>-1);x.hidden=!ok;if(ok)n++}});c.textContent=n+(n===1?' study':' studies')}}
q.addEventListener('input',f);ch.forEach(function(b){{b.addEventListener('click',function(){{g=b.dataset.g;ch.forEach(function(x){{x.setAttribute('aria-pressed',x===b)}});f()}})}})}})();</script>'''
t=(R/'resources.html').read_text(encoding='utf-8')
t=t.replace('<head>','<head><base href="../../../">',1) if '<head>' in t else re.sub(r'(<head[^>]*>)',r'\1<base href="../../../">',t,1)
t=t.replace('</head>',CSS+'</head>',1)
i=t.index('<section class="resource-library-section"'); t=t[:i]+SEC+t[i:]
t=t.replace('<body>','<body><div class="cs-mock">LOCAL DESIGN MOCKUP — NOT PUBLISHED. Production resources.html is unchanged.</div>',1) if '<body>' in t else re.sub(r'(<body[^>]*>)',r'\1<div class="cs-mock">LOCAL DESIGN MOCKUP — NOT PUBLISHED. Production resources.html is unchanged.</div>',t,1)
pathlib.Path(R/'build-tools/character-studies'/out).write_text(t,encoding='utf-8'); print('ok',out)
