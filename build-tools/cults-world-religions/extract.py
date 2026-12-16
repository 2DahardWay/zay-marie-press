"""Builds data.json from raw.json (tables pulled from the publisher's PDF with pdfplumber) and applies the few wording repairs
for line-break artifacts and one typo in the source ('an localized'). Run from the repo root: python3 -I build-tools/cults-world-religions/extract.py"""
import json,re
D='build-tools/cults-world-religions/'
r=json.load(open(D+'raw.json'))
FIX=[('Arian/ subordinationist','Arian/subordinationist'),('jnana- yoga','jnana-yoga'),('dying- and-rising','dying-and-rising'),
     ('son/ representative','son/representative'),('an localized expansion','a localized expansion'),('( ','('),(' )',')'),
     ('Rightly Divided KJV)','Rightly Divided KJV)')]
def fx(s):
    for a,b in FIX: s=s.replace(a,b)
    return s
title,sub=r['baseline'][0][0],''
m=re.match(r'The Biblical Baseline: (Biblical Christianity \(Rightly Divided KJV\)) (.*)',title)
base={'name':m.group(1),'tag':m.group(2),'cells':[fx(x[1]) for x in r['baseline'][1:]]}
FAM={1:'c',2:'c',3:'c',4:'c',5:'c',6:'c',7:'c',18:'c',19:'c',9:'w',10:'w',11:'w',12:'w'}
groups=[]
for i,g in enumerate(r['groups'],1):
    groups.append({'n':i,'name':fx(g['name']),'org':fx(g['org']),'fam':FAM.get(i,'o'),'cells':[fx(c) for c in g['cells']]})
ex=json.load(open(D+'extra.json'))
for k,g in enumerate(ex,21): groups.append({'n':k,'name':g['name'],'org':g['org'],'fam':g['fam'],'cells':g['cells']})
dn=json.load(open(D+'den.json'))
for k,g in enumerate(dn,26): groups.append({'n':k,'name':g['name'],'org':g['org'],'fam':'d','cells':g['cells']})
# 2026-12-16: seven occult/esoteric groups appended as 36-42 (existing numbers, shared links and presets stay valid)
e2=json.load(open(D+'extra2.json'))
for k,g in enumerate(e2,36): groups.append({'n':k,'name':g['name'],'org':g['org'],'fam':g['fam'],'cells':g['cells']})
# 2026-12-16: enrichment of three existing entries (cell index: 0 founder, 1 writings, 6 after death, 7 practices)
ENR={
'Wicca & Neo-Paganism':{
 1:"No universal canon; individual or coven 'Book of Shadows' (Gerald Gardner), The Charge of the Goddess, The Spiral Dance by Starhawk (1979), A Witches' Bible by Janet and Stewart Farrar (1996), and modern Pagan handbooks.",
 6:"Beliefs vary: souls are said to reincarnate, or to rest and rejuvenate in the 'Summerland' (a peaceful spirit realm) before returning to earth to continue learning and experiencing life.",
 7:"Casting magic circles, ritual spells and herbalism, celebrating the 8 seasonal Sabbats (the Wheel of the Year: Vernal Equinox, Summer Solstice, Beltane and others) and 13 full-moon Esbats; practiced in covens or alone as a solitary."},
'Kabbalah Centre':{
 0:"Rooted in medieval Jewish mysticism (13th-century Zohar). The modern movement traces to Rav Yehuda Ashlag (1922, Jerusalem); the Kabbalah Centre was popularized globally by Philip S. Berg (Shraga Feivel Gruberger, 1927\u20132013) from 1969, with its headquarters in Los Angeles.",
 1:"The Zohar (Book of Splendor), Sefer Yetzirah (Book of Formation), commentaries by Yehuda Ashlag and Philip/Michael Berg, and Kabbalah for the Layman (1977), The Essential Zohar (2002) and The 72 Names of God (2003).",
 7:"Scanning Hebrew letters of the Zohar, wearing red string bracelets (bendel) against the 'Evil Eye,' meditating on the 72 Names of God, astrology, drinking 'Kabbalah Water,' and children's programs (Spirituality for Kids)."},
'Spiritualism':{
 0:"Began in 1848 at Hydesville, New York, with the reported spirit rappings of the Fox sisters, Margaret and Kate Fox; a related movement, Spiritism, was systematized in France by Allan Kardec (Hippolyte L\u00e9on Denizard Rivail). Organized in the following decades, with national associations formed from the 1890s. Decentralized, with local churches and camps.",
 1:"No single scripture. Authority rests on communications from spirits received through mediums, along with each association's Declaration of Principles and works such as the Spiritualist Manual (1911), The Aquarian Gospel of Jesus the Christ by Levi H. Dowling (1908) and Oahspe by John Ballou Newbrough (1882). The Bible is respected as a record of mediumship but not treated as final.",
 7:"S\u00e9ances, trance and platform mediumship, spirit guides, Ouija boards, crystal balls, psychic readings and spiritual healing; the National Spiritualist Association of Churches (sunflower emblem) and camp communities such as Lily Dale, New York, and Cassadaga, Florida. Scripture addresses consulting the dead (Deuteronomy 18:10\u201312; Isaiah 8:19)."}}
for g in groups:
    for i,t in ENR.get(g['name'],{}).items(): g['cells'][i]=t
assert len(base['cells'])==8 and all(len(g['cells'])==8 for g in groups) and len(groups)==42
json.dump({'baseline':base,'cats':r['cats'],'groups':groups},open(D+'data.json','w'),ensure_ascii=False,indent=1)
print('ok',base['tag'])
