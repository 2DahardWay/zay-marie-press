# -*- coding: utf-8 -*-
"""Detailed inline SVG illustrations for the Tabernacle guide. Original artwork (no external images).
All gradients, patterns and filters live in DEFS, which the page includes once (hidden svg) so every
illustration can reference them by id."""

DEFS='''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<linearGradient id="gGold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3b0"/><stop offset=".22" stop-color="#ecc94f"/><stop offset=".5" stop-color="#b98f1c"/><stop offset=".74" stop-color="#f1d46a"/><stop offset="1" stop-color="#7a5a0e"/></linearGradient>
<linearGradient id="gGoldH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a5a0e"/><stop offset=".3" stop-color="#f6dc7a"/><stop offset=".5" stop-color="#fff3b0"/><stop offset=".75" stop-color="#c39a24"/><stop offset="1" stop-color="#6b4d0a"/></linearGradient>
<linearGradient id="gGoldV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe58a"/><stop offset=".45" stop-color="#d1a82d"/><stop offset="1" stop-color="#7a5a0e"/></linearGradient>
<linearGradient id="gBrass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6c08a"/><stop offset=".3" stop-color="#cf7d33"/><stop offset=".6" stop-color="#8f4c1a"/><stop offset=".85" stop-color="#d8934e"/><stop offset="1" stop-color="#5a2f0f"/></linearGradient>
<linearGradient id="gBrassH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a2f0f"/><stop offset=".28" stop-color="#e8a566"/><stop offset=".48" stop-color="#ffd5a3"/><stop offset=".72" stop-color="#b8662a"/><stop offset="1" stop-color="#4a2509"/></linearGradient>
<linearGradient id="gBrassV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1b77c"/><stop offset=".5" stop-color="#b8662a"/><stop offset="1" stop-color="#5a2f0f"/></linearGradient>
<linearGradient id="gSilverH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6c7587"/><stop offset=".3" stop-color="#e7eaf0"/><stop offset=".5" stop-color="#ffffff"/><stop offset=".75" stop-color="#a9b1bf"/><stop offset="1" stop-color="#586072"/></linearGradient>
<linearGradient id="gSilver" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".4" stop-color="#c3c9d4"/><stop offset=".7" stop-color="#8a93a3"/><stop offset="1" stop-color="#d8dce4"/></linearGradient>
<linearGradient id="gWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c99560"/><stop offset=".5" stop-color="#936036"/><stop offset="1" stop-color="#5e3a1c"/></linearGradient>
<linearGradient id="gWoodH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5e3a1c"/><stop offset=".35" stop-color="#bf8a58"/><stop offset=".6" stop-color="#8b5a2b"/><stop offset="1" stop-color="#4b2d14"/></linearGradient>
<linearGradient id="gBlue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b93ee"/><stop offset=".6" stop-color="#3a66cf"/><stop offset="1" stop-color="#1f3f94"/></linearGradient>
<linearGradient id="gPurple" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a56bc8"/><stop offset=".6" stop-color="#7b3fa0"/><stop offset="1" stop-color="#4c1f69"/></linearGradient>
<linearGradient id="gScarlet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e5604f"/><stop offset=".6" stop-color="#bf3225"/><stop offset="1" stop-color="#7c1a12"/></linearGradient>
<linearGradient id="gLinen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf4"/><stop offset=".6" stop-color="#ece5cf"/><stop offset="1" stop-color="#c9c0a3"/></linearGradient>
<linearGradient id="gWater" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a6e0ff"/><stop offset=".5" stop-color="#4b9bd6"/><stop offset="1" stop-color="#1f5f9c"/></linearGradient>
<linearGradient id="gStone" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d7d9de"/><stop offset="1" stop-color="#8d929d"/></linearGradient>
<radialGradient id="gBg" cx=".5" cy=".4" r=".75"><stop offset="0" stop-color="#22385f"/><stop offset=".6" stop-color="#14233e"/><stop offset="1" stop-color="#0a1426"/></radialGradient>
<radialGradient id="rHalo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6c8" stop-opacity=".95"/><stop offset=".35" stop-color="#ffd25c" stop-opacity=".55"/><stop offset="1" stop-color="#ffb52e" stop-opacity="0"/></radialGradient>
<radialGradient id="rFire" cx=".5" cy=".75" r=".7"><stop offset="0" stop-color="#fff6c0"/><stop offset=".35" stop-color="#ffb93b"/><stop offset=".75" stop-color="#e8531d"/><stop offset="1" stop-color="#b3260c"/></radialGradient>
<radialGradient id="rCloud" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#d9e3f3"/><stop offset="1" stop-color="#93a8c9"/></radialGradient>
<radialGradient id="rCoal" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe08a"/><stop offset=".5" stop-color="#ff7a1f"/><stop offset="1" stop-color="#7a1d08"/></radialGradient>
<radialGradient id="rOnyx" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#d8c9a8"/><stop offset=".5" stop-color="#7d5a2e"/><stop offset="1" stop-color="#2a1a0a"/></radialGradient>
<radialGradient id="rSky" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#ffffff" stop-opacity=".9"/><stop offset="1" stop-color="#ffd25c" stop-opacity="0"/></radialGradient>
<pattern id="pGrain" width="14" height="6" patternUnits="userSpaceOnUse"><path d="M0 1.5 Q4 0 7 1.5 T14 1.5 M0 4.5 Q4 3 7 4.5 T14 4.5" fill="none" stroke="#3b210c" stroke-opacity=".32" stroke-width=".7"/></pattern>
<pattern id="pWeave" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 .5H4M0 2.5H4" stroke="#000" stroke-opacity=".12" stroke-width=".6"/><path d="M.5 0V4M2.5 0V4" stroke="#fff" stroke-opacity=".12" stroke-width=".6"/></pattern>
<pattern id="pFelt" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".6" fill="#000" fill-opacity=".25"/><circle cx="3.5" cy="3.3" r=".5" fill="#fff" fill-opacity=".14"/></pattern>
<pattern id="pHair" width="6" height="9" patternUnits="userSpaceOnUse"><path d="M1 0V9M3 0V9M5 0V9" stroke="#fff" stroke-opacity=".12" stroke-width=".7"/></pattern>
<filter id="fShadow" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="1.6" dy="2.6" stdDeviation="2" flood-color="#000" flood-opacity=".55"/></filter>
<filter id="fGlow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="fSoft" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="2.4"/></filter>
</defs></svg>'''

def wrap(inner,vb='0 0 240 150',label='',cap=''):
    c=('<text x="120" y="144" text-anchor="middle" font-size="8.5" fill="#c4cad4" font-family="Arial" letter-spacing=".3">%s</text>'%cap) if cap else ''
    return ('<svg class="art" viewBox="%s" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">'
            '<rect width="100%%" height="100%%" fill="url(#gBg)"/>%s%s</svg>')%(vb,label,inner,c)

