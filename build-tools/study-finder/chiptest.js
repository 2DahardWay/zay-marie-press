// Chip self-test: every chip must return its own study first. Run from the repo root.
global.window={};global.document={addEventListener(){},getElementById(){return null},querySelector(){return null},querySelectorAll(){return []}};
require('../../study-finder-data.js');require('../../study-finder.js');
const rank=window.StudyFinderRank,C=window.STUDY_CHIPS,exp={};let bad=0;
require('fs').readFileSync(__dirname+'/chips.md','utf8').split('\n').forEach(l=>{if(!l||l[0]=='#')return;const p=l.replace(/^A: /,'').split(' | ');exp[p[0]]=+p[2]});
C.a.concat(C.p).forEach(c=>{const r=rank(c[1]).res.map(x=>+x.s.n);if(r[0]!==exp[c[0]]){bad++;console.log('NOT FIRST',c[0],'expected',exp[c[0]],'got',r.slice(0,3))}});
console.log(C.a.length+' anchors,',C.p.length,'rotating,',bad,'not first');
