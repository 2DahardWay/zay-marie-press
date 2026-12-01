# -*- coding: utf-8 -*-
# Natural Earth projection for each atlas map. Set NE_GEOJSON to the geojson/ folder of a sparse clone of nvkelso/natural-earth-vector.
import json,math,os
G=os.environ.get('NE_GEOJSON','/home/claude/geo/ne/geojson/')
_cache={}
def load(f):
    if f not in _cache: _cache[f]=json.load(open(G+f))['features']
    return _cache[f]
class Proj:
    def __init__(s,bbox,width=1000.0):
        s.la0,s.la1,s.lo0,s.lo1=bbox
        s.C=math.cos(math.radians((s.la0+s.la1)/2))
        s.K=width/((s.lo1-s.lo0)*s.C)
        s.W=(s.lo1-s.lo0)*s.K*s.C; s.H=(s.la1-s.la0)*s.K
    def P(s,lon,lat): return ((lon-s.lo0)*s.K*s.C,(s.la1-lat)*s.K)
def clip(ring,pr):
    def cl(pts,inside,inter):
        out=[]
        for i in range(len(pts)):
            a,b=pts[i-1],pts[i]
            if inside(b):
                if not inside(a): out.append(inter(a,b))
                out.append(b)
            elif inside(a): out.append(inter(a,b))
        return out
    def ix(a,b,v): return (v,a[1]+(b[1]-a[1])*(v-a[0])/(b[0]-a[0]))
    def iy(a,b,v): return (a[0]+(b[0]-a[0])*(v-a[1])/(b[1]-a[1]),v)
    pts=[tuple(p[:2]) for p in ring]
    for ins,it in [(lambda p:p[0]>=pr.lo0,lambda a,b:ix(a,b,pr.lo0)),(lambda p:p[0]<=pr.lo1,lambda a,b:ix(a,b,pr.lo1)),(lambda p:p[1]>=pr.la0,lambda a,b:iy(a,b,pr.la0)),(lambda p:p[1]<=pr.la1,lambda a,b:iy(a,b,pr.la1))]:
        if not pts: break
        pts=cl(pts,ins,it)
    return pts
def path(rings,pr,dec=1):
    d=''
    for r in rings:
        r=clip(r,pr)
        if len(r)<3: continue
        d+='M'+'L'.join(('%.'+str(dec)+'f,%.'+str(dec)+'f')%pr.P(*p) for p in r)+'Z'
    return d
def polys(f,pr,name=None,key='name'):
    out=[]
    for ft in load(f):
        if name and ft['properties'].get(key) not in name: continue
        g=ft['geometry']
        if not g: continue
        ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for p in ps:
            for r in p:
                xs=[q[0] for q in r];ys=[q[1] for q in r]
                if max(xs)<pr.lo0 or min(xs)>pr.lo1 or max(ys)<pr.la0 or min(ys)>pr.la1: continue
                out.append(r)
    return out
def lines(f,pr,names):
    d=''
    for ft in load(f):
        if ft['properties'].get('name') not in names or not ft['geometry']: continue
        g=ft['geometry']; ls=g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]
        for l in ls:
            seg=[]
            for p in l+[None]:
                if p and pr.lo0<=p[0]<=pr.lo1 and pr.la0<=p[1]<=pr.la1: seg.append(p)
                else:
                    if len(seg)>1: d+='M'+'L'.join('%.1f,%.1f'%pr.P(*q) for q in seg)
                    seg=[]
    return d
SKIP={'Israel','Palestine'}  # country labels are left off for these two (editorial choice; see stops.py)
def countries(pr,coarse):
    f='ne_50m_admin_0_countries.geojson'
    out=[]
    for ft in load(f):
        nm=ft['properties']['NAME']
        if nm in SKIP or not ft['geometry']: continue
        g=ft['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        pts=[]
        for p in ps:
            r=clip(p[0],pr)
            if len(r)>=3: pts+=r
        if not pts: continue
        xs=[q[0] for q in pts];ys=[q[1] for q in pts]
        area=(max(xs)-min(xs))*(max(ys)-min(ys)); full=(pr.lo1-pr.lo0)*(pr.la1-pr.la0)
        if area<0.035*full: continue
        lx,ly=ft['properties']['LABEL_X'],ft['properties']['LABEL_Y']
        if not(pr.lo0+0.03*(pr.lo1-pr.lo0)<=lx<=pr.lo1-0.03*(pr.lo1-pr.lo0) and pr.la0+0.04*(pr.la1-pr.la0)<=ly<=pr.la1-0.04*(pr.la1-pr.la0)):
            lx,ly=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2
        x,y=pr.P(lx,ly); out.append(dict(name=nm,x=round(x,1),y=round(y,1)))
    return out
def build(bbox,coarse=False):
    pr=Proj(bbox)
    land='ne_50m_land.geojson' if coarse else 'ne_10m_land.geojson'
    lak='ne_50m_lakes.geojson' if coarse else 'ne_10m_lakes.geojson'
    riv='ne_50m_rivers_lake_centerlines.geojson' if coarse else 'ne_10m_rivers_lake_centerlines.geojson'
    lake_names={'Sea of Galilee','Dead Sea','Lake Urmia','Lake Van'} if coarse else {'Sea of Galilee','Dead Sea'}
    rivers={'Nile','Euphrates','Tigris','Jordan'}
    d=dict(land=path(polys(land,pr),pr),lakes=path(polys(lak,pr,lake_names),pr),rivers=lines(riv,pr,rivers),countries=countries(pr,coarse),
           proj=dict(lo0=pr.lo0,la1=pr.la1,K=round(pr.K,4),C=round(pr.C,6),W=round(pr.W,1),H=round(pr.H,1)))
    return d
if __name__=='__main__':
    import stops
    for m in stops.MAPS:
        b=build(m['bbox'],m.get('coarse',False)); print(m['id'],{k:(len(v) if isinstance(v,(str,list)) else v) for k,v in b.items()})