def ground(y=124,cx=120,rx=100):
    return '<ellipse cx="%d" cy="%d" rx="%d" ry="7" fill="#000" opacity=".4" filter="url(#fSoft)"/>'%(cx,y,rx)
def folds(x,y,w,h,n,op=.22):
    s=''
    step=w/float(n)
    for i in range(n):
        s+='<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s" opacity="%.2f"/>'%(x+i*step,y,step/2.0,h,'#000' if i%2==0 else '#fff',op if i%2==0 else op*.55)
    return s
def pillar(x,y1,y2,w=8,cap=True,grad='gBrassH'):
    s='<rect x="%.1f" y="%d" width="%d" height="%d" fill="url(#%s)" filter="url(#fShadow)"/>'%(x-w/2.0,y1,w,y2-y1,grad)
    if cap: s+='<rect x="%.1f" y="%d" width="%d" height="4" rx="1" fill="url(#gSilverH)"/><ellipse cx="%.1f" cy="%d" rx="%.1f" ry="2" fill="url(#gSilver)"/>'%(x-w/2.0-1,y1-3,w+2,x,y1-3,(w+2)/2.0)
    s+='<ellipse cx="%.1f" cy="%d" rx="%.1f" ry="3" fill="url(#gBrassH)" stroke="#3a1c06" stroke-width=".6"/>'%(x,y2,w*.9)
    return s
def drop(x,y,s=1.0,glow=True):
    """A lamp flame: teardrop with warm halo."""
    o=''
    if glow: o+='<circle cx="%.1f" cy="%.1f" r="%.1f" fill="url(#rHalo)"/>'%(x,y-4*s,11*s)
    o+='<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f z" fill="url(#rFire)"/>'%(x,y,x-3*s,y-2*s,x-2.6*s,y-6*s,x,y-10*s,x+2.6*s,y-6*s,x+3*s,y-2*s,x,y)
    o+='<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#fff8d0" opacity=".9"/>'%(x,y-2.6*s,1*s,2.3*s)
    return o

# ------------------------------------------------------------ objects
def gate():
    s=ground(126)
    # curtain: four bands
    cols=['gBlue','gPurple','gScarlet','gLinen']
    for i,c in enumerate(cols):
        s+='<rect x="%d" y="40" width="40" height="70" fill="url(#%s)"/><rect x="%d" y="40" width="40" height="70" fill="url(#pWeave)"/>'%(40+i*40,c,40+i*40)
    s+=folds(40,40,160,70,32,.2)
    s+='<path d="M40 40 q20 8 40 0 q20 8 40 0 q20 8 40 0 q20 8 40 0" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="1.2"/>'
    s+='<rect x="38" y="36" width="164" height="5" rx="2" fill="url(#gSilverH)"/>'
    for x in (36,76,156,196): s+=pillar(x,28,112,9)
    for x in (56,96,136,176): s+='<circle cx="%d" cy="39" r="2" fill="url(#gSilver)"/>'%x
    return wrap(s,label='Gate of the court: four brazen pillars with silver capitals holding a woven curtain of blue, purple, scarlet and fine twined white linen',cap='20 cubits wide \u00b7 5 cubits high \u00b7 four pillars of brass')

def fence():
    s=ground(124)
    for k,x in enumerate(range(24,224,32)):
        pass
    s+='<rect x="14" y="40" width="212" height="70" fill="url(#gLinen)"/><rect x="14" y="40" width="212" height="70" fill="url(#pWeave)"/>'
    s+=folds(14,40,212,70,40,.16)
    s+='<path d="M14 110 q16 6 32 0 q16 6 32 0 q16 6 32 0 q16 6 32 0 q16 6 32 0 q16 6 32 0 q16 6 20 0 V112 H14z" fill="#d2c9ad"/>'
    s+='<rect x="12" y="37" width="216" height="4" rx="2" fill="url(#gSilverH)"/>'
    for x in range(14,227,32): s+=pillar(x,30,114,8)
    for x in range(30,227,32): s+='<circle cx="%d" cy="39" r="1.8" fill="url(#gSilver)"/>'%x
    return wrap(s,label='Court fence: white linen curtains hung from brazen pillars with silver hooks and fillets',cap='fine twined linen \u00b7 pillars of brass \u00b7 5 cubits high')

def altar():
    s=ground(126,120,86)
    # smoke
    s+='<g fill="none" stroke="#cfd6e2" stroke-linecap="round" filter="url(#fSoft)"><path d="M112 54 q-14 -14 2 -26 q14 -10 -2 -22" stroke-width="5" opacity=".5"/><path d="M128 52 q14 -12 -2 -24 q-12 -9 3 -21" stroke-width="4" opacity=".4"/><path d="M121 56 q-6 -16 6 -30" stroke-width="3" opacity=".35"/></g>'
    # fire and wood
    s+='<circle cx="120" cy="56" r="26" fill="url(#rHalo)"/>'
    for a,x in ((-18,102),(16,136),(-6,114),(8,126)): s+='<rect x="%d" y="55" width="26" height="6" rx="3" fill="url(#gWood)" transform="rotate(%d %d 58)"/>'%(x-13,a,x)
    s+=drop(106,58,1.5)+drop(120,56,2.0)+drop(134,58,1.6)+drop(113,57,1.2)+drop(128,57,1.1)
    # body
    s+='<rect x="68" y="64" width="104" height="58" fill="url(#gBrassH)" filter="url(#fShadow)"/>'
    s+='<rect x="68" y="64" width="104" height="58" fill="url(#pGrain)" opacity=".25"/>'
    s+='<rect x="62" y="60" width="116" height="9" rx="2" fill="url(#gBrassV)" stroke="#4a2509" stroke-width="1"/>'
    # horns
    for x,d in ((62,-1),(178,1)):
        s+='<path d="M%d 60 q%d -4 %d -14 q%d 8 %d 14 z" fill="url(#gBrassV)" stroke="#4a2509" stroke-width=".8"/>'%(x,d*1,d*2,d*-1,d*-3 if False else d*-4)
    # lattice grating
    s+='<g stroke="#2a1306" stroke-width="1.2" opacity=".85">'
    for i in range(0,9): s+='<line x1="%d" y1="72" x2="%d" y2="118" />'%(76+i*11,76+i*11)
    for j in range(0,5): s+='<line x1="72" y1="%d" x2="168" y2="%d"/>'%(76+j*10,76+j*10)
    s+='</g><rect x="72" y="72" width="96" height="46" fill="none" stroke="#f1b77c" stroke-opacity=".6" stroke-width="1"/>'
    # rings and staves
    for x in (60,180): s+='<circle cx="%d" cy="96" r="5.5" fill="none" stroke="url(#gGold)" stroke-width="2.4"/>'%x
    s+='<rect x="24" y="93" width="192" height="6" rx="3" fill="url(#gWoodH)" stroke="#3b210c" stroke-width=".8"/><rect x="24" y="93" width="192" height="6" rx="3" fill="url(#pGrain)"/>'
    s+='<rect x="64" y="121" width="112" height="4" fill="#3a1c06"/>'
    return wrap(s,label='Brazen altar: horned bronze altar with lattice grating, carrying staves through rings, burning wood and rising smoke',cap='5 \u00d7 5 \u00d7 3 cubits \u00b7 shittim wood overlaid with brass')

