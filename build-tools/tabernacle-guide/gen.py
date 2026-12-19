# -*- coding: utf-8 -*-
"""Generates tabernacle-types-and-shadows.html. Run from the repo root:
   python3 -I build-tools/tabernacle-guide/gen.py
Edit data.py (content), svgs.py (art) or this file (page); never edit the generated HTML."""
import sys,html,json,re
sys.path.insert(0,'build-tools/tabernacle-guide')
import data,svgs
from data import *
E=html.escape
TITLE='The Tabernacle: Types, Shadows & Fulfillment in Christ | Zay-Marie Press'
DESC='A free interactive visual guide to the tabernacle in the wilderness: a clickable floor plan, 23 cards on the court, the furniture and the high priest\u2019s garments, each with its Old Testament type and its New Testament fulfillment in Jesus Christ, in the King James Version.'
URL='https://zaymariepress.com/tabernacle-types-and-shadows.html'
PDF='assets/The_Tabernacle_Types_Shadows_Christ_Fulfillment_ZayMariePress.pdf'
PDFV='pdf-viewer.html?f='+PDF

ART={'tent':svgs.tent,'gate':svgs.gate,'fence':svgs.fence,'altar':svgs.altar,'offerings':svgs.offerings,'laver':svgs.laver,
 'boards':svgs.boards,'holy':svgs.holy,'candlestick':svgs.candlestick,'table':svgs.table,'incense':svgs.incense,'vail':svgs.vail,
 'mhp':svgs.mhp,'cloud':svgs.cloud,'censer':svgs.censer}
def art(k):
    if k=='arkc': return svgs.ark(True)
    if k=='ark': return svgs.ark(False)
    if k=='linen': return svgs.figure(linen=True,label='High priest in the plain white linen of the day of atonement')
    if k in ('mitre','ephod','breastplate','robe'):
        part={'mitre':'mitre','ephod':'ephod','breastplate':'breast','robe':'robe'}[k]
        return svgs.figure({part},label='High priest\u2019s garments with the %s highlighted'%k)
    if k=='girdle': return svgs.figure({'girdle','coat'},label='High priest\u2019s linen coat and embroidered girdle highlighted')
    return ART[k]()

# ---------------- floor plan ----------------
G='#d4af37'
def hs(i,x,y,name):
    return ('<g class="hs" data-id="%d" tabindex="0" role="button" aria-label="%d. %s"><title>%d. %s</title>'
            '<circle class="hit" cx="%d" cy="%d" r="22" fill="transparent"/><circle class="dot" cx="%d" cy="%d" r="14"/>'
            '<text x="%d" y="%d" text-anchor="middle" dominant-baseline="central">%d</text></g>')%(i,i,E(name),i,E(name),x,y,x,y,x,y,i)
N={i[0]:i[1] for i in ITEMS}
def plan(base='',split=False):
    S=780/1536.0
    A=lambda x,y:(round(x*S),round(y*S))
    s=[]
    s.append('<defs><radialGradient id="gGlory" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".55" stop-color="#ffe9a0" stop-opacity=".30"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient></defs>')
    s.append('<rect x="0" y="0" width="1100" height="530" fill="#0f1c33"/>')
    s.append('<image href="%sassets/tabernacle-plan-photo.webp" x="0" y="0" width="780" height="520" preserveAspectRatio="xMidYMid slice"/>'%base)
    s.append('<text x="14" y="22" font-size="12" fill="#fff" stroke="#000" stroke-width="3" paint-order="stroke" font-family="Arial" letter-spacing="2">EAST \u2014 ENTRANCE</text><text x="766" y="22" text-anchor="end" font-size="12" fill="#fff" stroke="#000" stroke-width="3" paint-order="stroke" font-family="Arial" letter-spacing="2">WEST \u2014 TOWARD THE SANCTUARY</text>')
    # glory glow over the tent (item 15): a light overlay, not part of the photograph
    gx,gy=A(1130,300)
    s.append('<ellipse cx="%d" cy="%d" rx="70" ry="42" fill="url(#gGlory)" pointer-events="none"/>'%(gx,gy-14))
    # clickable regions (transparent in the photograph, lit when selected)
    R=lambda i,x,y,w,h,r=10:'<rect class="part gar" data-id="%d" x="%d" y="%d" width="%d" height="%d" rx="%d" fill="transparent"/>'%(i,*A(x,y),round(w*S),round(h*S),r)
    s.append('<rect class="part gar" data-id="0" x="%d" y="%d" width="%d" height="%d" rx="6" fill="none" stroke="#d4af37" stroke-width="2" stroke-dasharray="3 7" pointer-events="stroke"/>'%(*A(20,225),round(1500*S),round(540*S)))
    s.append(R(1,40,330,130,260));s.append(R(3,320,350,200,190));s.append(R(4,365,370,100,70,12));s.append(R(5,615,400,110,110))
    s.append(R(6,820,285,590,70));s.append(R(7,835,330,570,235));s.append(R(11,1100,320,90,170,6))
    s.append(R(12,1175,330,230,200));s.append(R(13,1190,360,120,120,6));s.append(R(15,1130,205,240,110,40))
    pos={0:(40,225),1:(75,470),2:(560,268),3:(405,510),4:(418,408),5:(668,458),6:(905,318),7:(1010,545),8:(960,468),9:(965,372),10:(1058,440),
         11:(1138,420),12:(1330,470),13:(1235,448),14:(1238,392),15:(1130,262)}
    for i,(x,y) in pos.items(): s.append(hs(i,*A(x,y),N[i]))
    nc=len(s)
    # priest panel
    s.append('<rect x="798" y="6" width="296" height="518" rx="8" fill="#14223a" stroke="#32435f"/><text x="946" y="28" text-anchor="middle" font-size="12" fill="#e8c547" font-family="Arial" letter-spacing="2">THE HIGH PRIEST</text>')
    s.append('<image href="%sassets/tabernacle-photo-21-high-priest.webp" x="810" y="40" width="272" height="408" preserveAspectRatio="xMidYMid slice"/>'%base)
    P=272/1024.0
    Pt=lambda x,y:(round(810+x*P),round(40+y*P))
    for i,(x,y,w,h) in {17:(470,60,200,70),18:(600,240,170,110),19:(490,350,200,200),21:(410,540,300,90),20:(330,1200,490,130),16:(270,380,150,300),22:(255,950,130,230)}.items():
        s.append('<rect class="part gar" data-id="%d" x="%d" y="%d" width="%d" height="%d" rx="6" fill="transparent"/>'%(i,*Pt(x,y),round(w*P),round(h*P)))
    for i,(x,y) in sorted({17:(545,100),18:(690,300),19:(585,455),21:(520,588),20:(580,1265),16:(330,470),22:(300,1030)}.items()): s.append(hs(i,*Pt(x,y),N[i]))
    s.append('<text x="946" y="470" text-anchor="middle" font-size="11" fill="#c4cad4" font-family="Arial">Aerial view and portrait: AI-generated</text><text x="946" y="488" text-anchor="middle" font-size="11" fill="#c4cad4" font-family="Arial">artist\u2019s renderings; not to scale.</text>')
    if split:
        court=''.join(s[:nc]); pri=''.join(s[nc:])
        return ('<svg id="plan" viewBox="0 0 780 520" xmlns="http://www.w3.org/2000/svg" role="group" aria-label="Interactive floor plan of the tabernacle court and tent. Numbered points 0 to 15 open the matching card below.">'+court+'</svg>',
                '<svg id="planp" viewBox="794 0 304 530" xmlns="http://www.w3.org/2000/svg" role="group" aria-label="The high priest, with numbered points 16 to 22 for his garments and censer. Each opens the matching card below.">'+pri+'</svg>')
    return '<svg id="plan" viewBox="0 0 1100 530" xmlns="http://www.w3.org/2000/svg" role="group" aria-label="Interactive floor plan of the tabernacle court and the high priest. Numbered points open the matching card below.">'+''.join(s)+'</svg>'

