# -*- coding: utf-8 -*-
import json,sys
sys.path.insert(0,'.')
import stops as S, geo
from chk import text
def vs(ref): return [{'c':c,'v':v,'t':t} for c,v,t in text(ref)]
maps=[]
for m in S.MAPS:
    sts=[]
    mine=[t for t in S.S if t[0].startswith({'lands':'l-','israel':'is-','routes':'r-','david':'d-','samson':'sm-','ruth':'ru-','elijah':'e-','churches':'c-','acts11':'a11-'}[m['id']])]
    for i,t in enumerate(mine,1):
        id,ph,lab,now,la,lo,loc,refs,hap,sil=t
        sts.append(dict(**({'card':S.CARDS[id]} if id in getattr(S,'CARDS',{}) else {}),**({'also':S.CARDS[id]['also']} if id in getattr(S,'CARDS',{}) and S.CARDS[id].get('also') else {}),id=id,n=i,ph=ph,label=lab,now=now,lat=la,lon=lo,loc=loc,happens=hap,silent=sil,passages=[{'ref':r,'vs':vs(r)} for r in refs]))
    g=geo.build(m['bbox'],m.get('coarse',False))
    maps.append(dict(pg=bool(m.get('pg')),lt=bool(m.get('lt')),moves=[dict(id=v['id'],title=v['title'],strip=v['strip'],ref=v['ref'],vv=v['vv'],change=v['change'],places=[dict(id=a,role=b) for a,b in v['places']],silent=v['silent'],vs=vs(v['ref'])) for v in m.get('moves',[])],regional=bool(m.get('regional')),regions=m.get('regions',{}),guided=bool(m.get('guided')),journey=bool(m.get('journey')),story=bool(m.get('story')),min=bool(m.get('min')),mgroups=m.get('mgroups',{}),mover=m.get('mover',{}),pn=bool(m.get('pn')),begin=m.get('begin',''),hero=m.get('hero',''),unit=m.get('unit',''),startp=m.get('startp',''),tlnote=m.get('tlnote',''),stages=m.get('stages',{}),span=m.get('span',''),id=m['id'],group=m['group'],tab=m['tab'],title=m['title'],sub=m['sub'],intro=m['intro'],silent=m['silent'],legs=m.get('legs',True),
        phases=[dict(id=p[0],name=p[1],sub=p[2],color=p[3]) for p in m['phases']],when=m.get('when',[]),
        views={k:[v[0],list(v[1])] for k,v in m['views'].items()},vkeys=list(m['views'].keys()),vorder=m['vorder'],start=m['start'],stops=sts,geo=g,zoom=m.get('zoom'),lines=[dict(n=n,p=[list(q) for q in pts]) for n,pts in m.get('lines',[])]))
DATA=json.dumps(dict(maps=maps,labels=S.LABELS,glob=S.GLOBAL_SILENT),ensure_ascii=False,separators=(',',':'))
TITLE="Bible Lands Atlas: Then and Now | Zay-Marie Press"
DESC="A free interactive atlas of the Bible’s lands: the land of Israel itself, the powers around it, the exodus and conquest, the stories of David, Samson, Ruth, Elijah and Elisha, the places named in Acts 11, and the seven churches of Asia, with the KJV passage at every stop and a Then and Now toggle."
CSS=open('page.css',encoding='utf-8').read()
JS=open('page.js',encoding='utf-8').read().replace('__DATA__',DATA)
BODY=open('body.html',encoding='utf-8').read()
HTML=f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/><title>{TITLE}</title><meta name="description" content="{DESC}"/><link rel="canonical" href="https://zaymariepress.com/bible-lands-atlas.html"/><link rel="icon" href="assets/zay-marie-press-favicon.png" type="image/png"/><meta property="og:title" content="{TITLE}"/><meta property="og:description" content="{DESC}"/><meta property="og:type" content="website"/><meta property="og:url" content="https://zaymariepress.com/bible-lands-atlas.html"/><meta property="og:image" content="https://zaymariepress.com/assets/share-site-default.jpg"/><meta name="twitter:card" content="summary_large_image"/><style>{CSS}</style>
</head><body>{BODY}<script>{JS}</script></body></html>"""
open('bible-lands-atlas.html','w',encoding='utf-8').write(HTML)
print(len(HTML),'bytes; maps',len(maps),'stops',sum(len(m['stops']) for m in maps))