def offerings():
    s=ground(112)
    items=[(26,'Burnt'),(72,'Meal'),(120,'Peace'),(168,'Sin'),(214,'Trespass')]
    # burnt: flame on altar block
    s+='<rect x="12" y="74" width="28" height="22" fill="url(#gBrassH)" filter="url(#fShadow)"/>'+drop(26,72,1.8)
    # meal: sheaf + oil flask
    s+='<g stroke="#e6c35a" stroke-width="1.6" stroke-linecap="round">'+''.join('<path d="M%d 96 L%d %d"/>'%(72,60+k*6,50+abs(k-2)*3) for k in range(5))+'</g>'
    s+=''.join('<ellipse cx="%d" cy="%d" rx="1.7" ry="3.6" fill="#f0d070" transform="rotate(%d %d %d)"/>'%(60+k*6,52+abs(k-2)*3,(k-2)*14,60+k*6,52+abs(k-2)*3) for k in range(5))
    s+='<path d="M64 90 h16" stroke="#8b5a2b" stroke-width="2"/><path d="M82 84 q6 -6 12 0 v10 q-6 4 -12 0z" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width=".8"/>'
    # peace: two loaves on a board
    s+='<rect x="102" y="88" width="36" height="5" rx="2" fill="url(#gWood)"/><ellipse cx="112" cy="82" rx="11" ry="7" fill="#d9a65a"/><ellipse cx="128" cy="82" rx="11" ry="7" fill="#c9923f"/><path d="M104 80 q8 -4 16 0 M120 80 q8 -4 16 0" stroke="#8a5a1c" stroke-width=".9" fill="none"/>'
    # sin: horn with blood
    s+='<path d="M158 96 q-4 -26 18 -34 q-8 14 -2 34 z" fill="url(#gBrassV)" stroke="#4a2509" stroke-width=".8"/><path d="M168 62 q3 10 -1 18" stroke="#b3261a" stroke-width="2.4" fill="none"/><circle cx="167" cy="84" r="2" fill="#b3261a"/>'
    # trespass: lamb
    s+='<ellipse cx="212" cy="84" rx="13" ry="8" fill="#f1ead5"/><circle cx="224" cy="78" r="5" fill="#e7dfc4"/><rect x="204" y="88" width="2.6" height="9" fill="#d5cdb0"/><rect x="214" y="88" width="2.6" height="9" fill="#d5cdb0"/>'
    for x,l in items: s+='<text x="%d" y="112" text-anchor="middle" font-size="8.5" fill="#e8c547" font-family="Arial" letter-spacing=".6">%s</text>'%(x if x!=214 else 212,l.upper())
    return wrap(s,label='The five offerings at the brazen altar: burnt, meal, peace, sin and trespass',cap='Leviticus 1\u20137')

def laver():
    s=ground(128,120,70)
    s+='<ellipse cx="120" cy="120" rx="46" ry="9" fill="url(#gBrassH)" stroke="#4a2509" stroke-width="1"/>'
    s+='<path d="M104 118 Q106 96 110 76 L130 76 Q134 96 136 118 z" fill="url(#gBrassH)" stroke="#4a2509" stroke-width="1"/>'
    s+='<ellipse cx="120" cy="96" rx="14" ry="3.4" fill="url(#gBrass)"/>'
    s+='<path d="M68 56 Q68 84 120 88 Q172 84 172 56 z" fill="url(#gBrassH)" stroke="#4a2509" stroke-width="1.5" filter="url(#fShadow)"/>'
    s+='<path d="M80 66 Q120 80 160 66" fill="none" stroke="#ffd5a3" stroke-opacity=".6" stroke-width="2"/>'
    s+='<ellipse cx="120" cy="56" rx="52" ry="12" fill="url(#gBrassV)" stroke="#4a2509" stroke-width="1.6"/>'
    s+='<ellipse cx="120" cy="56" rx="45" ry="9" fill="url(#gWater)"/>'
    s+='<path d="M92 54 q10 -3 20 0 M120 58 q12 -3 26 0 M100 59 q8 -2 14 0" stroke="#fff" stroke-opacity=".75" stroke-width="1.1" fill="none"/><ellipse cx="104" cy="54" rx="12" ry="2.2" fill="#fff" opacity=".45"/>'
    s+='<ellipse cx="120" cy="60" rx="30" ry="3" fill="#cfeeff" opacity=".18"/>'
    return wrap(s,label='Brazen laver: a burnished bronze basin on a pedestal, filled with water that reflects the light',cap='made of brass \u00b7 between the altar and the tent')

def boards():
    s=''
    layers=[('badgers\u2019 skins','#4f5b52',None),('rams\u2019 skins dyed red','url(#gScarlet)','url(#pFelt)'),('goats\u2019 hair','#3a3a40','url(#pHair)'),('fine linen with cherubim','url(#gBlue)','url(#pWeave)')]
    for i,(t,c,p) in enumerate(layers):
        y=14+i*20;x=10+i*3
        s+='<path d="M%d %d h100 l-6 16 h-100 z" fill="%s" stroke="#0b1628" stroke-width="1" filter="url(#fShadow)"/>'%(x+6,y,c)
        if p: s+='<path d="M%d %d h100 l-6 16 h-100 z" fill="%s"/>'%(x+6,y,p)
        s+='<text x="%d" y="%d" font-size="7.6" fill="#fff" font-family="Arial" opacity=".95">%s</text>'%(x+10,y+11,t)
    s+='<path d="M18 40 q6 -6 12 0 M24 38 l-2 -5 M28 38 l2 -5" stroke="#e8c547" stroke-width="1.2" fill="none" opacity=".0"/>'
    s+='<text x="64" y="104" text-anchor="middle" font-size="8" fill="#c4cad4" font-family="Arial">four coverings, peeled back</text>'
    # boards below, gold, in silver sockets, with bars
    bx=132
    for i in range(4):
        x=bx+i*24
        s+='<rect x="%d" y="22" width="20" height="82" fill="url(#gGoldH)" filter="url(#fShadow)"/><rect x="%d" y="22" width="20" height="82" fill="url(#pGrain)" opacity=".3"/>'%(x,x)
        s+='<rect x="%d" y="104" width="22" height="9" rx="1.5" fill="url(#gSilverH)" stroke="#586072" stroke-width=".7"/><rect x="%d" y="110" width="22" height="3" fill="#586072"/>'%(x-1,x-1)
        s+='<path d="M%d 22 h20" stroke="#fff3b0" stroke-width="1"/>'%x
    for y in (44,70):
        s+='<rect x="128" y="%d" width="100" height="5" rx="2.5" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width=".6"/>'%y
        for i in range(4): s+='<circle cx="%d" cy="%d" r="2.6" fill="none" stroke="#6b4d0a" stroke-width="1.2"/>'%(142+i*24,y+2.5)
    s+='<text x="180" y="126" text-anchor="middle" font-size="8" fill="#c4cad4" font-family="Arial">gold-clad boards in silver sockets</text>'
    return wrap(s,label='The four coverings peeled back to show the golden boards in silver sockets with bars',cap='')