def zone_of(i): return [x for x in ITEMS if x[0]==i][0][2]
SLUG={"0": "tabernacle", "1": "gate", "2": "court-fence", "3": "brazen-altar", "4": "offerings", "5": "laver", "6": "coverings-boards", "7": "holy-place", "8": "lampstand", "9": "shewbread-table", "10": "incense-altar", "11": "vail", "12": "most-holy-place", "13": "ark-contents", "14": "mercy-seat", "15": "cloud-fire", "16": "priest-linen", "17": "mitre-plate", "18": "ephod-stones", "19": "breastplate", "20": "robe-hem", "21": "high-priest", "22": "censer"}
NOTE={4:'A symbolic still life of the five offerings, not a depiction of the sacrifices.',11:'The rendering shows two visible pillars; Exodus 26:32 names four.',15:'Cloud by day and fire by night are shown together as a paired-time composition.',13:'The contents are shown inside the opened ark.'}
def photo(i):
    nm=[x[1] for x in ITEMS if x[0]==i][0]
    f='tabernacle-photo-%02d-%s'%(i,SLUG[str(i)])
    cap="Artist\u2019s rendering (AI-generated). Scripture gives the dimensions and materials, not every detail of form."
    if i in NOTE: cap+=' '+NOTE[i]
    tall=(i==21)
    return ('<figure class="ph%s"><img src="assets/%s.webp" alt="%s, artist\u2019s rendering" loading="lazy" decoding="async" width="%d" height="%d"/>'
            '<figcaption>%s</figcaption></figure>')%(' tall' if tall else '',f,E(nm),800 if tall else 1200,1200 if tall else 800,E(cap))
OTB={'Gen','Exod','Lev','Num','Deut','Josh','Judg','Ruth','1 Sam','2 Sam','1 Kgs','2 Kgs','1 Chr','2 Chr','Ps','Prov','Isa','Jer','Ezek','Dan','Hos','Joel','Amos','Zech','Mal'}
NTB={'Matt','Mark','Luke','John','Acts','Rom','1 Cor','2 Cor','Gal','Eph','Phil','Col','1 Thess','2 Thess','1 Tim','2 Tim','Titus','Heb','Jas','1 Pet','2 Pet','1 John','Rev'}
def split_refs(refs):
    ot=[];nt=[];cur=None
    for seg in [x.strip() for x in refs.split(';') if x.strip()]:
        m=re.match(r'^((?:[123] )?[A-Z][a-z]+)\.? ',seg)
        if m and (m.group(1) in OTB or m.group(1) in NTB): cur=m.group(1)
        elif re.match(r'^\d',seg) and cur: pass
        else: return None
        (ot if cur in OTB else nt).append(seg)
    return ot,nt
def refs_html(refs):
    r=split_refs(refs)
    if not r: return E(refs)
    ot,nt=r;o=[]
    if ot:o.append('<b>Old Testament:</b> '+E('; '.join(ot)))
    if nt:o.append('<b>New Testament:</b> '+E('; '.join(nt)))
    return ' \u00b7 '.join(o)
def card(it):
    i,name,z,dims,refs,typ,ful,tg,ak=it
    pr=' \u00b7 '.join([E(dims),E(refs)])
    return ('<details class="card" id="item-%d" data-id="%d" data-zone="%s"><summary><span class="num">%d</span><span class="ttl">%s<small>%s</small></span>'
      '<span class="zb z-%s">%s</span><span class="tg t-%s">%s</span></summary><div class="cbody"><div class="cart">%s%s</div><div class="ctext">'
      '<h4>Dimensions &amp; Relevant Scripture</h4><p>%s. <span class="refs">%s</span></p><h4>What It Was and How It Served Under the Law</h4><p>%s</p>'
      '<h4>Its Relationship to Christ</h4><p>%s</p><p class="acts"><button type="button" class="showmap">Show on the map</button><span class="tagnote">How this is known: <b>%s</b></span></p></div></div></details>')%(
      i,i,z,i,E(name),E(dims),z,ZNAME[z],tg,TAGN[tg],photo(i),'',E(dims),refs_html(refs),E(typ),E(ful),TAGN[tg])

