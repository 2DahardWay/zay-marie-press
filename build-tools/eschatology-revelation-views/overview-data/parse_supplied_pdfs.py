import json,re,sys
docs=json.load(open('docs.json')); vv=json.load(open('vv.json'))
def cl(s):
    s=re.sub(r'\s*\n\s*',' ',s or '').strip()
    s=re.sub(r'(?<=[A-Za-z0-9])- (?=[A-Za-z0-9])','-',s)
    s=re.sub(r'\bFrameworks\b','approaches',s); s=re.sub(r'\b(\w+) Framework\b',r'\1',s)
    s=re.sub(r'\bframeworks\b','approaches',s); s=re.sub(r'\bframework\b','approach',s)
    s=s.replace('Framework','approach')
    return re.sub(r'\s+',' ',s)
def key(sub): return [k for k in docs if sub in k][0]
FOOT=re.compile(r'^Book of Revelation\s+[—–-]')
def blocks(doc,skip=1):
    out=[];buf=[];kind=None;n=0
    def flush():
        nonlocal buf
        if buf:
            t=cl(' '.join(buf))
            out.append({'k':'p','t':t}); buf=[]
    first=True
    for pg in docs[key(doc)]:
        for k,v in pg:
            if k=='x':
                if FOOT.match(v): continue
                if n<skip: n+=1; continue
                v=cl(v)
                if re.match(r'^(Part \d|\d\. )',v): flush(); out.append({'k':'h','t':v}); continue
                if v.startswith('•'): flush(); buf=[v[1:].strip()]; out.append({'k':'bs'}); continue
                buf.append(v)
            else:
                flush(); out.append({'k':'t','rows':v})
    flush()
    # collapse bullets: marker 'bs' precedes the paragraph that follows -> mark next p as bullet
    res=[];mark=False
    for b in out:
        if b['k']=='bs': mark=True; continue
        if b['k']=='p' and mark: b['k']='b'; mark=False
        res.append(b)
    return res
def table(rows,drop_hdr=True,reorder=None):
    hdr=[cl(c) for c in rows[0]]; body=[]
    for r in rows[1:]:
        if [cl(c) for c in r]==hdr: continue
        body.append([cl(c) for c in r])
    if reorder: hdr=[hdr[i] for i in reorder]; body=[[r[i] for i in reorder] for r in body]
    return hdr,body
def merge_tables(bl):
    ts=[b['rows'] for b in bl if b['k']=='t']
    hdr=None;body=[]
    for t in ts:
        h,b=table(t)
        hdr=hdr or h
        body+=b
    return hdr,body
LIB={}
# overview
ov=docs[key('Master_Overview')]
rows=[]
for pg in ov:
    for k,v in pg:
        if k=='t' and cl(v[0][0])=='Chapter & Theme':
            for r in v[1:]:
                if cl(r[0])=='Chapter & Theme': continue
                lines=[l.strip() for l in r[0].split('\n')]
                ch=int(re.match(r'Ch\. (\d+)',lines[0]).group(1)); ref=lines[-1]
                theme=cl(' '.join(lines[1:-1]))
                c=[cl(x) for x in r[1:]]  # P,F,H,I
                rows.append(dict(ch=ch,theme=theme,ref=ref.strip('()'),v=[c[0],c[2],c[1],c[3]]))
heads=[cl(c).replace(' approach','') for c in ov[0][0][1][0]] if False else None
t0=[v for k,v in ov[0] if k=='t'][0]
LIB['overview']=dict(rows=rows,lens=[cl(c) for c in t0[1]]) # focus lines P,F,H,I
# fix: lens order to P,H,F,I
l=LIB['overview']['lens']; LIB['overview']['lens']=[l[0],l[2],l[1],l[3]]
# disputed
disp=[]
for sub,title in [('7_4_8','The 144,000 (Revelation 7:4–8 and 14:1–5)'),('11_3_12','The Two Witnesses (Revelation 11:3–12)'),('13_18','The Number 666 (Revelation 13:18)'),('17_9_11','Seven Mountains, Seven Kings (Revelation 17:9–11)'),('Disputed_Passage','The Thousand Years (Revelation 20:1–6)')]:
    kk=[k for k in docs if sub in k][0]
    docname=kk
    bl=blocks(kk.replace('',''),skip=2) if False else None
    # manual
    pgs=docs[kk]; lead=[];qs=None
    for k,v in pgs[0]:
        if k=='x' and v.startswith('Core Exegetical'): qs=v
        elif k=='x' and qs is not None and not FOOT.match(v): qs+=' '+v
        elif k=='x' and not FOOT.match(v) and v.startswith('How Nine'): lead=cl(v)
    qs=cl(qs)
    hdr,body=merge_tables([{'k':'t','rows':v} for pg in pgs for k,v in pg if k=='t'])
    q=qs.split(': ',1)[1]; qlist=[cl(x) for x in q.split(' | ')]
    disp.append(dict(id=sub,title=title,lead=lead,qs=qlist,cols=hdr,rows=body))