def candlestick():
    s=ground(130,120,64)+'<circle cx="120" cy="56" r="62" fill="url(#rHalo)" opacity=".55"/>'
    # base
    s+='<path d="M92 126 q28 -10 56 0 v-5 q-28 -14 -56 0z" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width=".8"/><ellipse cx="120" cy="120" rx="14" ry="3.2" fill="url(#gGold)"/>'
    # shaft
    s+='<rect x="116.5" y="44" width="7" height="76" fill="url(#gGoldH)"/>'
    for y,r in ((100,6),(78,5.4),(58,5)): s+='<ellipse cx="120" cy="%d" rx="%.1f" ry="%.1f" fill="url(#gGold)" stroke="#6b4d0a" stroke-width=".7"/>'%(y,r+1,r)
    # branches: three on each side, semicircular
    for k,(r,yb) in enumerate(((20,98),(36,84),(52,70))):
        for sgn in (-1,1):
            x2=120+sgn*r
            s+='<path d="M120 %d C%d %d %d %d %d %d" fill="none" stroke="url(#gGold)" stroke-width="5" stroke-linecap="round"/>'%(yb,120+sgn*(r*.7),yb+6,x2,yb-6,x2,42)
            s+='<path d="M120 %d C%d %d %d %d %d %d" fill="none" stroke="#fff3b0" stroke-opacity=".5" stroke-width="1.2"/>'%(yb,120+sgn*(r*.7),yb+6,x2,yb-6,x2,42)
            # knop on arm
            s+='<circle cx="%d" cy="%d" r="3.4" fill="url(#gGold)" stroke="#6b4d0a" stroke-width=".6"/>'%(120+sgn*r*.93,yb-12)
    for x in (68,84,100,120,140,156,172):
        # cup shaped like almond blossom
        s+='<path d="M%d 44 q-6 -2 -6 -8 h12 q0 6 -6 8z" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width=".7"/>'%x
        s+='<ellipse cx="%d" cy="46" rx="3.6" ry="1.8" fill="#fff3b0" opacity=".7"/>'%x
        s+='<g fill="#fff6d6" stroke="#b98f1c" stroke-width=".4">'+''.join('<ellipse cx="%d" cy="%d" rx="1.4" ry="2.6" transform="rotate(%d %d %d)"/>'%(x+dx,35,a,x+dx,35) for dx,a in ((-4,-35),(4,35))) +'</g>'
        s+=drop(x,35,1.15)
    s+='<circle cx="120" cy="40" r="3" fill="url(#gGold)"/>'
    return wrap(s,label='Golden candlestick: a seven-branched lampstand of beaten gold with knops, almond blossoms and seven burning lamps',cap='one talent of pure gold \u00b7 seven lamps')

def table():
    s=ground(128,120,86)
    # legs, carved
    for x in (60,172):
        s+='<rect x="%d" y="76" width="9" height="46" fill="url(#gGoldH)"/>'%x
        for y,r in ((84,6),(98,5.2),(110,6)): s+='<ellipse cx="%.1f" cy="%d" rx="%.1f" ry="3" fill="url(#gGold)" stroke="#6b4d0a" stroke-width=".6"/>'%(x+4.5,y,r)
        s+='<rect x="%d" y="119" width="13" height="5" rx="1.5" fill="url(#gGoldV)"/>'%(x-2)
    # border / handbreadth, top, crown
    s+='<rect x="46" y="68" width="148" height="10" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width="1" filter="url(#fShadow)"/>'
    s+='<path d="M46 68 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 6 0" fill="url(#gGold)" stroke="#6b4d0a" stroke-width=".6"/>'
    s+='<rect x="46" y="74" width="148" height="3" fill="#fff3b0" opacity=".55"/>'
    # rings and staves
    for x in (50,190): s+='<circle cx="%d" cy="88" r="4" fill="none" stroke="url(#gGold)" stroke-width="2"/>'%x
    s+='<rect x="30" y="86" width="180" height="4" rx="2" fill="url(#gWoodH)" opacity=".0"/>'
    # loaves: two stacks of six
    for sx in (74,134):
        for r in range(6):
            y=60-r*8
            s+='<rect x="%d" y="%d" width="32" height="7.4" rx="1.8" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width=".6" opacity=".0"/>'%(sx,y)
            s+='<rect x="%d" y="%d" width="32" height="7.4" rx="2" fill="#d9a65a" stroke="#8a5a1c" stroke-width=".7"/><path d="M%d %.1f h32" stroke="#f3d28f" stroke-width="1" opacity=".7"/>'%(sx,y,sx,y+1.8)
    # frankincense bowls
    for x in (110,130):
        pass
    s+='<path d="M104 66 q8 6 16 0 z" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width=".6"/><ellipse cx="112" cy="64" rx="5" ry="2" fill="#fff6d6"/><path d="M120 66 q8 6 16 0 z" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width=".6" transform="translate(-2 0)"/><ellipse cx="126" cy="64" rx="5" ry="2" fill="#fff6d6"/>'
    return wrap(s,label='Table of shewbread: a gold-crowned table with carved legs, two stacks of six loaves and two bowls of frankincense',cap='2 \u00d7 1 \u00d7 1.5 cubits \u00b7 twelve loaves \u00b7 frankincense')