CSS=r'''
:root{--navy:#0b1628;--panel:#14223a;--gold:#d4af37;--gold2:#e8c547;--white:#f7f7f2;--parch:#f3efe2;--muted:#c4cad4;--line:#32435f}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:radial-gradient(circle at 50% 0,#12213a 0,var(--navy) 55%);color:var(--muted);font:17px/1.6 Arial,sans-serif}
a{color:inherit}.wrap{width:min(1180px,94%);margin:auto}
.top{position:sticky;top:0;z-index:30;background:#081120;border-bottom:1px solid #1d2a40}
.nav{display:flex;justify-content:space-between;align-items:center;min-height:62px;gap:12px}
.brand{font:700 20px Georgia,serif;color:var(--gold);text-decoration:none}
.navlinks{display:flex;gap:22px;font-weight:700;font-size:14px}.navlinks a{text-decoration:none}
.backbtn{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--gold);color:var(--gold);padding:7px 13px;border-radius:5px;font-weight:800;font-size:13px;text-decoration:none;white-space:nowrap;min-height:44px}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:2px solid #fff;outline-offset:2px}
.hs:focus-visible{outline:none}.hs:focus-visible .dot{stroke:#fff;stroke-width:3}
.hero{text-align:center;padding:64px 0 24px}
.eyebrow{color:var(--gold);font-weight:700;letter-spacing:.2em;font-size:13px}
.hero h1{font:700 clamp(34px,5.6vw,60px)/1.08 Georgia,serif;color:var(--gold);margin:18px 0 10px}
.hero h2{font:italic 20px/1.4 Georgia,serif;color:var(--white);font-weight:400;margin:0 auto;max-width:900px}
.intro{max-width:860px;margin:26px auto 0}
.actions{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:26px}
.btn{border:1px solid var(--gold);background:var(--gold);color:#091426;padding:12px 18px;border-radius:5px;font-weight:800;text-decoration:none;cursor:pointer;font-size:14px;min-height:44px;display:inline-flex;align-items:center;justify-content:center;font-family:inherit}
.btn.alt{background:transparent;color:var(--white)}
section{padding:34px 0}
.section-title{text-align:center;font:700 30px Georgia,serif;color:var(--white);margin:0 0 8px}
.section-sub{text-align:center;color:#aab4c4;margin:0 auto 22px;max-width:840px}
.note{max-width:860px;margin:22px auto 0;background:#0f1c33;border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:8px;padding:14px 18px;font-size:15px;color:#d6dbe4}
.note b{color:var(--white)}
.mapbox{background:#0f1c33;border:1px solid var(--line);border-radius:12px;padding:10px}
#plan{width:100%;height:auto;display:block}
.hs{cursor:pointer}.hs .dot{fill:#14223a;stroke:var(--gold);stroke-width:2}.hs text{fill:#f7f7f2;font:700 13px Arial,sans-serif;pointer-events:none}
.hs:hover .dot{fill:#223352}.hs.active .dot{fill:var(--gold2);stroke:#fff}.hs.active text{fill:#091426}
.hs.dim,.part.dim{opacity:.22}.hs.inwalk .dot{stroke-dasharray:3 2;stroke:#fff}
.part{cursor:pointer}.part.active{filter:drop-shadow(0 0 7px #e8c547)}.part.gar.active{fill:rgba(232,197,71,.18);stroke:var(--gold2);stroke-width:2}
.maptip{min-height:26px;text-align:center;color:var(--white);font-weight:700;margin:8px 0 2px}
.chips{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin-top:10px}
.chip{display:flex;align-items:center;gap:8px;text-align:left;background:var(--panel);border:1px solid var(--line);color:var(--muted);border-radius:8px;padding:8px 10px;min-height:44px;cursor:pointer;font:600 13px/1.25 Arial,sans-serif}
.chip b{flex:none;width:26px;height:26px;border-radius:50%;background:#223352;color:var(--gold2);display:inline-flex;align-items:center;justify-content:center;font-size:12px}
.chip[aria-pressed="true"]{background:#223352;border-color:var(--gold);color:var(--white)}.chip.dim{opacity:.35}.chip[hidden]{display:none}
.tabs{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:0 0 12px}
.tab{border:1px solid var(--line);background:var(--panel);color:var(--muted);padding:10px 14px;border-radius:999px;font-weight:700;font-size:13px;cursor:pointer;min-height:44px;font-family:inherit}
.tab[aria-pressed="true"]{background:#223352;color:var(--white);border-color:var(--gold)}
.hintline{text-align:center;color:var(--white);font-weight:700;font-size:14px;margin:16px 0 8px}
.quick{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.q{border:1px solid var(--line);background:#0f1c33;color:var(--white);padding:10px 14px;border-radius:8px;font-weight:700;font-size:13px;cursor:pointer;min-height:44px;font-family:inherit;text-align:left}
.q[aria-pressed="true"]{border-color:var(--gold);background:#223352}
.walk{display:none;max-width:860px;margin:12px auto 0;background:#0d1a30;border:1px solid var(--gold);border-radius:10px;padding:12px 16px;text-align:center}
.walk.on{display:block}.walk .ws{color:var(--white);font-weight:700;margin:0 0 4px}.walk .wd{margin:0 0 10px;font-size:14px}
.walk button{margin:0 4px}
.key{background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:12px;padding:6px 18px;margin-top:20px}
.key summary{cursor:pointer;padding:12px 0;font:700 18px Georgia,serif;color:var(--white);min-height:44px}
.keygrid{display:grid;grid-template-columns:1fr 1fr;gap:24px;padding-bottom:16px}
.keygrid h3{font:700 15px Arial;color:var(--gold2);letter-spacing:.1em;margin:4px 0 10px}
.keygrid ul{list-style:none;padding:0;margin:0}.keygrid li{display:flex;gap:10px;align-items:baseline;margin:0 0 8px;font-size:15px}
.sw{flex:none;width:14px;height:14px;border-radius:3px;border:1px solid #fff4;display:inline-block;transform:translateY(2px)}
.tools{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:6px 0 14px}
.cards{display:grid;grid-template-columns:1fr;gap:10px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;scroll-margin-top:84px}
.card[hidden]{display:none}.card.active{border-color:var(--gold2);box-shadow:0 0 0 2px rgba(232,197,71,.35)}
.card summary{list-style:none;display:flex;align-items:center;gap:12px;padding:12px 16px;cursor:pointer;min-height:56px}
.card summary::-webkit-details-marker{display:none}
.card summary::after{content:"\25BE";margin-left:auto;color:var(--gold2);font-size:16px;flex:none}.card[open] summary::after{content:"\25B4"}
.num{flex:none;width:34px;height:34px;border-radius:50%;background:var(--gold);color:#091426;display:inline-flex;align-items:center;justify-content:center;font:800 14px Arial}
.ttl{flex:1 1 auto;min-width:0;color:var(--white);font:700 18px/1.25 Georgia,serif}.ttl small{display:block;font:400 13px/1.4 Arial;color:#aab4c4;margin-top:2px}
.zb,.tg{flex:none;font:700 11px Arial;letter-spacing:.04em;padding:4px 9px;border-radius:999px;border:1px solid var(--line);color:var(--muted);white-space:nowrap}
.z-court{border-color:#d28a4a;color:#e0a56a}.z-holy{border-color:#e8c547;color:#e8c547}.z-most{border-color:#6aa0e0;color:#9cc2f0}.z-priest{border-color:#b08ad8;color:#c9b0ec}.z-struct{border-color:#c4cad4}
.cbody{display:grid;grid-template-columns:minmax(220px,300px) 1fr;gap:22px;padding:4px 18px 18px}
.ph{margin:0 0 10px}.ph img{width:100%;height:auto;border-radius:10px;border:1px solid var(--line);display:block}.ph.tall img{max-width:340px}.ph figcaption{font-size:12px;color:#aab4c4;margin-top:4px}
.cart .art{width:100%;height:auto;border-radius:10px;border:1px solid var(--line);display:block}
.ctext h4{font:700 13px Arial;letter-spacing:.1em;text-transform:uppercase;color:var(--gold2);margin:14px 0 4px}.ctext h4:first-child{margin-top:0}
.ctext p{margin:0 0 6px;font-size:15.5px}.refs{color:var(--white)}
.acts{display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin-top:12px!important}
.showmap{border:1px solid var(--gold);background:transparent;color:var(--gold2);border-radius:6px;padding:9px 14px;font-weight:700;cursor:pointer;min-height:44px;font-family:inherit;font-size:13px}
.tagnote{font-size:13px;color:#aab4c4}
.cmp{width:100%;border-collapse:separate;border-spacing:0;background:var(--panel);border-radius:12px;font-size:15px;margin:0 0 20px;overflow:hidden}
.cmp th,.cmp td{text-align:left;padding:11px 14px;border-bottom:1px solid var(--line);vertical-align:top}
.cmp thead th{background:#1b2b47;color:var(--white);font:700 16px Georgia,serif}.cmp tbody th{background:#101d33;color:var(--white);width:22%}
.tw{overflow-x:auto;margin:0 0 20px;-webkit-overflow-scrolling:touch}.tw .cmp{margin:0;min-width:520px}
.gd{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}
.gd a{display:flex;flex-direction:column;gap:6px;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px;text-decoration:none;color:var(--muted)}
.gd a:hover{border-color:var(--gold)}.gd b{color:var(--white);font:700 17px Georgia,serif}.gd span{font-size:14px}.gd img{width:70px;height:auto;border-radius:6px;border:1px solid var(--line)}
.gd .free{color:var(--gold2);font-weight:700;font-size:12px;letter-spacing:.08em}
.footer{text-align:center;padding:30px 12px 40px;color:#8f9bb0;font-size:14px;border-top:1px solid #1d2a40;margin-top:20px}

.skip{display:inline-flex;align-items:center;min-height:44px;padding:0 4px;color:var(--gold2);font-weight:700;font-size:14px}
.planrow{display:flex;gap:10px;align-items:flex-start}.planrow #plan{flex:780 1 0;min-width:0;width:auto}.planrow #planp{flex:304 1 0;min-width:0;width:auto;height:auto}
.viewbig{display:none;margin:10px auto 0;min-height:44px}
.dlg{border:1px solid var(--gold);border-radius:12px;background:#0f1c33;color:var(--muted);padding:0;width:min(96vw,1560px);max-height:94vh}
.dlg::backdrop{background:rgba(5,10,20,.8)}
.dlg header{position:sticky;top:0;z-index:2;display:flex;gap:12px;align-items:center;justify-content:space-between;background:#081120;padding:10px 14px;border-bottom:1px solid var(--line)}
.dlg header p{margin:0;font-size:14px}
.dlgbody{overflow:auto;max-height:calc(94vh - 70px);padding:10px}
.dlgplan{display:flex;gap:10px;align-items:flex-start;width:1500px}.dlgplan svg{height:auto}.dlgplan #plan2{flex:780 1 0}.dlgplan #planp2{flex:304 1 0}
.start{max-width:940px;margin:0 auto}.start h2{margin-bottom:14px}
.start dl{margin:0;display:grid;grid-template-columns:200px 1fr;gap:12px 20px}.start dt{color:var(--gold2);font:700 13px Arial;letter-spacing:.1em;text-transform:uppercase;padding-top:3px}.start dd{margin:0;font-size:16px}
.boxp{background:#0f1c33;border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:10px;padding:18px 22px}
.keyb{max-width:940px;margin:0 auto 18px}.keyb ul{list-style:none;margin:8px 0 0;padding:0}.keyb li{margin:0 0 8px;font-size:15.5px}.keyb b{color:var(--white)}
.teach{max-width:940px;margin:0 auto;padding:0;list-style:none;counter-reset:t}.teach li{counter-increment:t;position:relative;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 18px 14px 58px;margin:0 0 10px}
.teach li::before{content:counter(t);position:absolute;left:16px;top:16px;width:30px;height:30px;border-radius:50%;background:var(--gold);color:#091426;font:800 14px Arial;display:flex;align-items:center;justify-content:center}
.teach h3{margin:0 0 6px;font:700 18px Georgia,serif;color:var(--white)}.teach p{margin:0 0 6px;font-size:15.5px}.teach .how{font-size:13px;color:#aab4c4;margin:6px 0 0}.teach .how b{color:var(--gold2)}
.acc td,.acc th{font-size:15px}
@media(max-width:600px){
 .planrow{flex-direction:column;align-items:stretch}.planrow #planp{width:min(440px,100%);margin:0 auto;flex:none}
 .planrow #plan{flex:none;width:100%}.hs .dot{r:18px}.hs .hit{r:28px}.hs text{font-size:17px}.planrow #planp .hs .dot{r:14px}.planrow #planp .hs .hit{r:22px}.planrow #planp .hs text{font-size:13px}
 .start dl{grid-template-columns:1fr;gap:4px}.start dt{margin-top:8px}
 .tw{overflow:visible}.tw .cmp{min-width:0;background:none}.cmp thead{position:absolute;left:-9999px}
 .cmp,.cmp tbody,.cmp tr,.cmp td,.cmp th{display:block;width:100%}.cmp tbody th{width:100%;background:#1b2b47;border-radius:10px 10px 0 0}
 .cmp tr{background:var(--panel);border:1px solid var(--line);border-radius:12px;margin:0 0 12px;overflow:hidden}.cmp td{border-bottom:1px solid var(--line)}.cmp tr td:last-child{border-bottom:0}
 .cmp td::before{content:attr(data-label);display:block;font:700 12px Arial;letter-spacing:.08em;text-transform:uppercase;color:var(--gold2);margin-bottom:3px}
 .teach li{padding-left:18px;padding-top:54px}
}
@media(max-width:820px){.viewbig{display:inline-flex}.dlg{width:100vw;max-height:100vh;height:100vh;border-radius:0}.dlgbody{max-height:calc(100vh - 70px)}}
@media(min-width:821px){.cbody{grid-template-columns:minmax(300px,440px) 1fr}}
@media(max-width:820px){.navlinks{display:none}.cbody{grid-template-columns:1fr}.keygrid{grid-template-columns:1fr}.card summary{flex-wrap:wrap}.zb{order:5}.tg{order:6}.ttl{flex-basis:calc(100% - 60px)}.hero{padding-top:44px}.card summary::after{margin-left:0}}
@media print{
 body{background:#fff;color:#111;font-size:11pt}.top,.actions,.tabs,.quick,.hintline,.walk,.tools,.viewbig,.skip,.dlg,.mapbox .maptip,.chips,.showmap,.footer,#mapwrap .chips,.noprint{display:none!important}
 .hero h1,.section-title,.ttl,.ctext h4,.refs{color:#111}.hero h2{color:#222}.hero{padding:10px 0}.eyebrow{color:#7a5f0a}
 section{padding:12px 0}.mapbox{background:#fff;border:1px solid #999}.card{background:#fff;border:1px solid #888;break-inside:avoid;page-break-inside:avoid;margin-bottom:8px}
 .card summary::after{display:none}.num{background:#d4af37}.zb,.tg{color:#333;border-color:#888}.ctext p,.note,.cmp td,.cmp th{color:#111}.note{background:#f6f2e4;border-color:#d4af37}
 .cmp,.cmp thead th,.cmp tbody th{background:#fff;color:#111}.gd a{background:#fff;border-color:#888;color:#111}.gd b{color:#111}
 .art{border-color:#888!important}.card:not([open]) .cbody{display:grid}
}
'''
JS=r'''
(function(){
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var cards=$$('.card'),chips=$$('.chip'),cur=null,zone='all',walk=null,wi=0;
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var names={};cards.forEach(function(c){names[c.dataset.id]=$('.ttl',c).childNodes[0].textContent});
function inZone(id){var c=$('#item-'+id);return zone==='all'||c.dataset.zone===zone}
function mark(){
 $$('.hs').concat($$('.part'),chips).forEach(function(e){var id=e.dataset.id;e.classList.toggle('active',String(id)===String(cur));e.classList.toggle('dim',!inZone(id));
  e.classList.toggle('inwalk',!!walk&&walk.all.indexOf(+id)>-1)});
 chips.forEach(function(c){c.setAttribute('aria-pressed',String(c.dataset.id)===String(cur))});
 cards.forEach(function(c){c.classList.toggle('active',c.dataset.id===String(cur))});
}
function select(id,opt){opt=opt||{};id=+id;if(dlg&&dlg.open){dlg.close()}
 if(!inZone(id)){setZone('all')}
 cur=id;var c=$('#item-'+id);c.open=true;mark();
 if(opt.scroll!==false){c.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'})}
 try{history.replaceState(null,'','#item-'+id)}catch(e){}
}
function setZone(z){zone=z;$$('.tab').forEach(function(t){t.setAttribute('aria-pressed',String(t.dataset.zone===z))});
 var n=0;cards.forEach(function(c){var show=z==='all'||c.dataset.zone===z;c.hidden=!show;if(show)n++});
 chips.forEach(function(c){c.hidden=false});
 $('#zcount').textContent='Showing '+n+' of 23 components';
 $$('.grp').forEach(function(g){g.hidden=!$$('.card:not([hidden])',g).length});
 mark();
}
function endWalk(){walk=null;$('#walkbar').classList.remove('on');$$('.q').forEach(function(q){q.setAttribute('aria-pressed','false')});mark()}
function step(){var st=walk.stops[wi];var id=st.ids[0];
 $('#ws').textContent=walk.byStop?('Stop '+(wi+1)+' of '+walk.stops.length+': '+st.title+' ('+(st.ids.length>1?'items ':'item ')+st.ids.join(', ')+')'):('Step '+(wi+1)+' of '+walk.stops.length+': '+id+'. '+names[id]);
 $('#wd').textContent=st.desc;
 $('#wprev').disabled=wi===0;$('#wnext').disabled=wi===walk.stops.length-1;select(id)}
function startWalk(k){var p=PRESETS[k];if(walk&&walk.k===k){endWalk();return}
 var stops=p.stops||p.ids.map(function(i){return {ids:[i],title:names[i],desc:p.desc}});
 walk={k:k,all:p.ids,stops:stops,byStop:!!p.stops};wi=0;$$('.q').forEach(function(q,i){q.setAttribute('aria-pressed',String(i===k))});$('#walkbar').classList.add('on');step()}
var PRESETS=__PRESETS__;
var dlg=$('#dlg'),opener=null;
function openBig(btn){opener=btn;var b=$('#dlgplan');b.innerHTML='';
 ['plan','planp'].forEach(function(id,i){var c=document.getElementById(id).cloneNode(true);c.id=id+'2';var d=c.querySelector('defs');if(d)d.parentNode.removeChild(d);b.appendChild(c)});
 dlg.showModal();mark()}
var vb=$('#viewbig');if(vb)vb.addEventListener('click',function(){openBig(vb)});
if(dlg){dlg.addEventListener('close',function(){$('#dlgplan').innerHTML='';if(opener){opener.focus();opener=null}});
 dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()});
 $('#dlgclose').addEventListener('click',function(){dlg.close()})}
var sk=$('#skipcomp');if(sk)sk.addEventListener('click',function(e){e.preventDefault();var h=$('#comph');h.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});h.focus({preventScroll:true})});
document.addEventListener('click',function(e){
 var t=e.target.closest('[data-id]');
 if(t&&(t.classList.contains('hs')||t.classList.contains('part')||t.classList.contains('chip'))){select(t.dataset.id);return}
 if(e.target.closest('.showmap')){var id=e.target.closest('.card').dataset.id;cur=+id;mark();$('#mapwrap').scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});return}
 var tb=e.target.closest('.tab');if(tb){setZone(tb.dataset.zone);return}
 var q=e.target.closest('.q');if(q){startWalk(+q.dataset.k);return}
 if(e.target.id==='wprev'&&wi>0){wi--;step()}
 if(e.target.id==='wnext'&&wi<walk.stops.length-1){wi++;step()}
 if(e.target.id==='wend')endWalk();
 if(e.target.id==='expall'){cards.forEach(function(c){if(!c.hidden)c.open=true})}
 if(e.target.id==='colall'){cards.forEach(function(c){c.open=false})}
});
document.addEventListener('keydown',function(e){var h=e.target.closest&&e.target.closest('.hs');if(h&&(e.key==='Enter'||e.key===' ')){e.preventDefault();select(h.dataset.id)}});
function tip(e){var h=e.target.closest&&e.target.closest('.hs,.part');$('#maptip').textContent=h?h.dataset.id+'. '+names[h.dataset.id]:'Select a numbered point or a part of the plan.'}
var pb=$('.planrow');pb.addEventListener('mouseover',tip);pb.addEventListener('focusin',tip);pb.addEventListener('mouseleave',function(){$('#maptip').textContent='Select a numbered point or a part of the plan.'});
var was=null;window.addEventListener('beforeprint',function(){was=cards.map(function(c){return c.open});cards.forEach(function(c){c.open=true})});
window.addEventListener('afterprint',function(){if(was)cards.forEach(function(c,i){c.open=was[i]})});
setZone('all');
var m=/#item-(\d+)/.exec(location.hash);if(m&&$('#item-'+m[1])){setTimeout(function(){select(m[1])},50)}
})();
'''

