"""Converts the publisher's supplied photorealistic images to assets/tabernacle-photo-NN-<slug>.webp (1200 x 800, q78).
The source PNGs (1536 x 1024) are not kept in the repository. Mapping (card -> supplied file) is in the SRC dict.
Run from the repo root after unzipping the set to /tmp/imgset: python3 -I build-tools/tabernacle-guide/make_photos.py"""
from PIL import Image
S='/tmp/imgset/tabernacle-photorealistic-%s.png'
SRC={0:'01-tabernacle-exterior',1:'02-courtyard-gate',2:'03-courtyard-linen-fence',3:'04-bronze-burnt-offering-altar',4:'05-five-offerings',5:'06-bronze-laver',6:'07-coverings-and-boards',7:'08-holy-place-interior',8:'09-golden-lampstand',9:'10-table-of-showbread',10:'11-golden-incense-altar',11:'12-inner-veil',12:'13-most-holy-place',13:'(replacement) ark and contents',14:'(replacement) mercy seat',15:'16-cloud-and-fire',16:'(replacement) priest in linen',17:'(replacement) mitre and gold plate',18:'19-ephod-shoulder-stones',19:'20-breastplate',20:'21-bells-and-pomegranates',21:'(replacement) high priest',22:'23-incense-censer'}
SLUG={0:'tabernacle',1:'gate',2:'court-fence',3:'brazen-altar',4:'offerings',5:'laver',6:'coverings-boards',7:'holy-place',8:'lampstand',9:'shewbread-table',10:'incense-altar',11:'vail',12:'most-holy-place',13:'ark-contents',14:'mercy-seat',15:'cloud-fire',16:'priest-linen',17:'mitre-plate',18:'ephod-stones',19:'breastplate',20:'robe-hem',21:'high-priest',22:'censer'}
def convert(i,path):
    im=Image.open(path).convert('RGB').resize((1200,800),Image.LANCZOS)
    im.save('assets/tabernacle-photo-%02d-%s.webp'%(i,SLUG[i]),quality=78,method=6)
if __name__=='__main__':
    for i,n in SRC.items():
        if not n.startswith('('): convert(i,S%n)