def incense():
    s=ground(128,120,56)+'<circle cx="120" cy="60" r="46" fill="url(#rHalo)" opacity=".4"/>'
    s+='<g fill="none" stroke="#e1e6f0" stroke-linecap="round" filter="url(#fSoft)"><path d="M116 52 q-14 -12 0 -22 q12 -8 -2 -20" stroke-width="5" opacity=".5"/><path d="M126 52 q12 -10 0 -20 q-10 -8 3 -18" stroke-width="4" opacity=".4"/></g>'
    s+='<rect x="88" y="60" width="64" height="62" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width="1" filter="url(#fShadow)"/><rect x="88" y="60" width="64" height="62" fill="url(#pGrain)" opacity=".15"/>'
    s+='<rect x="84" y="56" width="72" height="8" rx="1.5" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width=".8"/>'
    for x,d in ((84,-1),(156,1)): s+='<path d="M%d 56 q0 -10 %d -14 q2 8 %d 14z" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width=".7"/>'%(x,d*2,d*2)
    s+='<rect x="92" y="68" width="56" height="3" fill="#fff3b0" opacity=".7"/><rect x="92" y="108" width="56" height="3" fill="#6b4d0a" opacity=".6"/>'
    s+='<ellipse cx="120" cy="56" rx="26" ry="4" fill="url(#rCoal)"/>'
    for x in (80,160): s+='<circle cx="%d" cy="92" r="4.5" fill="none" stroke="url(#gGold)" stroke-width="2"/>'%x
    s+='<rect x="52" y="90" width="136" height="4" rx="2" fill="url(#gGoldH)" opacity=".95"/>'
    return wrap(s,label='Golden altar of incense: a gold-overlaid altar with four horns and a crown, fragrant smoke rising',cap='1 \u00d7 1 \u00d7 2 cubits \u00b7 sweet incense morning and evening')

def vail():
    s=ground(128,120,90)
    cols=[('gBlue',34),('gPurple',58),('gScarlet',82),('gLinen',106)]
    s+='<rect x="52" y="22" width="136" height="100" fill="url(#gLinen)"/>'
    for i,(c,y) in enumerate(cols): s+='<rect x="52" y="%d" width="136" height="25" fill="url(#%s)"/>'%(22+i*25,c)
    s+='<rect x="52" y="22" width="136" height="100" fill="url(#pWeave)"/>'+folds(52,22,136,100,34,.22)
    # cherubim embroidery
    for x in (86,154):
        s+='<g transform="translate(%d 70)" fill="none" stroke="#f6dc7a" stroke-width="1.5" stroke-linecap="round"><circle cx="0" cy="-12" r="4" fill="#f6dc7a"/><path d="M-3 -8 q-18 -4 -20 14 M3 -8 q18 -4 20 14 M-2 -6 q-12 2 -13 14 M2 -6 q12 2 13 14"/><path d="M0 -6 v20"/></g>'%x
    s+='<rect x="48" y="18" width="144" height="6" rx="2" fill="url(#gGoldH)"/>'
    for x in range(60,190,18): s+='<circle cx="%d" cy="21" r="2" fill="#fff3b0"/>'%x
    for x in (54,98,142,186): s+=pillar(x,20,124,6,False,'gGoldH')
    for x in (54,98,142,186): s+='<rect x="%d" y="122" width="10" height="6" rx="1.5" fill="url(#gSilverH)" stroke="#586072" stroke-width=".6"/>'%(x-5)
    return wrap(s,label='The vail: a curtain of blue, purple, scarlet and fine twined linen with cherubim, hung on gold pillars in silver sockets',cap='gold-clad pillars \u00b7 sockets of silver')

def mhp():
    s=ground(128,120,70)
    s+='<path d="M50 40 L120 18 L190 40 L190 118 L120 136 L50 118z" fill="#3a2f12" stroke="#b98f1c" stroke-width="1.5"/>'
    s+='<path d="M50 40 L120 62 L190 40" fill="none" stroke="#e8c547" stroke-width="1.2" stroke-opacity=".7"/><path d="M120 62 V136" stroke="#e8c547" stroke-width="1.2" stroke-opacity=".7"/>'
    s+='<path d="M50 40 L120 62 L120 136 L50 118z" fill="url(#gGoldH)" opacity=".5"/><path d="M190 40 L120 62 L120 136 L190 118z" fill="url(#gGoldH)" opacity=".28"/>'
    s+='<circle cx="120" cy="76" r="40" fill="url(#rHalo)"/>'
    s+='<rect x="104" y="86" width="32" height="20" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width=".8"/><rect x="101" y="82" width="38" height="5" fill="url(#gGoldV)"/>'
    s+='<text x="120" y="144" text-anchor="middle" font-size="8.5" fill="#c4cad4" font-family="Arial">10 \u00d7 10 \u00d7 10 cubits \u00b7 a perfect cube</text>'
    return wrap(s,label='The most holy place: a golden cube lit by glory above the ark',cap='')

def holy():
    s=ground(126)
    s+='<path d="M24 36 L216 36 L216 118 L24 118z" fill="#2a2210"/><rect x="24" y="36" width="192" height="82" fill="url(#gGoldH)" opacity=".35"/><rect x="24" y="36" width="192" height="82" fill="url(#pGrain)" opacity=".2"/>'
    s+='<rect x="24" y="30" width="192" height="8" fill="url(#gBlue)"/><rect x="24" y="30" width="192" height="8" fill="url(#pWeave)"/>'
    # candlestick (left), table (right), incense (centre)
    s+='<circle cx="62" cy="76" r="34" fill="url(#rHalo)" opacity=".6"/>'
    s+='<rect x="60" y="74" width="4" height="40" fill="url(#gGoldH)"/><path d="M62 96 q-16 -2 -18 -20 M62 96 q16 -2 18 -20 M62 90 q-9 -2 -10 -14 M62 90 q9 -2 10 -14" fill="none" stroke="url(#gGold)" stroke-width="2.4"/>'+''.join(drop(x,72,.8) for x in (44,52,62,72,80))
    s+='<rect x="106" y="80" width="28" height="34" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width=".7"/><ellipse cx="120" cy="80" rx="14" ry="3" fill="url(#rCoal)"/>'
    s+='<rect x="158" y="86" width="42" height="6" fill="url(#gGoldV)"/><rect x="162" y="92" width="4" height="22" fill="url(#gGoldH)"/><rect x="192" y="92" width="4" height="22" fill="url(#gGoldH)"/>'+''.join('<rect x="%d" y="%d" width="14" height="5" rx="1.5" fill="#d9a65a" stroke="#8a5a1c" stroke-width=".5"/>'%(sx,y) for sx in (162,180) for y in (62,68,74,80))
    # vail at the end
    for i,c in enumerate(('gBlue','gPurple','gScarlet','gLinen')): s+='<rect x="%d" y="38" width="6" height="80" fill="url(#%s)" opacity=".95"/>'%(208-0,c) if False else ''
    return wrap(s,label='The holy place: the candlestick on the south, the table of shewbread on the north and the altar of incense before the vail',cap='20 \u00d7 10 \u00d7 10 cubits \u00b7 lit by the lampstand')