_cnt={k:sum(1 for x in ITEMS if x[7]==k) for k in 'SCI'}
START=('<section id="start"><div class="wrap"><div class="start boxp"><h2 class="section-title" style="text-align:left;font-size:26px">Start Here</h2><dl>'
 '<dt>What it was</dt><dd>The tabernacle was the portable tent, with its walled court, that Israel made in the wilderness as a sanctuary where God would dwell among them (Exod. 25:8; 40:34\u201335).</dd>'
 '<dt>Why God had it made</dt><dd>God told Moses to make it after the pattern shown him in the mount (Exod. 25:40). Hebrews calls its service \u201cthe example and shadow of heavenly things\u201d (Heb. 8:5).</dd>'
 '<dt>How Hebrews reads it</dt><dd>Hebrews says Christ did not enter \u201cthe holy places made with hands\u201d but \u201cheaven itself\u201d (Heb. 9:24). Hebrews speaks within Israel\u2019s setting: it names the house of Israel and the house of Judah as the parties of the new covenant (Heb. 8:8).</dd>'
 '<dt>How to use this guide</dt><dd>Select a numbered point on the plan, or a number below it, to open that item\u2019s card. Each card gives what Scripture describes, what the New Testament says about it and how firmly that link is stated. You can also follow the seven-stop walk, \u201cStudy in Order,\u201d under Quick walks.</dd></dl></div></div></section>')
