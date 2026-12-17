import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kjvlib as K
t=open('content.txt',encoding='utf-8').read().split('\n')
Q=re.compile(r'"([^"]+)"')
def pieces(q): return [p.strip(' ,.;:') for p in re.split(r'…|\.\.\.',q) if p.strip(' ,.;:')]
miss=[];rowbad=[];n=0
inkjv=False
for ln in t:
    if ln.startswith('::: table'): hdr=None; continue
    for m in Q.finditer(ln):
        for p in pieces(m.group(1)):
            n+=1
            if not K.in_corpus(p): miss.append(p)
    if ln.startswith('|'):
        cells=[c.strip() for c in ln.strip().strip('|').split('|')]
        if cells[0]=='Verse' or (len(cells)==3 and cells[1]=='KJV text'): inkjv=True; continue
        if cells[0] in ('Passage','Distinction','Point','Neighbour','List','Kind of evidence','Source'): inkjv=False; continue
        if inkjv and len(cells)==3:
            ref=cells[0]
            if not re.match(r'[A-Za-z0-9]+ ',ref) or re.match(r'^\d+:',ref): ref='Gen '+ref
            ref=ref.replace(', ',',')
            # normalise "Gen 30:5, 7" etc
            try:
                for p in pieces(cells[1]):
                    n+=1
                    if not K.in_ref(p,ref.replace(' ','',0)): rowbad.append((ref,p))
            except Exception as e: rowbad.append((ref,'ERR '+str(e)))
    elif ln.startswith(':::') or not ln.strip():
        pass
print(n,'checked;',len(miss),'quoted pieces not in KJV;',len(rowbad),'row mismatches')
for p in miss: print('  MISS',p)
for r,p in rowbad: print('  ROW',r,'::',p[:90])