def tent():
    s=ground(124,120,100)
    s+='<path d="M30 64 L120 28 L210 64 L210 112 L30 112z" fill="url(#gBrassH)" opacity=".0"/>'
    # layered roof, front gable shows badgers' skins
    s+='<path d="M28 66 L120 26 L212 66 L206 72 L120 36 L34 72z" fill="#4f5b52" filter="url(#fShadow)"/>'
    s+='<path d="M34 72 L120 36 L206 72 L206 78 L120 44 L34 78z" fill="url(#gScarlet)"/><path d="M34 78 L120 44 L206 78 L206 82 L120 50 L34 82z" fill="#3a3a40"/><path d="M34 82 L120 50 L206 82 L206 86 L120 56 L34 86z" fill="url(#gBlue)"/>'
    s+='<rect x="34" y="86" width="172" height="28" fill="url(#gGoldH)"/><rect x="34" y="86" width="172" height="28" fill="url(#pGrain)" opacity=".25"/>'
    for i in range(0,9): s+='<rect x="%d" y="86" width="2" height="28" fill="#6b4d0a" opacity=".6"/>'%(34+i*21.5)
    s+='<rect x="34" y="112" width="172" height="5" fill="url(#gSilverH)"/>'
    for x in (30,66,102,138,174,208): s+='<path d="M%d 114 L%d 124" stroke="#9aa5b8" stroke-width="1.4"/>'%(x,x-6)
    s+='<circle cx="120" cy="18" r="26" fill="url(#rHalo)" opacity=".8"/><ellipse cx="120" cy="22" rx="30" ry="9" fill="url(#rCloud)" opacity=".9"/>'
    return wrap(s,label='The tabernacle tent: layered coverings of linen, goats\u2019 hair, rams\u2019 skins and badgers\u2019 skins over golden boards, with the cloud of glory above',cap='30 \u00d7 10 cubits \u00b7 four coverings over gold-clad boards')

def cloud():
    s='<circle cx="120" cy="64" r="64" fill="url(#rHalo)" opacity=".6"/>'
    for a in range(0,360,30):
        s+='<path d="M120 64 L%.1f %.1f" stroke="#ffe08a" stroke-opacity=".35" stroke-width="2.4"/>'%(120+90*__import__('math').cos(__import__('math').radians(a)),64+90*__import__('math').sin(__import__('math').radians(a)))
    s+='<g filter="url(#fGlow)">'
    for cx,cy,r in ((88,52,22),(114,40,26),(146,50,24),(126,62,24),(100,66,20),(158,66,16)): s+='<circle cx="%d" cy="%d" r="%d" fill="url(#rCloud)"/>'%(cx,cy,r)
    s+='</g><path d="M120 128 C100 112 112 100 120 82 C128 100 140 112 120 128z" fill="url(#rFire)" filter="url(#fGlow)"/><path d="M120 122 C110 112 116 104 120 94 C124 104 130 112 120 122z" fill="#fff0b0"/>'
    s+='<rect x="70" y="124" width="100" height="6" rx="3" fill="url(#gGoldH)"/>'
    return wrap(s,label='The Shekinah cloud and pillar of fire over the tabernacle',cap='cloud by day \u00b7 fire by night')

def ark(contents=False):
    s=ground(128,120,82)
    s+='<circle cx="120" cy="52" r="62" fill="url(#rHalo)"/>'
    # staves + rings
    s+='<rect x="30" y="102" width="180" height="5" rx="2.5" fill="url(#gWoodH)" stroke="#3b210c" stroke-width=".7"/>'
    for x in (66,174): s+='<circle cx="%d" cy="104" r="4.4" fill="none" stroke="url(#gGold)" stroke-width="2.2"/>'%x
    # chest
    s+='<rect x="62" y="78" width="116" height="46" rx="2" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width="1.2" filter="url(#fShadow)"/>'
    s+='<rect x="62" y="78" width="116" height="46" fill="url(#pGrain)" opacity=".16"/><rect x="58" y="74" width="124" height="7" rx="2" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width=".8"/>'
    s+='<path d="M62 118 h116 M62 84 h116" stroke="#fff3b0" stroke-opacity=".6"/>'
    for x in range(72,178,12): s+='<circle cx="%d" cy="120" r="1.5" fill="#6b4d0a"/>'%x
    if contents:
        s+='<rect x="76" y="90" width="88" height="30" fill="#2b1f07" opacity=".9"/>'
        s+='<g><rect x="80" y="94" width="14" height="19" rx="6" fill="url(#gStone)" stroke="#6c7587" stroke-width=".7"/><rect x="95" y="96" width="14" height="19" rx="6" fill="url(#gStone)" stroke="#6c7587" stroke-width=".7"/><path d="M84 100 h6 M84 104 h6 M99 102 h6 M99 106 h6" stroke="#5a6070" stroke-width=".9"/></g>'
        s+='<path d="M118 104 q-2 -4 6 -4 h10 q8 0 6 4 q-1 12 -11 12 q-10 0 -11 -12z" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width=".7"/><ellipse cx="129" cy="100" rx="9" ry="2.2" fill="#f1e0a0"/>'
        s+='<path d="M146 118 L156 92" stroke="url(#gWoodH)" stroke-width="3" stroke-linecap="round"/><g fill="#ffd6e6" stroke="#c97a9d" stroke-width=".5"><circle cx="157" cy="90" r="2.4"/><circle cx="153" cy="94" r="2"/><circle cx="159" cy="95" r="1.8"/></g>'
        s+='<text x="120" y="144" text-anchor="middle" font-size="8.5" fill="#c4cad4" font-family="Arial">tables \u00b7 pot of manna \u00b7 Aaron\u2019s rod</text>'
        return wrap(s,label='The ark of the covenant cut away to show the tables of the law, the golden pot of manna and Aaron\u2019s budded rod',cap='')
    # mercy seat lid
    s+='<rect x="58" y="66" width="124" height="9" rx="2" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width="1"/><rect x="62" y="68" width="116" height="2" fill="#fff6d6" opacity=".8"/>'
    # glowing light between cherubim
    s+='<ellipse cx="120" cy="54" rx="22" ry="22" fill="url(#rSky)" filter="url(#fGlow)"/>'
    # cherubim kneeling, wings overlapping above
    for sx,fx in ((84,1),(156,-1)):
        s+='<g transform="translate(%d 66) scale(%d 1)">'%(sx,fx)
        s+='<path d="M0 0 C-6 -14 -4 -26 4 -34 L10 -34 C14 -26 14 -12 12 0z" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width=".9"/>'
        s+='<circle cx="9" cy="-40" r="6" fill="url(#gGold)" stroke="#6b4d0a" stroke-width=".8"/><path d="M11 -41 q3 1 3 4" stroke="#6b4d0a" stroke-width=".8" fill="none"/>'
        s+='<path d="M4 -30 C16 -60 52 -66 72 -52 C60 -52 48 -46 44 -36 C42 -44 34 -48 28 -44 C28 -38 22 -34 16 -34z" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width=".9"/>'
        s+='<path d="M20 -42 C34 -54 50 -56 62 -52 M18 -38 C30 -46 42 -48 52 -46" stroke="#fff3b0" stroke-opacity=".7" stroke-width=".9" fill="none"/>'
        s+='<path d="M-2 0 C4 6 10 6 16 0" fill="url(#gGold)" stroke="#6b4d0a" stroke-width=".6"/></g>'
    return wrap(s,label='The mercy seat: a golden lid with two kneeling cherubim whose outstretched wings overlap above a glowing light',cap='2.5 \u00d7 1.5 cubits \u00b7 pure gold')

