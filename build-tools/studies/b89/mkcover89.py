import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
src=cv2.imread('art1600.png')
H=2400;W=1600
canvas=cv2.resize(src,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
dark=np.array([24,14,10],np.float32)
g=np.clip(1-np.arange(H)/(H*0.30),0,1)**1.1
al=(0.55*g)[:,None,None]; canvas=canvas*(1-al)+dark*al
g2=np.clip((np.arange(H)-H*0.92)/(H*0.08),0,1)[:,None,None]*0.8
canvas=canvas*(1-g2)+dark*g2
img=Image.fromarray(cv2.cvtColor(np.clip(canvas,0,255).astype(np.uint8),cv2.COLOR_BGR2RGB))
d=ImageDraw.Draw(img)
B='/root/.fonts/Roboto-Bold.ttf';gold=(232,184,72);white=(255,255,255)
F=lambda s:ImageFont.truetype(B,s)
def ct(y,t,f,fill,sh=True):
    w=d.textlength(t,font=f)
    if sh:d.text(((W-w)/2+3,y+4),t,font=f,fill=(0,0,0))
    d.text(((W-w)/2,y),t,font=f,fill=fill)
def fit(t,maxw,s):
    while d.textlength(t,font=F(s))>maxw: s-=2
    return F(s)
f=F(34);t='ISRAEL & PROPHECY';w=d.textlength(t,font=f);d.text((W-w-100,80),t,font=f,fill=white)
ct(200,'THE TWELVE TRIBES',fit('THE TWELVE TRIBES',1380,150),gold)
ct(395,'WHY THE LISTS DIFFER',fit('WHY THE LISTS DIFFER',1100,84),white)
ct(520,'How the Bible Lists Israel’s Tribes,',F(50),white)
ct(590,'and What the Text Says About Why',F(50),white)
ct(2290,'DIGITAL STUDIES SERIES',F(40),white,False)
img.save('cover_1600x2400.png')
img.convert('RGB').save('cover_supplied.jpg',quality=94)
img.resize((320,480),Image.LANCZOS).save('proof_320x480.png')
img.resize((800,1200),Image.LANCZOS).save('proof_800.jpg',quality=92)