KEY=('<div class="keyb boxp"><b style="color:#f7f7f2;font:700 18px Georgia,serif">How to read the marks</b><ul>'
 '<li><b>Stated</b> (%d of 23 cards): a New Testament passage itself names Christ or heaven as what the part points to.</li>'
 '<li><b>Shown by the context</b> (%d of 23): the passage does not name the part, but its own argument leads to the link.</li>'
 '<li><b>Inferred</b> (%d of 23): a pattern reading set beside the text. The Bible does not state it.</li></ul>'
 '<p style="font-size:14.5px;margin:10px 0 0;color:#aab4c4">Only a Stated link is a statement of Scripture. The other two are this guide\u2019s readings of the passages, and each card says which applies. Not every component has a stated New Testament fulfillment.</p></div>')%(_cnt['S'],_cnt['C'],_cnt['I'])
def _row(who,where,text,tag):
    return '<tr><th>%s</th><td data-label="Where">%s</td><td data-label="What the text says">%s</td><td data-label="How this is known">%s</td></tr>'%(who,where,text,tag)
ACCESS=('<h3 class="hintline" style="font-size:18px">Who Could Come Near, and Where</h3><div class="tw"><table class="cmp acc"><thead><tr><th>Who</th><th>Where</th><th>What the text says</th><th>How this is known</th></tr></thead><tbody>'
 +_row('Israelite offerers','At the door of the tent, in the court','An offerer brought his offering \u201cat the door of the tabernacle of the congregation before the LORD\u201d (Lev. 1:3\u20135). A \u201cstranger\u201d who came near the priests\u2019 service was to be put to death (Num. 3:10), and the Levites joined to Aaron were to keep the charge of the tabernacle, so that \u201ca stranger shall not come nigh\u201d (Num. 18:4). Scripture does not describe how much of the court the people could enter.','Shown by the context')
 +_row('The priests, Aaron\u2019s sons','The holy place','\u201cThe priests went always into the first tabernacle, accomplishing the service of God\u201d (Heb. 9:6). Aaron burned incense there every morning and evening (Exod. 30:7\u20138).','Stated')
 +_row('The high priest alone','The most holy place','\u201cInto the second went the high priest alone once every year, not without blood\u201d (Heb. 9:7). He was not to come \u201cat all times\u201d within the vail (Lev. 16:2), and the atonement was \u201conce a year\u201d (Lev. 16:34).','Stated')
 +_row('Hebrews\u2019 contrast, in its own setting','Christ\u2019s priesthood','Aaron\u2019s priests were many because death stopped them; Christ \u201ccontinueth ever\u201d (Heb. 7:23\u201324). He did not need to offer daily, for he offered himself once (Heb. 7:27), and he entered \u201cby his own blood\u201d (Heb. 9:12). He sprang out of Juda, a tribe of which Moses said nothing about priesthood (Heb. 7:13\u201314). Hebrews says this to its own readers; it does not say who may enter the holiest today.','Stated')
 +'</tbody></table></div>')
