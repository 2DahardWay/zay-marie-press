"""Generate every website derivative of the Revelation Chronological Event Map directly from the LOCKED master.
Run from the repo root:  python3 -I build-tools/revelation-chronological-event-map/gen_derivatives.py
Each derivative is resized from the master itself (never from another derivative). The master is opened read-only.
Outputs (all under assets/):
  revelation-map/preview-2400x480.webp / .jpg   page preview (whole chart)
  revelation-map/tiles/L{0..3}/{col}_{row}.webp  tile pyramid for the viewer, level widths 3750/7500/15000/22500, tile 1024 px
  revelation-map/levels.json                     pyramid description read by the viewer
  zay-marie-press-revelation-chronological-event-map-22500x4500.jpg   full-resolution download
  revelation-chronological-event-map-share-1200x630.jpg              social-preview card (full chart on navy, with title)"""
import os, json, hashlib
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS=None
import sys
# optional: argv[1] = master to read, argv[2] = output root (default: the repo root, i.e. the published assets)
M=sys.argv[1] if len(sys.argv)>1 else 'build-tools/revelation-chronological-event-map/production-master-LOCKED/revelation-chronological-event-map-production-master-22500x4500-300ppi.png'
ROOT=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else ''
before=hashlib.sha256(open(M,'rb').read()).hexdigest()
src=Image.open(M).convert('RGB'); W,H=src.size; assert (W,H)==(22500,4500)
O=ROOT+'assets/revelation-map'; os.makedirs(O+'/tiles',exist_ok=True)
def rs(w): return src.resize((w,round(w*H/W)),Image.LANCZOS)
# page preview
p=rs(2400); p.save(O+'/preview-2400x480.webp',quality=88,method=6); p.save(O+'/preview-2400x480.jpg',quality=88,optimize=True,progressive=True)
# tile pyramid
T=1024; levels=[]
for i,w in enumerate((3750,7500,15000,22500)):
    im=src if w==W else rs(w); h=im.size[1]; cols=-(-w//T); rows=-(-h//T)
    os.makedirs(f'{O}/tiles/L{i}',exist_ok=True)
    for r in range(rows):
        for c in range(cols):
            im.crop((c*T,r*T,min(w,(c+1)*T),min(h,(r+1)*T))).save(f'{O}/tiles/L{i}/{c}_{r}.webp',quality=90,method=6)
    levels.append({'w':w,'h':h,'cols':cols,'rows':rows})
json.dump({'tile':T,'master':[W,H],'levels':levels},open(O+'/levels.json','w'))
# full-resolution download (JPEG, below the 25 MiB per-file limit of the host)
src.save(ROOT+'assets/zay-marie-press-revelation-chronological-event-map-22500x4500.jpg',quality=90,subsampling=0,optimize=True,dpi=(300,300))
# social card
card=Image.new('RGB',(1200,630),(8,18,31)); ch=rs(1100); card.paste(ch,(50,300))
d=ImageDraw.Draw(card); f=ImageFont.truetype('fonts/Roboto-Bold.ttf',50); g=ImageFont.truetype('fonts/Roboto-Regular.ttf',28)
d.text((50,110),'The Book of Revelation',font=f,fill=(240,232,214)); d.text((50,175),'Chronological Event Map',font=f,fill=(214,174,92)); d.text((50,545),'ZAY-MARIE PRESS · FREE RESOURCE',font=g,fill=(168,176,190))
card.save(ROOT+'assets/revelation-chronological-event-map-share-1200x630.jpg',quality=90,optimize=True)
assert hashlib.sha256(open(M,'rb').read()).hexdigest()==before
print('master unchanged; levels',levels)