# ------------------------------------------------------------ high priest
def figure_body(hl=None,linen=False):
    hl=hl or set()
    def g(name,inner):
        if not hl: return '<g>%s</g>'%inner
        return '<g%s>%s</g>'%(' filter="url(#fGlow)"' if name in hl else ' opacity=".38"',inner)
    s='<ellipse cx="100" cy="252" rx="64" ry="6" fill="#000" opacity=".4" filter="url(#fSoft)"/>'
    skin='<linearGradient id="gSkin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e9c9a3"/><stop offset="1" stop-color="#b98a60"/></linearGradient>'
    if linen:
        # day of atonement: plain white linen, linen mitre, no gold
        s+='<path d="M64 62 Q100 54 136 62 L148 214 L52 214z" fill="url(#gLinen)" stroke="#b8ae8c" stroke-width="1.2"/><path d="M64 62 Q100 54 136 62 L148 214 L52 214z" fill="url(#pWeave)"/>'+folds(54,70,92,140,16,.12)
        s+='<path d="M70 110 H130" stroke="#b8ae8c" stroke-width="5" stroke-linecap="round"/><path d="M52 214 h96 v22 h-96z" fill="url(#gLinen)" stroke="#b8ae8c"/>'
        s+='<ellipse cx="100" cy="46" rx="21" ry="24" fill="#d9b38c"/>'
        s+='<path d="M76 40 Q78 14 100 12 Q122 14 124 40 Q112 32 100 33 Q88 32 76 40z" fill="url(#gLinen)" stroke="#b8ae8c" stroke-width="1.2"/><path d="M78 36 Q100 26 122 36" fill="none" stroke="#b8ae8c" stroke-width="1"/>'
        s+='<path d="M52 92 q-12 40 -6 74 M148 92 q12 40 6 74" stroke="#b8ae8c" stroke-width="1" fill="none"/>'
        return s
    # robe of the ephod (blue) with hem
    s+=g('robe','<path d="M58 78 Q100 68 142 78 L156 212 L44 212z" fill="url(#gBlue)" stroke="#1f3f94" stroke-width="1.2"/><path d="M58 78 Q100 68 142 78 L156 212 L44 212z" fill="url(#pWeave)"/>'+folds(46,86,108,124,20,.14)
      +'<path d="M44 212 Q100 220 156 212 L156 206 Q100 214 44 206z" fill="#1f3f94"/>'
      +''.join(('<g transform="translate(%d 207)"><circle r="4.6" fill="url(#rOnyx)" opacity="0"/><path d="M0 -2 q-5 0 -5 5 q0 6 5 6 q5 0 5 -6 q0 -5 -5 -5z" fill="url(#gScarlet)" stroke="#7c1a12" stroke-width=".6"/><path d="M-2 -2 l2 -3 l2 3" fill="#2f7a3a"/></g>' if i%2==0 else '<g transform="translate(%d 209)"><circle r="4.4" fill="url(#gGold)" stroke="#6b4d0a" stroke-width=".7"/><circle cx="-1.2" cy="-1.2" r="1.2" fill="#fff3b0"/><rect x="-1" y="3" width="2" height="2.6" fill="#6b4d0a"/></g>')%(50+i*9.6) for i in range(12)))
    # linen coat below
    s+=g('coat','<path d="M48 212 H152 V244 H48z" fill="url(#gLinen)" stroke="#b8ae8c" stroke-width="1"/><path d="M48 212 H152 V244 H48z" fill="url(#pWeave)"/>'+''.join('<path d="M%d 214 l5 5 l-5 5 l-5 -5z" fill="none" stroke="#c9b98a" stroke-width=".6"/>'%(58+i*12) for i in range(8))+folds(48,214,104,30,14,.1))
    # arms
    s+='<path d="M60 84 q-22 30 -14 74 l12 -2 q-4 -36 10 -62z" fill="url(#gLinen)" stroke="#b8ae8c" stroke-width=".9"/><path d="M140 84 q22 30 14 74 l-12 -2 q4 -36 -10 -62z" fill="url(#gLinen)" stroke="#b8ae8c" stroke-width=".9"/>'
    s+='<circle cx="52" cy="160" r="6" fill="#d9b38c"/><circle cx="148" cy="160" r="6" fill="#d9b38c"/>'
    # ephod (gold, blue, purple, scarlet, linen), bands
    s+=g('ephod','<path d="M62 80 Q100 70 138 80 L134 150 Q100 158 66 150z" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width="1"/>'
      +'<path d="M62 80 Q100 70 138 80 L136 104 Q100 112 64 104z" fill="url(#gPurple)" opacity=".55"/><path d="M64 118 Q100 126 136 118 L135 132 Q100 140 65 132z" fill="url(#gScarlet)" opacity=".55"/><path d="M66 140 Q100 148 134 140 L134 150 Q100 158 66 150z" fill="url(#gBlue)" opacity=".7"/>'
      +'<path d="M62 80 Q100 70 138 80" fill="none" stroke="#fff3b0" stroke-width="1"/>'
      +'<g><rect x="60" y="66" width="22" height="14" rx="4" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width=".8"/><ellipse cx="71" cy="73" rx="7" ry="4.6" fill="url(#rOnyx)" stroke="#6b4d0a" stroke-width=".8"/><rect x="118" y="66" width="22" height="14" rx="4" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width=".8"/><ellipse cx="129" cy="73" rx="7" ry="4.6" fill="url(#rOnyx)" stroke="#6b4d0a" stroke-width=".8"/></g>')
    # girdle
    s+=g('girdle','<path d="M62 141 Q100 150 138 141 V157 Q100 166 62 157z" fill="url(#gPurple)" stroke="#4c1f69" stroke-width=".9"/><path d="M62 141 Q100 150 138 141 V147 Q100 156 62 147z" fill="url(#gScarlet)"/><path d="M62 150 Q100 159 138 150 V153 Q100 162 62 153z" fill="url(#gGold)"/><path d="M96 154 q-6 20 -2 42 h12 q4 -22 -2 -42z" fill="url(#gBlue)" stroke="#1f3f94" stroke-width=".7"/>')
    # breastplate: 12 gems in 4 rows, gold chains
    gems=['#c0392b','#e6a23c','#f1e24f','#2d8a4a','#3aa0c9','#3a56c9','#b9c7d9','#d9822b','#7b3fa0','#5fd0b0','#2b8a6a','#e7d6a0']
    bp='<rect x="78" y="84" width="44" height="46" rx="3" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width="1.1"/>'
    for r in range(4):
        for c in range(3):
            x=82+c*13;y=88+r*10.5
            bp+='<rect x="%.1f" y="%.1f" width="11" height="9" rx="2.2" fill="%s" stroke="#6b4d0a" stroke-width=".7"/><rect x="%.1f" y="%.1f" width="4" height="2.4" rx="1" fill="#fff" opacity=".6"/>'%(x,y,gems[r*3+c],x+1.4,y+1.2)
    bp+='<path d="M82 84 Q70 76 66 74 M118 84 Q130 76 134 74" fill="none" stroke="url(#gGold)" stroke-width="2.2"/><circle cx="82" cy="84" r="1.8" fill="#fff3b0"/><circle cx="118" cy="84" r="1.8" fill="#fff3b0"/>'
    s+=g('breast',bp)
    # head and mitre with plate
    s+='<rect x="92" y="50" width="16" height="14" fill="#c9a07a"/><ellipse cx="100" cy="46" rx="19" ry="22" fill="url(#gSkin)"/>'.replace('url(#gSkin)','#d9b38c')
    s+='<path d="M86 52 q14 20 28 0 q-2 20 -14 22 q-12 -2 -14 -22z" fill="#cfcabd" opacity=".85"/>'
    mit='<path d="M78 38 Q76 10 100 8 Q124 10 122 38 Q112 30 100 31 Q88 30 78 38z" fill="url(#gLinen)" stroke="#b8ae8c" stroke-width="1.1"/><path d="M78 38 Q76 10 100 8 Q124 10 122 38 Q112 30 100 31 Q88 30 78 38z" fill="url(#pWeave)"/>'
    mit+='<path d="M80 30 Q100 22 120 30 M79 24 Q100 15 121 24 M82 16 Q100 10 118 16" fill="none" stroke="#b8ae8c" stroke-width=".9"/>'
    mit+='<path d="M82 34 Q100 28 118 34" fill="none" stroke="url(#gBlue)" stroke-width="2.6"/><rect x="88" y="26" width="24" height="7" rx="1.5" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width=".7"/><text x="100" y="31.8" text-anchor="middle" font-size="3.4" font-weight="700" fill="#4a3606" font-family="Arial" letter-spacing=".15">HOLINESS TO THE LORD</text>'
    s+=g('mitre',mit)
    # censer hanging from the right hand
    cens='<path d="M148 164 L154 178" stroke="#c39a24" stroke-width="1.2"/><path d="M164 164 L158 178" stroke="#c39a24" stroke-width="1.2"/><path d="M148 164 Q156 158 164 164" fill="none" stroke="url(#gGold)" stroke-width="2"/>'
    cens+='<circle cx="156" cy="150" r="22" fill="url(#rHalo)" opacity=".0"/><path d="M142 178 q14 -10 28 0 q-2 12 -14 14 q-12 -2 -14 -14z" fill="url(#gGoldV)" stroke="#6b4d0a" stroke-width=".9"/><ellipse cx="156" cy="178" rx="14" ry="3.2" fill="url(#rCoal)"/>'
    cens+='<g fill="none" stroke="#e1e6f0" stroke-linecap="round" opacity=".7" filter="url(#fSoft)"><path d="M154 174 q-8 -10 0 -18 q8 -6 -2 -14" stroke-width="3.4"/><path d="M160 174 q8 -8 0 -16" stroke-width="2.6"/></g>'
    s+=g('censer',cens)
    return s

