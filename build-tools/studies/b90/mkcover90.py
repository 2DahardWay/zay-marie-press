import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
SRC='/mnt/user-data/uploads/78f8b8b7-image.png'
W,H=1600,2400
im=cv2.imread(SRC)                      # BGR 1024x1536
up=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4)
blur=cv2.GaussianBlur(up,(0,0),1.2); up=cv2.addWeighted(up,1.35,blur,-0.35,0)   # light unsharp
lum=cv2.cvtColor(up,cv2.COLOR_BGR2GRAY).astype(np.int32)

def clear_text(img, y0,y1,x0,x1, thr=18, dil=11, k=91, rad=7):
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    bg=cv2.medianBlur(g,k)
    diff=g.astype(np.int16)-bg.astype(np.int16)
    mask=np.zeros(g.shape,np.uint8)
    mask[y0:y1,x0:x1]=((diff[y0:y1,x0:x1]>thr)).astype(np.uint8)*255
    mask=cv2.dilate(mask,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(dil,dil)))
    mask[:y0]=0; mask[y1:]=0; mask[:,:x0]=0; mask[:,x1:]=0
    out=cv2.inpaint(img,mask,rad,cv2.INPAINT_TELEA).astype(np.float32)
    rng=np.random.default_rng(7)
    strip=up[20:140,200:1400].astype(np.float32)
    sd=(strip-cv2.GaussianBlur(strip,(0,0),3)).std(axis=(0,1))
    nz=rng.normal(0,1,out.shape).astype(np.float32)*sd
    nz=cv2.GaussianBlur(nz,(0,0),0.7)
    m=cv2.GaussianBlur(mask,(0,0),2).astype(np.float32)/255.0
    m3=m[...,None]
    out=out+nz*m3
    out=out.clip(0,255)
    return (out*m3+img.astype(np.float32)*(1-m3)).astype(np.uint8)

# 1) remove old title + subtitle (dark band only, above the illustration fade)
up=clear_text(up,100,780,90,1510)
up=clear_text(up,780,870,200,1400,thr=22,dil=13)
# 2) remove old bottom lettering to re-letter it crisply
lum=cv2.cvtColor(up,cv2.COLOR_BGR2GRAY).astype(np.int32)
up=clear_text(up,2195,2295,470,1130,thr=14,dil=11,k=61)

img=Image.fromarray(cv2.cvtColor(up,cv2.COLOR_BGR2RGB))
d=ImageDraw.Draw(img)
F='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-%s.ttf'
GOLD=(214,174,104); CREAM=(246,238,222)
def centered(txt,y,size,weight,col,track=0):
    f=ImageFont.truetype(F%weight,size)
    w=sum(d.textlength(c,font=f)+track for c in txt)-track
    x=(W-w)/2
    for c in txt:
        d.text((x,y),c,font=f,fill=col); x+=d.textlength(c,font=f)+track
    return f
# category label, upper right
f=ImageFont.truetype(F%'SemiBold',38); txt='DOCTRINAL THEMES'; tr=6
w=sum(d.textlength(c,font=f)+tr for c in txt)-tr; x=W-82-w
for c in txt:
    d.text((x,66),c,font=f,fill=GOLD); x+=d.textlength(c,font=f)+tr
# title
centered('The',165,150,'SemiBold',GOLD)
centered('First Day',300,330,'SemiBold',GOLD)
# subtitle
centered('What the Sources Record',695,92,'Regular',CREAM)
centered('from Paul to the Fourth Century',795,92,'Regular',CREAM)
# series identification, bottom
f=ImageFont.truetype(F%'Regular',60); t='Digital Studies Series'
w=d.textlength(t,font=f); d.text(((W-w)/2,2210),t,font=f,fill=GOLD)
img.save('cover_1600x2400.png'); img.convert('RGB').save('cover_1600x2400.jpg',quality=95)
img.resize((320,480),Image.LANCZOS).save('cover_320x480.png')
print(img.size)
