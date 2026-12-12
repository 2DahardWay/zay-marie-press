global.window={};global.document={querySelector:()=>null};
const fs=require('fs');
let s=fs.readFileSync('resource-library.js','utf8');
const a=s.indexOf('const resources = ['),b=s.indexOf('const rlPin');
const table=()=>'',principle=()=>'',refs=()=>'',book=()=>'',printPdf=()=>'';
var resources;eval(s.slice(a,b).replace('const resources =','resources='));
eval(fs.readFileSync('rl-finder-data.js','utf8'));eval(fs.readFileSync('rl-finder.js','utf8'));
const R=resources;let bad=0,tot=0;
function top(q){const m=window.RLFinder.rank(R,q);return Object.entries(m).sort((x,y)=>y[1]-x[1]).map(x=>+x[0])}
for(const id in window.RL_PHRASINGS)for(const p of window.RL_PHRASINGS[id]){tot++;const t=top(p);if(t.slice(0,3).indexOf(+id)<0){bad++;console.log('MISS',id,'|',p,'->',t.slice(0,4).join(','))}}
console.log('phrasings',tot,'miss',bad);
let cb=0;[...window.RL_CHIPS.a,...window.RL_CHIPS.p].forEach(c=>{const t=top(c[1]);if(t[0]!==c[2]){cb++;console.log('CHIP',c[0],'expected',c[2],'got',t.slice(0,3).join(','))}});console.log('chips bad',cb);
['map','baptism','Romans 16:25','Philippians 2','tongues','Jude','worksheet','millennium','who was Paul','tribulation','Philemon'].forEach(q=>console.log(q,'->',top(q).slice(0,4).join(',')));