def _t(n,h,ps,how): return '<li><h3>%s</h3>%s<p class="how"><b>How this is known:</b> %s</p></li>'%(h,''.join('<p>%s</p>'%x for x in ps),how)
TEACH=('<ol class="teach">'
 +_t(1,'God\u2019s presence among Israel',['God asked Israel for a sanctuary so that he might dwell among them (Exod. 25:8), and the glory of the LORD filled the tabernacle (Exod. 40:34\u201335).'],'Stated.')
 +_t(2,'Sacrifice and priestly mediation',['The offerer put his hand on the offering and killed it before the LORD, and the priests, Aaron\u2019s sons, brought the blood and sprinkled it on the altar (Lev. 1:4\u20135).'],'Stated.')
 +_t(3,'Holiness and restricted access',['The vail divided the holy place from the most holy (Exod. 26:33). Only the high priest went into the second, once every year, not without blood (Heb. 9:7; Lev. 16:2, 34).'],'Stated.')
 +_t(4,'Christ\u2019s priesthood and sacrifice',['Hebrews says Christ entered \u201cby his own blood\u201d and \u201cinto heaven itself\u201d (Heb. 9:12, 24), and \u201cafter he had offered one sacrifice for sins for ever, sat down on the right hand of God\u201d (Heb. 10:12). Hebrews speaks to its own readers in Israel\u2019s setting.'],'Stated, within Hebrews\u2019 own setting.')
 +'<li><h3>Israel\u2019s Worship and the Body\u2019s Standing</h3>'
 '<p>The Tabernacle was established for Israel under the Mosaic Law (Exodus 25:8; Hebrews 8:5).</p>'
 '<p>Paul teaches that observances associated with the Law are shadows, while the substance belongs to Christ (Colossians 2:16\u201317).</p>'
 '<p>He also teaches that believers are seated in the heavenly places in Christ and have access to the Father through one Spirit (Ephesians 2:6, 18).</p>'
 '<p>Paul describes the Body using its own temple language (1 Corinthians 3:16; Ephesians 2:21\u201322).</p>'
 '<p>These passages distinguish Israel\u2019s sanctuary worship from Paul\u2019s teaching concerning the Body of Christ. They do not, by themselves, establish that every Tabernacle detail has a corresponding fulfillment in the Body.</p>'
 '<p class="how"><b>How this is known:</b> the individual statements are Stated: Exodus 25:8 (the sanctuary); Colossians 2:16\u201317 (shadow and body); Ephesians 2:6, 18 (seated, access); 1 Corinthians 3:16 and Ephesians 2:21\u201322 (the Body\u2019s temple language). That the sanctuary was Israel\u2019s under the Law is shown by the context (Hebrews 8:4\u20135). The closing sentences are a doctrinal synthesis of these passages, not a quotation or a proposition stated by any single passage.</p></li></ol>')

