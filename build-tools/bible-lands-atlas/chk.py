import re,sys
sys.path.insert(0,'.')
from kjv import get
import stops as S
def parse(ref):
    m=re.match(r'(\d?\s?[A-Za-z]+) (\d+):(\d+)(?:[–-](\d+))?$',ref); b,ch,a,z=m.groups(); return b,int(ch),int(a),int(z or a)
def parse2(ref):
    # allow cross-chapter "Mark 11:20–12:44"
    m=re.match(r'(\d?\s?[A-Za-z]+) (\d+):(\d+)[–-](\d+):(\d+)$',ref)
    if m: b,c1,v1,c2,v2=m.groups(); return [(b,int(c1),int(v1),999),(b,int(c2),1,int(v2))]
    b,ch,a,z=parse(ref); return [(b,ch,a,z)]
def text(ref):
    out=[]
    for b,ch,a,z in parse2(ref):
        out+=[(ch,v,t) for v,t in get(b,ch,a,min(z,200))]
    return out
norm=lambda t:' '.join(re.sub(r'[^a-z0-9 ]','',re.sub(r'[“”‘’"\'—–-]',' ',t.lower())).split())
errs=0
def check(label,refs,texts):
    global errs
    corp=norm(' '.join(t for r in refs for _,_,t in text(r)))
    for r in refs:
        if not text(r): print('MISSING',label,r); errs+=1
    for t in texts:
        for q in re.findall(r'“([^”]+)”',t):
            qn=norm(q)
            if qn and qn not in corp: print('QUOTE?',label,q); errs+=1
for s in S.S: check(s[0],s[7],[s[8]]+s[9])
# Map 1 cards: every person must appear in the stop's own passages; quotes in card text must match them; places are reported for review.
ids={s[0]:s for s in S.S}
for k,cd in getattr(S,'CARDS',{}).items():
    if k not in ids: print('CARD for unknown stop',k); errs+=1; continue
    refs=ids[k][7]; corp=norm(' '.join(t for r in refs for _,_,t in text(r)))
    for p in cd['persons']:
        if norm(p) not in corp: print('PERSON NOT IN PASSAGES',k,p); errs+=1
    for p in cd.get('places',[])+cd.get('events',[]):
        if norm(p) not in corp and not re.search('“',p): print('  note (place/event label, review by hand):',k,p)
    for f in ('where','when','why','events','david','narr','role','says','ctx','churches','addr','comm','corr','cmd','warn','prom','key'):
        v=cd.get(f,'')
        if f=='says' and isinstance(v,list): v=' '.join(x[1] for x in v)
        if isinstance(v,list): v=' '.join(v)
        for q in re.findall(r'“([^”]+)”',v):
            if norm(q) not in corp: print('QUOTE?',k,f,q); errs+=1
# Passage Geography movements: quotes in change/strip must be in the movement's own passage; roles name only places that exist
for m in S.MAPS:
    for v in m.get('moves',[]):
        corp=norm(' '.join(t for _,_,t in text(v['ref'])))
        if not text(v['ref']): print('MISSING move',v['ref']); errs+=1
        for f in ('change','strip','title'):
            for q in re.findall(r'“([^”]+)”',v[f]):
                if norm(q) not in corp: print('QUOTE?',v['id'],f,q); errs+=1
        for sid,role in v['places']:
            if sid not in ids: print('UNKNOWN place in move',v['id'],sid); errs+=1
            else:
                refs=ids[sid][7]; pc=norm(' '.join(t for r in refs for _,_,t in text(r)))
                # the stop's own passages must include the movement's verses
                mv=set(vn for _,vn,_ in text(v['ref'])); sv=set(vn for r in refs for _,vn,_ in text(r))
                if not (mv & sv): print('MOVE/PLACE passages do not meet',v['id'],sid); errs+=1
print('stops',len(S.S),'errs',errs)
