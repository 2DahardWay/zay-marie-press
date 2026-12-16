"""Builds data.json from raw.json (tables pulled from the publisher's PDF with pdfplumber) and applies the few wording repairs
for line-break artifacts and one typo in the source ('an localized'). Run from the repo root: python3 -I build-tools/cults-world-religions/extract.py"""
import json,re
D='build-tools/cults-world-religions/'
r=json.load(open(D+'raw.json'))
FIX=[('Arian/ subordinationist','Arian/subordinationist'),('jnana- yoga','jnana-yoga'),('dying- and-rising','dying-and-rising'),
     ('son/ representative','son/representative'),('an localized expansion','a localized expansion'),('( ','('),(' )',')'),
     ('Rightly Divided KJV)','Rightly Divided KJV)')]
def fx(s):
    for a,b in FIX: s=s.replace(a,b)
    return s
title,sub=r['baseline'][0][0],''
m=re.match(r'The Biblical Baseline: (Biblical Christianity \(Rightly Divided KJV\)) (.*)',title)
base={'name':m.group(1),'tag':m.group(2),'cells':[fx(x[1]) for x in r['baseline'][1:]]}
FAM={1:'c',2:'c',3:'c',4:'c',5:'c',6:'c',7:'c',18:'c',19:'c',9:'w',10:'w',11:'w',12:'w'}
groups=[]
for i,g in enumerate(r['groups'],1):
    groups.append({'n':i,'name':fx(g['name']),'org':fx(g['org']),'fam':FAM.get(i,'o'),'cells':[fx(c) for c in g['cells']]})
ex=json.load(open(D+'extra.json'))
for k,g in enumerate(ex,21): groups.append({'n':k,'name':g['name'],'org':g['org'],'fam':g['fam'],'cells':g['cells']})
dn=json.load(open(D+'den.json'))
for k,g in enumerate(dn,26): groups.append({'n':k,'name':g['name'],'org':g['org'],'fam':'d','cells':g['cells']})
assert len(base['cells'])==8 and all(len(g['cells'])==8 for g in groups) and len(groups)==35
json.dump({'baseline':base,'cats':r['cats'],'groups':groups},open(D+'data.json','w'),ensure_ascii=False,indent=1)
print('ok',base['tag'])