def build():
    cards_a=''.join(card(i) for i in ITEMS if i[0]<=15)
    cards_b=''.join(card(i) for i in ITEMS if i[0]>=16)
    chips=''.join('<button type="button" class="chip" data-id="%d" aria-pressed="false"><b>%d</b><span>%s</span></button>'%(i[0],i[0],E(i[1])) for i in ITEMS)
    tabs=''.join('<button type="button" class="tab" data-zone="%s" aria-pressed="%s">%s (%d)</button>'%(z,'true' if z=='all' else 'false',E(n),c) for z,n,c in ZONES)
    quick=''.join('<button type="button" class="q" data-k="%d" aria-pressed="false">%s</button>'%(k,E(p[0])) for k,p in enumerate(PRESETS))
    colors=''.join('<li><span class="sw" style="background:%s"></span><span><b style="color:#f7f7f2">%s</b>: %s</span></li>'%(c,E(n),E(m)) for n,m,c in COLORS)
    mats=''.join('<li><span class="sw" style="background:%s"></span><span><b style="color:#f7f7f2">%s</b>: %s</span></li>'%(c,E(n),E(m)) for (n,m),c in zip(MATERIALS,('#8b5a2b','#d4af37','#c9ced6','#b87333')))
    ld=json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"The Tabernacle: Types, Shadows & Fulfillment in Christ","description":DESC,"url":URL,"isAccessibleForFree":True,"isPartOf":{"@type":"WebSite","name":"Zay-Marie Press","url":"https://zaymariepress.com/"},"author":{"@type":"Person","name":"Alexander S. Marien"},"publisher":{"@type":"Organization","name":"Zay-Marie Press"}},ensure_ascii=False)
    pres=json.dumps([dict({'ids':p[1],'desc':p[2]},**({'stops':[{'title':t,'ids':i,'desc':d} for t,i,d in p[3]]} if len(p)>3 else {})) for p in PRESETS],ensure_ascii=False)
    js=JS.replace('__PRESETS__',pres)
    comp=('<div class="tw"><table class="cmp"><thead><tr><th></th><th>Aaron\u2019s Levitical priesthood</th><th>Jesus Christ, after the order of Melchizedek</th></tr></thead><tbody>'
     '<tr><th>Tribe</th><td>From Levi (Exod. 28:1; Heb. 7:11)</td><td>\u201cOur Lord sprang out of Juda\u201d (Heb. 7:14)</td></tr>'
     '<tr><th>Appointment</th><td>Made without an oath (Heb. 7:20\u201321)</td><td>Made with an oath: \u201cThou art a priest for ever\u201d (Heb. 7:21)</td></tr>'
     '<tr><th>Duration</th><td>Many priests, \u201cnot suffered to continue by reason of death\u201d (Heb. 7:23)</td><td>\u201cBecause he continueth ever, hath an unchangeable priesthood\u201d (Heb. 7:24)</td></tr>'
     '<tr><th>Offering</th><td>First for his own sins, then the people\u2019s (Lev. 16:11\u201317; Heb. 7:27)</td><td>\u201cThis he did once, when he offered up himself\u201d (Heb. 7:27)</td></tr>'
     '<tr><th>Sanctuary</th><td>The holy place made with hands, a pattern (Heb. 9:1\u20132, 24)</td><td>Heaven itself, \u201cnow to appear in the presence of God for us\u201d (Heb. 9:24)</td></tr></tbody></table></div>')
    def _lab(m):
        tds=re.findall(r'<td>.*?</td>',m.group(0))
        r=m.group(0)
        for t,l in zip(tds,('Aaron\u2019s Levitical priesthood','Jesus Christ, after the order of Melchizedek')): r=r.replace(t,t.replace('<td>','<td data-label="%s">'%l,1),1)
        return r
    comp=re.sub(r'<tr><th>[^<]+</th><td>.*?</tr>',_lab,comp)
    gd=('<div class="gd">'
     '<a href="commentary-typology-01-tabernacle-and-temple-typology.html"><img src="assets/typology-01-cover-v2-thumb.jpg" alt="Cover of Typology Commentary Volume 1" loading="lazy" decoding="async" width="70" height="105"/><b>Tabernacle &amp; Temple Typology</b><span>Typology Commentary Series, Volume 1. The argued case for the pattern, its fulfilment in Christ and where it does not pass to the Body.</span></a>'
     '<a href="commentary-typology-03-priesthood-typology.html"><b>Priesthood Typology: Aaron, Melchizedek &amp; Christ</b><span>Typology Commentary Series, Volume 3. Aaron\u2019s call, garments and day of atonement, set against the order of Melchizedek.</span></a>'
     '<a href="study-04-israel-and-the-body-of-christ.html"><b>Study 4: Israel and the Body of Christ</b><span>Digital Study. Why the passages about Israel\u2019s worship are kept distinct from the Body\u2019s own teaching.</span></a>'
     '<a href="study-42-one-baptism.html"><b>Study 42: One Baptism</b><span>Digital Study. Washings and baptisms read passage by passage.</span></a>'
     '<a href="%s" target="_blank" rel="noopener"><span class="free">FREE DOWNLOAD</span><b>The Tabernacle: Types, Shadows &amp; Fulfillment in Christ</b><span>A 6-page landscape PDF summary with a photograph for each of the 23 items.</span></a></div>')%PDFV
    out='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>%(T)s</title>
