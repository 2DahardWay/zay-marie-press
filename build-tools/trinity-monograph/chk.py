import re,sys,html
sys.path.insert(0,'/tmp/trin')
import kjvlib,content_trin as c
def strip(s): return s.replace('*','')
quotes=[];tables=[]
def walk(x):
    if isinstance(x,str): quotes.extend(re.findall(r'“([^”]+)”',strip(x)))
    elif isinstance(x,(list,tuple)):
        for y in x: walk(y)
for el in c.C: walk(el[1:])
bad=[];seen=set()
for q in quotes:
    q0=re.sub(r'[,.;:?!]+$','',q.strip())
    parts=[p for p in re.split(r'\s*…\s*',q0) if p.strip()]
    if all(kjvlib.in_corpus(p) for p in parts): continue
    bad.append(q)
print(len(quotes),'quotes;',len(bad),'not in KJV corpus:')
for b in bad: print(' -',b)
# refs parse
import importlib
for el in c.C:
    if el[0]=='t':
        for a,_ in el[1]:
            try: kjvlib.text(a.replace('–','-'))
            except Exception as ex: print('REF',a,ex)
