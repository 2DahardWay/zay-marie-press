"""Write an approved About batch into the Companion pages.
Usage: python3 apply_about.py [batch ...]   (default: about_batch1; e.g. about_batch2)
Slugs are content-file slugs; page files use hyphens between a leading number and the name (1samuel -> packet-1-samuel.html)."""
import re,sys,os,importlib
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
root=os.path.join(here,'..','..')
OVERRIDE={'songofsolomon':'packet-song-of-solomon.html'}
def page(slug):
    if slug in OVERRIDE: return OVERRIDE[slug]
    m=re.match(r'^(\d)([a-z].*)$',slug)
    return f'packet-{m.group(1)}-{m.group(2)}.html' if m else f'packet-{slug}.html'
pat=re.compile(r'(<div class="eyebrow">ABOUT THIS COMPANION</div>)<h2>[^<]*</h2><p class="lead">.*?</p><p class="lead">.*?</p>(\n<div class="study-distinction">)',re.S)
for b in (sys.argv[1:] or ['about_batch1']):
    for slug,(h,p1,p2) in importlib.import_module(b).ABOUT.items():
        f=os.path.join(root,page(slug)); s=open(f,encoding='utf-8').read()
        s2,n=pat.subn(lambda m:m.group(1)+f'<h2>{h}</h2><p class="lead">{p1}</p><p class="lead">{p2}</p>'+m.group(2),s)
        assert n==1,slug
        open(f,'w',encoding='utf-8').write(s2); print('ok',b,page(slug))