<meta name="description" content="%(D)s"/>
<link rel="canonical" href="%(U)s"/>
<link rel="icon" href="assets/zay-marie-press-favicon.png" type="image/png"/>
<meta property="og:type" content="website"/><meta property="og:site_name" content="Zay-Marie Press"/><meta property="og:title" content="%(T)s"/><meta property="og:description" content="%(D)s"/><meta property="og:url" content="%(U)s"/><meta property="og:image" content="https://zaymariepress.com/assets/share-site-default.jpg"/>
<meta name="twitter:card" content="summary_large_image"/><meta name="twitter:title" content="%(T)s"/><meta name="twitter:description" content="%(D)s"/><meta name="twitter:image" content="https://zaymariepress.com/assets/share-site-default.jpg"/>
<script type="application/ld+json">%(LD)s</script>
<style>%(CSS)s</style>
</head>
<body>
%(DEFS)s
<header class="top"><div class="wrap nav"><a class="brand" href="resources.html">Zay-Marie Press</a>
<nav class="navlinks" aria-label="On this page"><a href="#mapwrap">Map</a><a href="#components">Components</a><a href="#priest">High Priest</a><a href="#godeeper">Go Deeper</a></nav>
<a class="backbtn" href="resources.html">&larr; Back to Resources</a></div></header>
<main>
<div class="wrap hero"><div class="eyebrow">BIBLICAL TYPOLOGY &amp; RIGHT DIVISION \u00b7 EXODUS 25\u201340 \u00b7 HEBREWS 8\u201310</div>
<h1>The Tabernacle: Types, Shadows &amp; Fulfillment in Christ</h1>
<h2>An Interactive Visual Guide to the 15 Tabernacle Components, the High Priest\u2019s Garments, and Their Ultimate Fulfillment in Jesus Christ</h2>
<p class="intro">The wilderness Tabernacle was built according to the heavenly pattern shown to Moses on Mount Sinai (Exod. 25:40; Heb. 8:5) as \u201ca shadow of good things to come\u201d (Heb. 10:1; Col. 2:17). It belonged to Israel under the Law of Moses, and every curtain, board, metal, sacrifice and priestly garment pointed forward to the person and finished work of Jesus Christ. Believers today, in Paul\u2019s Mystery Program, can appreciate that picture of Christ without being placed under Mosaic ritual law.</p>
<div class="actions"><a class="btn" href="#mapwrap">Explore the Visual Map</a><a class="btn alt" href="%(PV)s" target="_blank" rel="noopener" onclick="if(window.open(this.href,'_blank')){return false}">Download Study Guide PDF (6 pages)</a></div>
<div class="note" style="text-align:left"><b>How to read the cards.</b> Each card gives the object\u2019s Old Testament type and the New Testament passages that speak of its fulfillment in Jesus Christ, in the King James Version. The mark under each card shows the kind of support: <b>Stated</b> (a New Testament passage names Christ or heaven as the fulfillment), <b>Shown by the context</b> (it follows from the passage\u2019s own argument) or <b>Inferred</b> (a pattern reading set beside the text that the Bible does not state). Hebrews and the Gospels are read in their own settings. The Body\u2019s own temple language (1 Corinthians 3:16; Ephesians 2:21\u201322) is a separate matter and is not a transfer of Israel\u2019s types.</div></div>

%(START)s

<section id="mapwrap"><div class="wrap"><h2 class="section-title">The Tabernacle Floor Plan</h2>
<p class="section-sub">The court (100 \u00d7 50 cubits) faces east; the tent (30 \u00d7 10 cubits) stands at the west. Select any numbered point, or a part of the plan, to light it up and open its card. Objects are not drawn to scale.</p>
<p style="text-align:center;margin:0 0 6px"><a class="skip" id="skipcomp" href="#components">Skip the plan and go to the component list</a></p>
<div class="mapbox"><div class="planrow">%(PLAN)s%(PLANP)s</div></div><p style="text-align:center"><button type="button" class="btn alt viewbig" id="viewbig">View plan larger</button></p>
<dialog class="dlg" id="dlg" aria-labelledby="dlgt"><header><p id="dlgt"><b style="color:#f7f7f2">The floor plan, enlarged.</b> Scroll to see all of it. Select a numbered point to open its card.</p><button type="button" class="btn" id="dlgclose">Close</button></header><div class="dlgbody"><div class="dlgplan" id="dlgplan"></div></div></dialog><p class="maptip" id="maptip" aria-live="polite">Select a numbered point or a part of the plan.</p>
<h3 class="hintline">Or choose by number</h3><div class="chips">%(CHIPS)s</div>
<h3 class="hintline">Quick walks</h3><div class="quick">%(QUICK)s</div>
<div class="walk" id="walkbar" aria-live="polite"><p class="ws" id="ws"></p><p class="wd" id="wd"></p><button type="button" class="btn alt" id="wprev">&larr; Previous</button><button type="button" class="btn" id="wnext">Next &rarr;</button><button type="button" class="btn alt" id="wend">End walk</button></div>
<details class="key"><summary>Color &amp; Material Key</summary><div class="keygrid"><div><h3>COLORS</h3><ul>%(COLORS)s</ul></div><div><h3>MATERIALS</h3><ul>%(MATS)s</ul></div></div><p style="font-size:14px;margin:0 0 14px;color:#aab4c4">These meanings are the guide\u2019s readings. The New Testament does not assign them color by color, so cards that rest on them are marked Inferred.</p></details>
</div></section>

<section id="components"><div class="wrap"><h2 class="section-title" id="comph" tabindex="-1">The Tabernacle Components</h2>
<p class="section-sub">Items 0\u201315: the whole tabernacle, the outer court, the holy place and the most holy place. Filter by zone, then open a card.</p>
%(KEY)s
<div class="tabs" role="group" aria-label="Filter by zone">%(TABS)s</div>
<p class="maptip" id="zcount" aria-live="polite"></p>
<div class="tools"><button type="button" class="q" id="expall">Expand all</button><button type="button" class="q" id="colall">Collapse all</button></div>
<div class="cards grp" id="grpA">%(CA)s</div></div></section>

<section id="priest"><div class="wrap"><h2 class="section-title">The High Priest\u2019s Garments &amp; Ministry</h2>
<p class="section-sub">Items 16\u201322 compare Aaron\u2019s Levitical high priesthood (Exodus 28; Leviticus 16) with Jesus Christ, our high priest after the order of Melchizedek (Hebrews 4:14\u201316; 7:22\u201328; 9:11\u201314).</p>
%(ACCESS)s
%(COMP)s
<div class="cards grp" id="grpB">%(CB)s</div></div></section>

<section id="teaches"><div class="wrap"><h2 class="section-title">What the Tabernacle Teaches</h2><p class="section-sub">Five statements, each with its source and how firmly the text supports it.</p>%(TEACH)s</div></section>

<section id="godeeper"><div class="wrap"><h2 class="section-title">Go Deeper</h2><p class="section-sub">This guide is a visual finding aid. The passages are argued in the volumes and studies below.</p>%(GD)s</div></section>
</main>
<footer class="footer"><strong>\u00a9 Zay-Marie Press</strong><br/>The Tabernacle: Types, Shadows &amp; Fulfillment in Christ \u00b7 A free resource in the Zay-Marie Press Resources library.</footer>
<script>%(JS)s</script>
</body>
</html>'''%dict(T=E(TITLE),D=E(DESC),U=URL,LD=ld.replace('</','<\\/'),CSS=CSS,PV=PDFV,PLAN=plan(split=True)[0],PLANP=plan(split=True)[1],START=START,KEY=KEY,ACCESS=ACCESS,TEACH=TEACH,CHIPS=chips,QUICK=quick,COLORS=colors,MATS=mats,TABS=tabs,DEFS=svgs.DEFS,CA=cards_a,CB=cards_b,COMP=comp,GD=gd,JS=js)
    open('tabernacle-types-and-shadows.html','w',encoding='utf-8').write(out)
    print('written',len(out))
if __name__=='__main__':
    build()
