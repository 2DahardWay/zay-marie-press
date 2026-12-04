import re,sys,subprocess
def norm(s):
    s=s.replace('“','"').replace('”','"').replace('‘',"'").replace('’',"'").replace(' ',' ')
    s=re.sub(r'\*+','',s); s=re.sub(r'^(#+|-|\d+\.)\s+','',s,flags=re.M)
    return re.sub(r'\s+','',s)
src,pdf=sys.argv[1:3]
S=norm(open(src).read())
T=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
# strip running header/footer and masthead
T=re.sub(r'BIBLE CHARACTER STUDY ·[^\n]*','',T); T=re.sub(r'ZAY-MARIE PRESS FREE RESOURCES • \d+','',T)
T=T.replace('BIBLE CHARACTER STUDIES','',1).replace('A Zay-Marie Press free resource','',1)
T=T.replace('\f','')
P=norm(T)
# source tokens present in pdf?
import difflib
sm=difflib.SequenceMatcher(None,S,P,autojunk=False)
miss=[(S[i1:i2]) for t,i1,i2,j1,j2 in sm.get_opcodes() if t in('delete','replace')]
extra=[(P[j1:j2]) for t,i1,i2,j1,j2 in sm.get_opcodes() if t in('insert','replace')]
print(src,'src',len(S),'pdf',len(P))
print('MISSING FROM PDF:',[m[:80] for m in miss][:8]);print('EXTRA IN PDF:',[e[:80] for e in extra][:8])
bad=re.findall(r'Framework|PAM\b|Program Assignment|Master Standard|firewall|\bRule \d|anchor|packet',P,re.I)
print('working-term hits:',bad)
