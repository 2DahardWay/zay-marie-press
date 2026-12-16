import json,re,sys
sys.path.insert(0,'build-tools/synoptic-gospels')
from data import SECTIONS
B={}
for b in ['Matthew','Mark','Luke','John']:
    d=json.load(open('/tmp/kjvsrc/%s.json'%b)); B[b]={int(c['chapter']):max(int(v['verse']) for v in c['verses']) for c in d['chapters']}
errs=0
def ok(book,ch,v):
    return ch in B[book] and 1<=v<=B[book][ch]
def check(book,ref):
    lastc=None
    for part in re.split(r';\s*|,\s*',ref):
        part=part.strip()
        if not part: continue
        if ':' not in part: part='%s:%s'%(lastc,part)
        lastc=part.split(':')[0]
        m=re.fullmatch(r'(\d+):(\d+)(?:–(?:(\d+):)?(\d+))?',part)
        if not m: print('BAD FORM',book,ref,part); return 1
        c1,v1=int(m[1]),int(m[2]); c2=int(m[3]) if m[3] else c1; v2=int(m[4]) if m[4] else v1
        if not(ok(book,c1,v1) and ok(book,c2,v2)): print('BAD',book,ref); return 1
    return 0
n=0
for s in SECTIONS:
    for r in s[4]:
        n+=1
        for book,ref in zip(['Matthew','Mark','Luke'],r[1:4]):
            if ref: errs+=check(book,ref)
print('entries',n,'errs',errs)
