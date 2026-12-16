"""Revision 3 of the Revelation Chronological Event Map chart. Reads REV2 read-only (the locked master is never touched) and writes REV3 beside it.
Run from the repo root: python3 -I build-tools/revelation-chronological-event-map/proposed-revision/make_revision3.py
Changes only: (1) the legend row 'Order the text itself sets' (heavy gold arrow) is removed and the three rows below it moved up one slot, because no connector on the chart is heavy any more; (2) the chart caption sentence 'Heavy arrows mark order the text itself sets.' is removed and the caption re-set in the same face and colour."""
import numpy as np, hashlib
from PIL import Image, ImageFont, ImageDraw
Image.MAX_IMAGE_PIXELS=None
D='build-tools/revelation-chronological-event-map/'
SRC=D+'production-master-REV2-APPROVED/revelation-chronological-event-map-production-master-REV2-22500x4500-300ppi.png'
OUT=D+'production-master-REV3-APPROVED/revelation-chronological-event-map-production-master-REV3-22500x4500-300ppi.png'
h0=hashlib.sha256(open(SRC,'rb').read()).hexdigest()
im=np.array(Image.open(SRC).convert('RGB')); BG=(8,18,31); CR=(240,232,214)
# legend: remove heavy-arrow row, move rows 3-5 up 93 px
x0,x1=11150,12800
blk=im[4160:4425,x0:x1].copy()
im[4055:4425,x0:x1]=BG
im[4160-93:4425-93,x0:x1]=blk
# caption
im[4285:4445,100:4700]=BG
img=Image.fromarray(im); d=ImageDraw.Draw(img)
f=ImageFont.truetype('fonts/Roboto-Regular.ttf',66.7)
d.text((150,4344),'Read left to right, Revelation 1 to 22. The seals, trumpets and bowls are three separate series and are not lined up.',font=f,fill=CR,anchor='ls')
import os; os.makedirs(os.path.dirname(OUT),exist_ok=True)
img.save(OUT)
print('REV2 sha',h0); print('REV3 sha',hashlib.sha256(open(OUT,'rb').read()).hexdigest())
