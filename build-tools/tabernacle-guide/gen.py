# -*- coding: utf-8 -*-
"""Generates tabernacle-types-and-shadows.html. Run from the repo root:
   python3 -I build-tools/tabernacle-guide/gen.py
Edit data.py (content), svgs.py (art) or this file (page); never edit the generated HTML."""
import sys,html,json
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
def plan():
    s=[]
    ps=svgs
    s.append('<rect x="0" y="0" width="1060" height="500" fill="url(#gBg)"/>')
    s.append('<text x="50" y="22" font-size="12" fill="#c4cad4" font-family="Arial" letter-spacing="2">EAST \u2014 ENTRANCE</text><text x="810" y="22" text-anchor="end" font-size="12" fill="#c4cad4" font-family="Arial" letter-spacing="2">WEST \u2014 TOWARD THE SANCTUARY</text>')
    # court floor with soft light
    s.append('<defs><linearGradient id="gSand" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b3d5e"/><stop offset=".5" stop-color="#223250"/><stop offset="1" stop-color="#18243d"/></linearGradient><radialGradient id="gLight" cx=".92" cy=".35" r=".6"><stop offset="0" stop-color="#ffe9a0" stop-opacity=".30"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient></defs>')
    s.append('<rect x="50" y="40" width="760" height="370" fill="url(#gSand)"/><rect x="50" y="40" width="760" height="370" fill="url(#gLight)"/>')
    # 0 whole
    s.append('<g class="part" data-id="0"><rect x="42" y="30" width="776" height="414" fill="none" stroke="#d4af37" stroke-width="2" stroke-dasharray="3 7" pointer-events="stroke"/></g>')
    # 2 fence: curtain faces on the near (south) and side edges, pillars standing upright
    f=['<g class="part" data-id="2">']
    f.append('<rect x="50" y="410" width="760" height="32" fill="url(#gLinen)"/><rect x="50" y="410" width="760" height="32" fill="url(#pWeave)"/>'+ps.folds(50,410,760,32,76,.17))
    f.append('<rect x="50" y="36" width="760" height="6" fill="url(#gLinen)"/><rect x="46" y="40" width="8" height="372" fill="url(#gLinen)"/><rect x="806" y="40" width="8" height="372" fill="url(#gLinen)"/>')
    f.append('<rect x="48" y="407" width="764" height="5" rx="2" fill="url(#gSilverH)"/>')
    for x in range(50,811,38): f.append(ps.pillar(x,396,444,9))
    for y in range(78,412,38): f.append('<circle cx="50" cy="%d" r="4.5" fill="url(#gBrass)" stroke="#4a2509" stroke-width=".8"/><circle cx="810" cy="%d" r="4.5" fill="url(#gBrass)" stroke="#4a2509" stroke-width=".8"/>'%(y,y))
    for x in range(88,811,38): f.append('<circle cx="%d" cy="39" r="4.5" fill="url(#gBrass)" stroke="#4a2509" stroke-width=".8"/>'%x)
    f.append('</g>');s.append(''.join(f))
    # 1 gate (east): upright posts, woven curtain, shadow
    gt=['<g class="part" data-id="1">']
    for k,c in enumerate(('gBlue','gPurple','gScarlet','gLinen')): gt.append('<rect x="42" y="%d" width="16" height="38" fill="url(#%s)"/><rect x="42" y="%d" width="16" height="38" fill="url(#pWeave)"/>'%(154+k*38,c,154+k*38))
    gt.append(ps.folds(42,154,16,152,10,.22))
    for y in (148,306): gt.append(ps.pillar(50,y-6,y+6,12,False)+'<circle cx="50" cy="%d" r="7" fill="url(#gBrass)" stroke="#4a2509"/>'%y)
    gt.append('</g>');s.append(''.join(gt))
    # 3 altar: box with glowing fire and smoke
    s.append('<g class="part" data-id="3"><circle cx="210" cy="230" r="46" fill="url(#rHalo)" opacity=".75"/>'
      '<rect x="188" y="226" width="44" height="30" fill="url(#gBrassH)" stroke="#4a2509" stroke-width="1.2" filter="url(#fShadow)"/>'
      '<rect x="188" y="226" width="44" height="30" fill="url(#pGrain)" opacity=".2"/>'+''.join('<line x1="%d" y1="230" x2="%d" y2="253" stroke="#2a1306" stroke-width="1"/>'%(194+i*8,194+i*8) for i in range(5))+
      '<path d="M184 207 h52 l-4 19 h-44z" fill="url(#gBrassV)" stroke="#4a2509" stroke-width="1.2"/>'
      '<ellipse cx="210" cy="212" rx="22" ry="6" fill="url(#rCoal)"/>'
      '<path d="M184 207 l-3 -9 l7 8z M236 207 l3 -9 l-7 8z" fill="url(#gBrassV)" stroke="#4a2509" stroke-width=".8"/>'
      +ps.drop(200,213,1.5)+ps.drop(210,211,2.0)+ps.drop(220,213,1.5)+
      '<g fill="none" stroke="#d6deea" stroke-linecap="round" opacity=".55" filter="url(#fSoft)"><path d="M206 196 q-10 -12 2 -22 q10 -8 -2 -18" stroke-width="5"/><path d="M216 196 q10 -10 -1 -20" stroke-width="4"/></g>'
      '<rect x="168" y="238" width="84" height="4" rx="2" fill="url(#gWoodH)"/></g>')
    # 4 offerings
    s.append('<g class="part" data-id="4">'+ps.drop(178,286,1.0)+'<rect x="170" y="288" width="16" height="10" fill="url(#gBrassH)"/><path d="M196 298 q-2 -14 8 -16" stroke="#e6c35a" stroke-width="2.4" fill="none"/><ellipse cx="214" cy="292" rx="8" ry="5" fill="#d9a65a" stroke="#8a5a1c"/><ellipse cx="230" cy="292" rx="8" ry="5" fill="#c9923f" stroke="#8a5a1c"/><ellipse cx="246" cy="292" rx="9" ry="5.5" fill="#f1ead5"/></g>')
    # 5 laver
    s.append('<g class="part" data-id="5"><ellipse cx="352" cy="240" rx="26" ry="9" fill="#000" opacity=".45" filter="url(#fSoft)"/><circle cx="350" cy="230" r="19" fill="url(#gBrassH)" stroke="#4a2509" stroke-width="1.6" filter="url(#fShadow)"/><circle cx="350" cy="230" r="14" fill="url(#gWater)"/><ellipse cx="344" cy="225" rx="7" ry="3" fill="#fff" opacity=".55"/><path d="M340 233 q8 -3 16 0" stroke="#fff" stroke-opacity=".7" fill="none"/></g>')
    # 6 coverings: four layers rolled back along the north side of the tent
    s.append('<g class="part" data-id="6">'
      '<path d="M556 186 h236 l-8 -10 h-228z" fill="#4f5b52" filter="url(#fShadow)"/><path d="M552 176 h244 l-8 -10 h-228z" fill="url(#gScarlet)"/><path d="M548 166 h252 l-8 -10 h-236z" fill="#3a3a40"/><path d="M544 156 h260 l-8 -10 h-244z" fill="url(#gBlue)"/>'
      '<path d="M544 156 h260 l-8 -10 h-244z" fill="url(#pWeave)"/>'
      '<rect x="560" y="192" width="228" height="76" fill="none" stroke="url(#gGold)" stroke-width="3"/></g>')
    # tent interior floor
    s.append('<rect x="563" y="195" width="146" height="70" fill="#3a2f12"/><rect x="563" y="195" width="146" height="70" fill="url(#gGoldH)" opacity=".22"/><rect x="715" y="195" width="70" height="70" fill="#4a3a12"/>')
    s.append('<g class="part" data-id="7"><rect x="563" y="195" width="146" height="70" fill="#ffe08a" opacity=".05"/>'
      '<rect x="560" y="268" width="228" height="30" fill="url(#gGoldH)" filter="url(#fShadow)"/><rect x="560" y="268" width="228" height="30" fill="url(#pGrain)" opacity=".25"/>'+''.join('<rect x="%d" y="268" width="1.6" height="30" fill="#6b4d0a" opacity=".7"/>'%(560+i*19) for i in range(1,12))+
      ''.join('<rect x="%d" y="294" width="17" height="7" rx="1.5" fill="url(#gSilverH)" stroke="#586072" stroke-width=".6"/>'%(561+i*19) for i in range(12))+'</g>')
    # 8 candlestick
    cd='<g class="part" data-id="8"><circle cx="612" cy="210" r="30" fill="url(#rHalo)" opacity=".6"/><rect x="590" y="208" width="44" height="4" rx="2" fill="url(#gGoldH)"/><path d="M612 210 q-18 -2 -20 -14 M612 210 q18 -2 20 -14 M612 210 q-10 -2 -11 -9 M612 210 q10 -2 11 -9" fill="none" stroke="url(#gGold)" stroke-width="2.4"/>'
    cd+=''.join(ps.drop(x,196,.8) for x in (592,601,612,623,632))+'</g>';s.append(cd)
    s.append('<g class="part" data-id="9"><rect x="594" y="242" width="40" height="20" rx="2" fill="url(#gGoldV)" stroke="#6b4d0a" filter="url(#fShadow)"/>'+''.join('<rect x="%d" y="%d" width="15" height="6" rx="1.5" fill="#d9a65a" stroke="#8a5a1c" stroke-width=".5"/>'%(598+sx*18,246+y*6) for sx in (0,1) for y in (0,1))+'</g>')
    s.append('<g class="part" data-id="10"><circle cx="683" cy="230" r="26" fill="url(#rHalo)" opacity=".5"/><rect x="672" y="219" width="22" height="22" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width="1.5" filter="url(#fShadow)"/><ellipse cx="683" cy="230" rx="7" ry="7" fill="url(#rCoal)"/><g fill="none" stroke="#e1e6f0" stroke-linecap="round" opacity=".5" filter="url(#fSoft)"><path d="M683 220 q-7 -9 0 -16" stroke-width="3.4"/></g></g>')
    # 11 vail
    s.append('<g class="part" data-id="11">'+''.join('<rect x="708" y="%d" width="9" height="19" fill="url(#%s)"/>'%(192+k*19,c) for k,c in enumerate(('gBlue','gPurple','gScarlet','gLinen')))+'<rect x="708" y="192" width="9" height="76" fill="url(#pWeave)"/><rect x="706" y="190" width="13" height="3" fill="url(#gGoldH)"/></g>')
    s.append('<g class="part" data-id="12"><rect x="717" y="196" width="68" height="68" fill="none" stroke="#e8c547" stroke-width="2" stroke-dasharray="6 4"/><rect x="717" y="196" width="68" height="68" fill="url(#rHalo)" opacity=".28"/></g>')
    s.append('<g class="part" data-id="13"><rect x="730" y="224" width="38" height="22" rx="2" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width="1.5" filter="url(#fShadow)"/><rect x="726" y="233" width="46" height="3" fill="url(#gWoodH)"/></g>')
    s.append('<g class="part" data-id="14"><rect x="728" y="214" width="42" height="9" rx="2" fill="url(#gGoldV)" stroke="#6b4d0a"/><path d="M730 212 q8 -12 18 -2 M768 212 q-8 -12 -18 -2" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width=".8"/><circle cx="749" cy="208" r="9" fill="url(#rSky)"/></g>')
    s.append('<g class="part" data-id="15"><g filter="url(#fGlow)"><circle cx="722" cy="150" r="17" fill="url(#rCloud)"/><circle cx="746" cy="140" r="22" fill="url(#rCloud)"/><circle cx="772" cy="150" r="16" fill="url(#rCloud)"/><circle cx="740" cy="160" r="16" fill="url(#rCloud)"/></g><path d="M748 196 C736 184 744 176 748 164 C752 176 762 184 748 196z" fill="url(#rFire)" filter="url(#fGlow)"/><circle cx="748" cy="150" r="46" fill="url(#rHalo)" opacity=".5"/></g>')
    s.append('<text x="430" y="62" text-anchor="middle" font-size="13" fill="#d28a4a" font-family="Arial" letter-spacing="3">OUTER COURT \u00b7 100 \u00d7 50 CUBITS</text>')
    s.append('<text x="636" y="330" text-anchor="middle" font-size="11" fill="#e8c547" font-family="Arial" letter-spacing="2">HOLY PLACE</text><text x="750" y="330" text-anchor="middle" font-size="11" fill="#e8c547" font-family="Arial" letter-spacing="2">MOST HOLY</text>')
    pos={0:(62,56),1:(24,230),2:(430,40),3:(150,196),4:(212,320),5:(350,196),6:(640,166),7:(600,284),8:(612,200),9:(612,252),10:(683,205),
         11:(712,180),12:(750,348),13:(748,260),14:(748,205),15:(748,120)}
    for i,(x,y) in pos.items(): s.append(hs(i,x,y,N[i]))
    # priest inset
    s.append('<rect x="840" y="40" width="200" height="400" rx="8" fill="#14223a" stroke="#32435f"/><text x="940" y="62" text-anchor="middle" font-size="12" fill="#e8c547" font-family="Arial" letter-spacing="2">THE HIGH PRIEST</text>')
    s.append('<g transform="translate(845 74) scale(.95)">'+svgs.figure_body(None)+
      ''.join('<rect class="part gar" data-id="%d" x="%d" y="%d" width="%d" height="%d" rx="4" fill="transparent"/>'%(i,*r) for i,r in
        {17:(78,8,44,28),18:(58,60,84,20),19:(78,84,44,44),21:(62,141,76,16),20:(50,200,100,18),16:(52,222,96,26),22:(138,150,36,44)}.items())+'</g>')
    for i,(x,y) in {17:(944,92),18:(910,140),19:(940,200),21:(940,230),20:(940,274),16:(940,316),22:(1005,246)}.items(): s.append(hs(i,x,y,N[i]))
    return '<svg id="plan" viewBox="0 0 1060 460" xmlns="http://www.w3.org/2000/svg" role="group" aria-label="Interactive floor plan of the tabernacle court and the high priest. Numbered points open the matching card below.">'+''.join(s)+'</svg>'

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
def card(it):
    i,name,z,dims,refs,typ,ful,tg,ak=it
    pr=' \u00b7 '.join([E(dims),E(refs)])
    return ('<details class="card" id="item-%d" data-id="%d" data-zone="%s"><summary><span class="num">%d</span><span class="ttl">%s<small>%s</small></span>'
      '<span class="zb z-%s">%s</span><span class="tg t-%s">%s</span></summary><div class="cbody"><div class="cart">%s%s</div><div class="ctext">'
      '<h4>Dimensions &amp; Scripture</h4><p>%s. <span class="refs">%s</span></p><h4>Old Testament Type / Shadow</h4><p>%s</p>'
      '<h4>New Testament Fulfillment in Jesus Christ</h4><p>%s</p><p class="acts"><button type="button" class="showmap">Show on the map</button><span class="tagnote">Evidence: <b>%s</b></span></p></div></div></details>')%(
      i,i,z,i,E(name),E(dims),z,ZNAME[z],tg,TAGN[tg],photo(i),'',E(dims),E(refs),E(typ),E(ful),TAGN[tg])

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
@media(min-width:821px){.cbody{grid-template-columns:minmax(300px,440px) 1fr}}
@media(max-width:820px){.navlinks{display:none}.cbody{grid-template-columns:1fr}.keygrid{grid-template-columns:1fr}.card summary{flex-wrap:wrap}.zb{order:5}.tg{order:6}.ttl{flex-basis:calc(100% - 60px)}.hero{padding-top:44px}.card summary::after{margin-left:0}}
@media print{
 body{background:#fff;color:#111;font-size:11pt}.top,.actions,.tabs,.quick,.hintline,.walk,.tools,.mapbox .maptip,.chips,.showmap,.footer,#mapwrap .chips,.noprint{display:none!important}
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
var cards=$$('.card'),hots=$$('.hs'),parts=$$('.part'),chips=$$('.chip'),cur=null,zone='all',walk=null,wi=0;
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var names={};cards.forEach(function(c){names[c.dataset.id]=$('.ttl',c).childNodes[0].textContent});
function inZone(id){var c=$('#item-'+id);return zone==='all'||c.dataset.zone===zone}
function mark(){
 hots.concat(parts,chips).forEach(function(e){var id=e.dataset.id;e.classList.toggle('active',String(id)===String(cur));e.classList.toggle('dim',!inZone(id));
  e.classList.toggle('inwalk',!!walk&&walk.ids.indexOf(+id)>-1)});
 chips.forEach(function(c){c.setAttribute('aria-pressed',String(c.dataset.id)===String(cur))});
 cards.forEach(function(c){c.classList.toggle('active',c.dataset.id===String(cur))});
}
function select(id,opt){opt=opt||{};id=+id;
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
function step(){var id=walk.ids[wi];$('#ws').textContent='Step '+(wi+1)+' of '+walk.ids.length+': '+id+'. '+names[id];$('#wd').textContent=walk.desc;
 $('#wprev').disabled=wi===0;$('#wnext').disabled=wi===walk.ids.length-1;select(id)}
function startWalk(k){var p=PRESETS[k];if(walk&&walk.k===k){endWalk();return}
 walk={k:k,ids:p.ids,desc:p.desc};wi=0;$$('.q').forEach(function(q,i){q.setAttribute('aria-pressed',String(i===k))});$('#walkbar').classList.add('on');step()}
var PRESETS=__PRESETS__;
document.addEventListener('click',function(e){
 var t=e.target.closest('[data-id]');
 if(t&&(t.classList.contains('hs')||t.classList.contains('part')||t.classList.contains('chip'))){select(t.dataset.id);return}
 if(e.target.closest('.showmap')){var id=e.target.closest('.card').dataset.id;cur=+id;mark();$('#mapwrap').scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});return}
 var tb=e.target.closest('.tab');if(tb){setZone(tb.dataset.zone);return}
 var q=e.target.closest('.q');if(q){startWalk(+q.dataset.k);return}
 if(e.target.id==='wprev'&&wi>0){wi--;step()}
 if(e.target.id==='wnext'&&wi<walk.ids.length-1){wi++;step()}
 if(e.target.id==='wend')endWalk();
 if(e.target.id==='expall'){cards.forEach(function(c){if(!c.hidden)c.open=true})}
 if(e.target.id==='colall'){cards.forEach(function(c){c.open=false})}
 if(e.target.id==='printbtn'){window.print()}
});
document.addEventListener('keydown',function(e){var h=e.target.closest&&e.target.closest('.hs');if(h&&(e.key==='Enter'||e.key===' ')){e.preventDefault();select(h.dataset.id)}});
function tip(e){var h=e.target.closest&&e.target.closest('.hs,.part');$('#maptip').textContent=h?h.dataset.id+'. '+names[h.dataset.id]:'Select a numbered point or a part of the plan.'}
$('#plan').addEventListener('mouseover',tip);$('#plan').addEventListener('focusin',tip);$('#plan').addEventListener('mouseleave',function(){$('#maptip').textContent='Select a numbered point or a part of the plan.'});
var was=null;window.addEventListener('beforeprint',function(){was=cards.map(function(c){return c.open});cards.forEach(function(c){c.open=true})});
window.addEventListener('afterprint',function(){if(was)cards.forEach(function(c,i){c.open=was[i]})});
setZone('all');
var m=/#item-(\d+)/.exec(location.hash);if(m&&$('#item-'+m[1])){setTimeout(function(){select(m[1])},50)}
})();
'''
def build():
    cards_a=''.join(card(i) for i in ITEMS if i[0]<=15)
    cards_b=''.join(card(i) for i in ITEMS if i[0]>=16)
    chips=''.join('<button type="button" class="chip" data-id="%d" aria-pressed="false"><b>%d</b><span>%s</span></button>'%(i[0],i[0],E(i[1])) for i in ITEMS)
    tabs=''.join('<button type="button" class="tab" data-zone="%s" aria-pressed="%s">%s (%d)</button>'%(z,'true' if z=='all' else 'false',E(n),c) for z,n,c in ZONES)
    quick=''.join('<button type="button" class="q" data-k="%d" aria-pressed="false">%s</button>'%(k,E(p[0])) for k,p in enumerate(PRESETS))
    colors=''.join('<li><span class="sw" style="background:%s"></span><span><b style="color:#f7f7f2">%s</b>: %s</span></li>'%(c,E(n),E(m)) for n,m,c in COLORS)
    mats=''.join('<li><span class="sw" style="background:%s"></span><span><b style="color:#f7f7f2">%s</b>: %s</span></li>'%(c,E(n),E(m)) for (n,m),c in zip(MATERIALS,('#8b5a2b','#d4af37','#c9ced6','#b87333')))
    ld=json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"The Tabernacle: Types, Shadows & Fulfillment in Christ","description":DESC,"url":URL,"isAccessibleForFree":True,"isPartOf":{"@type":"WebSite","name":"Zay-Marie Press","url":"https://zaymariepress.com/"},"author":{"@type":"Person","name":"Alexander S. Marien"},"publisher":{"@type":"Organization","name":"Zay-Marie Press"}},ensure_ascii=False)
    pres=json.dumps([{'ids':p[1],'desc':p[2]} for p in PRESETS],ensure_ascii=False)
    js=JS.replace('__PRESETS__',pres)
    comp=('<div class="tw"><table class="cmp"><thead><tr><th></th><th>Aaron\u2019s Levitical priesthood</th><th>Jesus Christ, after the order of Melchizedek</th></tr></thead><tbody>'
     '<tr><th>Tribe</th><td>From Levi (Exod. 28:1; Heb. 7:11)</td><td>\u201cOur Lord sprang out of Juda\u201d (Heb. 7:14)</td></tr>'
     '<tr><th>Appointment</th><td>Made without an oath (Heb. 7:20\u201321)</td><td>Made with an oath: \u201cThou art a priest for ever\u201d (Heb. 7:21)</td></tr>'
     '<tr><th>Duration</th><td>Many priests, \u201cnot suffered to continue by reason of death\u201d (Heb. 7:23)</td><td>\u201cBecause he continueth ever, hath an unchangeable priesthood\u201d (Heb. 7:24)</td></tr>'
     '<tr><th>Offering</th><td>First for his own sins, then the people\u2019s (Lev. 16:11\u201317; Heb. 7:27)</td><td>\u201cThis he did once, when he offered up himself\u201d (Heb. 7:27)</td></tr>'
     '<tr><th>Sanctuary</th><td>The holy place made with hands, a pattern (Heb. 9:1\u20132, 24)</td><td>Heaven itself, \u201cnow to appear in the presence of God for us\u201d (Heb. 9:24)</td></tr></tbody></table></div>')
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
<div class="actions"><a class="btn" href="#mapwrap">Explore the Visual Map</a><a class="btn alt" href="%(PV)s" target="_blank" rel="noopener" onclick="if(window.open(this.href,'_blank')){return false}">Download Study Guide PDF (6 pages)</a><button type="button" class="btn alt" id="printbtn">Print This Guide</button></div>
<div class="note" style="text-align:left"><b>How to read the cards.</b> Each card gives the object\u2019s Old Testament type and the New Testament passages that speak of its fulfillment in Jesus Christ, in the King James Version. The mark under each card shows the kind of support: <b>Stated</b> (a New Testament passage names Christ or heaven as the fulfillment), <b>Shown by the context</b> (it follows from the passage\u2019s own argument) or <b>Inferred</b> (a pattern reading set beside the text that the Bible does not state). Hebrews and the Gospels are read in their own settings. The Body\u2019s own temple language (1 Corinthians 3:16; Ephesians 2:21\u201322) is a separate matter and is not a transfer of Israel\u2019s types.</div></div>

<section id="mapwrap"><div class="wrap"><h2 class="section-title">The Tabernacle Floor Plan</h2>
<p class="section-sub">The court (100 \u00d7 50 cubits) faces east; the tent (30 \u00d7 10 cubits) stands at the west. Select any numbered point, or a part of the plan, to light it up and open its card. Objects are not drawn to scale.</p>
<div class="mapbox">%(PLAN)s</div><p class="maptip" id="maptip" aria-live="polite">Select a numbered point or a part of the plan.</p>
<h3 class="hintline">Or choose by number</h3><div class="chips">%(CHIPS)s</div>
<h3 class="hintline">Quick walks</h3><div class="quick">%(QUICK)s</div>
<div class="walk" id="walkbar" aria-live="polite"><p class="ws" id="ws"></p><p class="wd" id="wd"></p><button type="button" class="btn alt" id="wprev">&larr; Previous</button><button type="button" class="btn" id="wnext">Next &rarr;</button><button type="button" class="btn alt" id="wend">End walk</button></div>
<details class="key"><summary>Color &amp; Material Key</summary><div class="keygrid"><div><h3>COLORS</h3><ul>%(COLORS)s</ul></div><div><h3>MATERIALS</h3><ul>%(MATS)s</ul></div></div><p style="font-size:14px;margin:0 0 14px;color:#aab4c4">These meanings are the guide\u2019s readings. The New Testament does not assign them color by color, so cards that rest on them are marked Inferred.</p></details>
</div></section>

<section id="components"><div class="wrap"><h2 class="section-title">The Tabernacle Components</h2>
<p class="section-sub">Items 0\u201315: the whole tabernacle, the outer court, the holy place and the most holy place. Filter by zone, then open a card.</p>
<div class="tabs" role="group" aria-label="Filter by zone">%(TABS)s</div>
<p class="maptip" id="zcount" aria-live="polite"></p>
<div class="tools"><button type="button" class="q" id="expall">Expand all</button><button type="button" class="q" id="colall">Collapse all</button></div>
<div class="cards grp" id="grpA">%(CA)s</div></div></section>

<section id="priest"><div class="wrap"><h2 class="section-title">The High Priest\u2019s Garments &amp; Ministry</h2>
<p class="section-sub">Items 16\u201322 compare Aaron\u2019s Levitical high priesthood (Exodus 28; Leviticus 16) with Jesus Christ, our high priest after the order of Melchizedek (Hebrews 4:14\u201316; 7:22\u201328; 9:11\u201314).</p>
%(COMP)s
<div class="cards grp" id="grpB">%(CB)s</div></div></section>

<section id="godeeper"><div class="wrap"><h2 class="section-title">Go Deeper</h2><p class="section-sub">This guide is a visual finding aid. The passages are argued in the volumes and studies below.</p>%(GD)s</div></section>
</main>
<footer class="footer"><strong>\u00a9 Zay-Marie Press</strong><br/>The Tabernacle: Types, Shadows &amp; Fulfillment in Christ \u00b7 A free resource in the Zay-Marie Press Resources library.</footer>
<script>%(JS)s</script>
</body>
</html>'''%dict(T=E(TITLE),D=E(DESC),U=URL,LD=ld.replace('</','<\\/'),CSS=CSS,PV=PDFV,PLAN=plan(),CHIPS=chips,QUICK=quick,COLORS=colors,MATS=mats,TABS=tabs,DEFS=svgs.DEFS,CA=cards_a,CB=cards_b,COMP=comp,GD=gd,JS=js)
    open('tabernacle-types-and-shadows.html','w',encoding='utf-8').write(out)
    print('written',len(out))
if __name__=='__main__':
    build()
