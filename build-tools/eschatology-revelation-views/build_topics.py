import json,re,sys
R='/home/claude/zay-marie-press/assets/rv/'
out=[]
for n in range(1,23):
    s=open(R+'rv-%02d.js'%n,encoding='utf8').read()
    d=json.loads(s[s.index('=',s.index('window.RV[%d]'%n))+1:].rstrip().rstrip(';'))
    for g in d['groups']:
        out.append([n,'contains',g['title']+' ('+g['span']+')',g['title']+' '+g['summary']])
    for i,t in enumerate(d.get('differ',[])):
        m=re.match(r'(.*?) (?:is|are|was|were) (?:read|understood|taken|identified|interpreted)',t)
        sub=(m.group(1) if m else t[:70]).strip()
        sub=sub[0].upper()+sub[1:]
        out.append([n,'differ','How interpreters differ: '+sub,t[:300]])
# hand synonyms: query words -> extra text appended by chapter/title match
SYN={"666":"number of the beast mark","mark of the beast":"666 number of the beast","millennium":"thousand years reign binding of satan","rapture":"caught up harpazo come up hither","antichrist":"beast man of sin","armageddon":"battle great day of god almighty","tribulation":"great tribulation","new jerusalem":"holy city bride lamb's wife","two witnesses":"sackcloth prophecy","lake of fire":"second death","gog":"magog nations deceived","seven churches":"letters ephesus smyrna pergamos thyatira sardis philadelphia laodicea","vials":"bowls wrath","second coming":"return rider white horse faithful and true","woman":"clothed with the sun dragon child","dragon":"serpent satan","great white throne":"judgment dead books","babylon":"harlot mystery great city"}
open('/home/claude/zay-marie-press/assets/rv/topics.js','w',encoding='utf8').write('window.RVTOPICS='+json.dumps({'t':out,'s':SYN},ensure_ascii=False,separators=(',',':'))+';')
print(len(out))