def figure(hl=None,linen=False,label='High priest'):
    return wrap(figure_body(hl,linen),vb='0 0 200 260',label=label).replace('<rect width="100%" height="100%" fill="url(#gBg)"/>','<rect width="100%" height="100%" fill="url(#gBg)"/>',1)

def censer():
    s=ground(128,120,50)+'<circle cx="120" cy="86" r="56" fill="url(#rHalo)" opacity=".5"/>'
    s+='<g fill="none" stroke="#e1e6f0" stroke-linecap="round" filter="url(#fSoft)"><path d="M116 74 q-16 -14 0 -26 q12 -9 -2 -24" stroke-width="6" opacity=".55"/><path d="M126 74 q14 -12 0 -24 q-10 -8 3 -20" stroke-width="5" opacity=".45"/></g>'
    s+='<path d="M120 8 V40" stroke="url(#gGold)" stroke-width="1.6"/><circle cx="120" cy="8" r="3" fill="url(#gGold)"/>'
    s+='<path d="M96 80 L120 40 L144 80" fill="none" stroke="url(#gGold)" stroke-width="1.6"/><path d="M104 80 L120 44 L136 80" fill="none" stroke="url(#gGold)" stroke-width=".9" opacity=".7"/>'
    s+='<path d="M86 84 q34 -16 68 0 q-4 26 -34 30 q-30 -4 -34 -30z" fill="url(#gGoldH)" stroke="#6b4d0a" stroke-width="1" filter="url(#fShadow)"/>'
    s+='<ellipse cx="120" cy="84" rx="34" ry="6" fill="url(#rCoal)"/><g fill="#ffd36a">'+''.join('<circle cx="%d" cy="%d" r="1.6"/>'%(104+i*7,83+(i%2)*1.4) for i in range(6))+'</g>'
    s+='<path d="M96 96 q24 8 48 0" stroke="#fff3b0" stroke-opacity=".6" fill="none"/><rect x="108" y="112" width="24" height="5" rx="2" fill="url(#gGoldV)"/>'
    return wrap(s,label='Golden censer of burning coals with sweet incense rising',cap='coals from the altar \u00b7 sweet incense')