LIB['disputed']=disp
# writers
def writers(sub):
    kk=[k for k in docs if sub in k][0]; groups=[];cur=None
    for pg in docs[kk]:
        for k,v in pg:
            if k=='x' and re.match(r'^\d\. ',v): cur=dict(title=cl(v.split('. ',1)[1]),focus='',cols=[],rows=[]); groups.append(cur)
            elif k=='x' and v.startswith('Core Focus'): cur['focus']=cl(v.split(':',1)[1])
            elif k=='t':
                h,b=table(v); cur['cols']=h; cur['rows']=b
    return groups
LIB['classical']=writers('Classical_Writers'); LIB['modern']=writers('Modern_Writers')
# debates
dg=docs[key('Scholars_and_Debates')]; views=[];summ=[]
for pg in dg:
    tb=[v for k,v in pg if k=='t']
    if len(tb)>=2:
        a,b=tb[0],tb[1]
        title=cl(a[0][0]).split('. ',1)[1]
        prem=cl(a[1][0]).replace('Core Premise: ','')
        prop=[cl(x) for x in a[2][0].split('•')][1:]
        ag=[cl(x) for x in b[1][0].split('•') if cl(x)]; dis=[cl(x) for x in b[1][1].split('•') if cl(x)]
        views.append(dict(title=title,premise=prem,proponents=prop,agree=ag,disagree=dis,agreeH=cl(b[0][0]),disH=cl(b[0][1])))
bl=[]; txt=[]
for pg in dg[3:]:
    for k,v in pg:
        if k=='x' and not FOOT.match(v): txt.append(v)
s=' '.join(txt); 
parts=[cl(x) for x in re.split(r'•',s)]
LIB['debates']=dict(views=views,summaryTitle=cl(parts[0]),summary=parts[1:])
# symbols
sym=[]
for pg in docs[key('Symbol_Reference')]:
    for k,v in pg:
        if k=='t':
            for r in v:
                if cl(r[0])=='Symbol & Reference': continue
                lines=[x.strip() for x in r[0].split('\n')]
                ref=lines[-1] if lines[-1].startswith('(') else ''
                name=cl(' '.join(lines[:-1] if ref else lines))
                c=[cl(x) for x in r[1:]]  # P,F,H,I,RD
                sym.append(dict(sym=name,ref=ref.strip('()'),v=[c[0],c[2],c[1],c[3]],rd=c[4]))
LIB['symbols']=sym
# right division
def rd(sub,skip=1):
    return blocks(sub,skip)
def conv(bl):
    out=[]
    for b in bl:
        if b['k']=='t':
            h,body=table(b['rows']); out.append(dict(k='t',cols=h,rows=body))
        else: out.append(b)
    return out
LIB['rd']=dict(overlap=conv(blocks('Right_Division_Acts_Overlap',2)),churches=conv(blocks('2_3_Seven_Churches',2)),late=conv(blocks('4_22_Right_Division',2)))
json.dump(LIB,open('out/lib.json','w'),ensure_ascii=False,indent=1)
# verse
vo={}
for n,rows in vv.items():
    vo[int(n)]=[dict(r=cl(x['ref']),s=cl(x['sec']) if x['sec'] else None,v=[cl(c) for c in x['v']]) for x in rows]
json.dump(vo,open('out/vv.json','w'),ensure_ascii=False)
print('ov',len(LIB['overview']['rows']),'disp',[(d['id'],len(d['rows']),len(d['qs'])) for d in disp],'cl',[ (g['title'],len(g['rows'])) for g in LIB['classical']],'mo',[len(g['rows']) for g in LIB['modern']],'views',len(views),'sym',len(sym))
print(LIB['debates']['summaryTitle'],LIB['debates']['summary'])
for k in ('overlap','churches','late'):
    print('==',k,[(b['k'],(b.get('t') or str(len(b.get('rows',[]))))[:90]) for b in LIB['rd'][k]])
