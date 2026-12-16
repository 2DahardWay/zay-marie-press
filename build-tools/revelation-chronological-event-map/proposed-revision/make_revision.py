"""Revision 2 (proposed) of the Revelation Chronological Event Map chart.
Reads the LOCKED master read-only and writes a new file beside it. Run from the repo root:
  python3 -I build-tools/revelation-chronological-event-map/proposed-revision/make_revision.py
Changes only: the six heavy gold connectors (A seven bowls to the return, B Babylon to the marriage and supper, C marriage and supper to the return, D return to the binding, E thousand years to the great white throne, F great white throne to the new creation) redrawn as dashed gold connectors on the same routes; one added legend row ('Book order; chronological link is our reading')."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS=None
import os,hashlib,sys
MASTER='build-tools/revelation-chronological-event-map/production-master-LOCKED/revelation-chronological-event-map-production-master-22500x4500-300ppi.png'
OUT='build-tools/revelation-chronological-event-map/production-master-REV2-APPROVED/revelation-chronological-event-map-production-master-REV2-22500x4500-300ppi.png'
h0=hashlib.sha256(open(MASTER,'rb').read()).hexdigest()
im=np.array(Image.open(MASTER).convert('RGB'))
GOLD=(202,168,95)
r,g,b=[im[...,i].astype(int) for i in range(3)]
goldm=((r>170)&(g>130)&(g<200)&(b<130)&(r-b>80))
def erase_rect(x0,y0,x1,y1):
    m=(goldm[y0:y1,x0:x1]).astype(np.uint8)
    m=cv2.dilate(m,np.ones((7,7),np.uint8))*255
    sub=np.ascontiguousarray(im[y0:y1,x0:x1])
    im[y0:y1,x0:x1]=cv2.inpaint(sub,m,6,cv2.INPAINT_TELEA)
# erase A (three segments), C,D,E,F
erase_rect(13040,960,14200,1040)       # A top run + head
erase_rect(13120,1040,13165,2440)      # A vertical
erase_rect(13040,2405,13165,2440)      # A bottom stub
for x0 in (14075,16115,18388,19400):
    erase_rect(x0-5,1960,x0+140,2040)
def over(draw_fn,x0,y0,x1,y1,S=4):
    w,h=x1-x0,y1-y0
    big=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(big)
    draw_fn(d,lambda x,y:((x-x0)*S,(y-y0)*S),S)
    small=big.resize((w,h),Image.LANCZOS)
    base=Image.fromarray(im[y0:y1,x0:x1]).convert('RGBA'); base.alpha_composite(small)
    im[y0:y1,x0:x1]=np.array(base.convert('RGB'))
W=8; DASH=30; GAP=20
def dashed(d,P,S,pts,end_tip):
    # pts polyline ending at line end (before head). draw dashes by arclength
    import math
    segs=[];tot=0
    for a,b in zip(pts[:-1],pts[1:]):
        L=math.dist(a,b);segs.append((a,b,L));tot+=L
    pos=0;on=True;
    t=0.0
    def pt(s):
        acc=0
        for a,b,L in segs:
            if s<=acc+L: f=(s-acc)/L; return (a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)
            acc+=L
        return pts[-1]
    s=0
    while s<tot:
        e=min(s+DASH,tot)
        n=max(2,int((e-s)/4)); line=[pt(s+(e-s)*i/n) for i in range(n+1)]
        d.line([P(*p) for p in line],fill=GOLD+(255,),width=W*S,joint='curve')
        s+=DASH+GAP
    # chevron head at end_tip pointing right
    tx,ty=end_tip; hl,hh=34,30
    d.line([P(tx-hl,ty-hh),P(tx,ty),P(tx-hl,ty+hh)],fill=GOLD+(255,),width=W*S,joint='curve')
    d.line([P(tx-14,ty),P(tx,ty)],fill=GOLD+(255,),width=W*S)
def straight(x0,x1,y=2000):
    def f(d,P,S): dashed(d,P,S,[(x0,y),(x1-6,y)],(x1-4,y))
    over(f,x0-20,y-60,x1+20,y+60)
straight(14085,14200); straight(16125,16236); straight(18397,18505); straight(19409,19518)
# B (Babylon to the marriage and supper): dashed too, because no label on its panel limits it to Rev 19:1-2
erase_rect(13095,2610,13200,3365)
def fb(d,P,S): dashed(d,P,S,[(13148,3349.5),(13111.5,3349.5),(13111.5,2649.5),(13172,2649.5)],(13185,2649.5))
over(fb,13080,2590,13210,3380)
# A
def fa(d,P,S): dashed(d,P,S,[(13062,2420.5),(13141.5,2420.5),(13141.5,1000.5),(14170,1000.5)],(14183,1000.5))
over(fa,13040,940,14220,2450)
# legend row
CREAM=(240,232,214)
f=ImageFont.truetype('fonts/Roboto-Regular.ttf',58)
img=Image.fromarray(im); dr=ImageDraw.Draw(img)
dr.text((13891,4306),'Book order; chronological link is our reading',font=f,fill=CREAM,anchor='ls')
im[:]=np.array(img)
def fs(d,P,S): dashed(d,P,S,[(13640,4283),(13820,4283)],(13828,4283))
over(fs,13620,4223,13850,4343)
os.makedirs(os.path.dirname(OUT),exist_ok=True)
Image.fromarray(im).save(OUT)
assert hashlib.sha256(open(MASTER,'rb').read()).hexdigest()==h0
print('locked master unchanged; wrote',OUT)
