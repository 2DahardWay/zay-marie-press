"""Write an approved hero batch into the Companion pages; replaces only the hero detail-copy paragraphs.
Usage: python3 apply_hero.py [batch ...]   (default: hero_batch1)"""
import re,sys,os,importlib
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
root=os.path.join(here,'..','..')
OVERRIDE={'songofsolomon':'packet-song-of-solomon.html'}
def page(slug):
    if slug in OVERRIDE: return OVERRIDE[slug]
    m=re.match(r'^(\d)([a-z].*)$',slug)
    return f'packet-{m.group(1)}-{m.group(2)}.html' if m else f'packet-{slug}.html'
pat=re.compile(r'(<p class="detail-subtitle">[^<]*</p>)(?:<p class="detail-copy">.*?</p>)+(<div class="detail-buyline">)',re.S)
for b in (sys.argv[1:] or ['hero_batch1']):
    for slug,paras in importlib.import_module(b).HERO.items():
        f=os.path.join(root,page(slug)); s=open(f,encoding='utf-8').read()
        new=''.join(f'<p class="detail-copy">{p}</p>' for p in paras)
        s2,n=pat.subn(lambda m:m.group(1)+new+m.group(2),s)
        assert n==1,slug
        open(f,'w',encoding='utf-8').write(s2); print('ok',b,page(slug))
