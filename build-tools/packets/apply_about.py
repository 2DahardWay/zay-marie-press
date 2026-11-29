import re,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from about_batch1 import ABOUT
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
for slug,(h,p1,p2) in ABOUT.items():
    f=os.path.join(root,f'packet-{slug}.html'); s=open(f,encoding='utf-8').read()
    pat=re.compile(r'(<div class="eyebrow">ABOUT THIS COMPANION</div>)<h2>[^<]*</h2><p class="lead">.*?</p><p class="lead">.*?</p>(\n<div class="study-distinction">)',re.S)
    new=r'\1<h2>%s</h2><p class="lead">%s</p><p class="lead">%s</p>\2'%(h,p1,p2)
    s2,n=pat.subn(lambda m:m.group(1)+f'<h2>{h}</h2><p class="lead">{p1}</p><p class="lead">{p2}</p>'+m.group(2),s)
    assert n==1,slug
    open(f,'w',encoding='utf-8').write(s2); print('ok',slug)
