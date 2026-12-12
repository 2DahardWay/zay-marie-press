/* Digital Studies question finder. Matches a reader's question to studies using study-finder-data.js
   (built by build-tools/study-finder/gen.py; keep stem(), STOP and CANON in sync with gen.py). */
(function(){
var STOP={};"a an the and or but if of to in on at by for with from as is are was were be been being it its this that these those i you he she we they me my your his her our their them us what which who whom whose why how when where do does did done can could should would will shall may might must not no nor so than then there here into onto about over under again also just very more most some any all each every other such only own same too s t via per vs one two three study studies read reading text passage passages bible biblical scripture scriptures verse verses".split(/\s+/).forEach(function(w){STOP[w]=1});
var CANON={'jew':'israel','jewish':'israel','hebrew':'israel','israelit':'israel','israelite':'israel',  'proclaim':'preach','preach':'preach','teach':'preach','declar':'preach','announc':'preach','evangel':'preach',  'apostl':'apostle','gentil':'gentile','nation':'gentile','heathen':'gentile',  'synagogu':'synagogue','kingdom':'kingdom','reign':'kingdom',  'grace':'grace','save':'salvation','salvat':'salvation','sav':'salvation','rescu':'salvation',  'heal':'heal','sick':'heal','miracl':'sign','miracle':'sign','miraculous':'sign','sign':'sign','wonder':'sign',  'tongue':'tongue','languag':'tongue','baptis':'baptism','baptiz':'baptism','baptism':'baptism',  'rapture':'rapture','caught':'rapture','harpaz':'rapture','antichrist':'antichrist','beast':'antichrist',  'tribul':'tribulation','millenni':'millennium','thousand':'millennium',  'church':'church','assembl':'church','ecclesia':'church','bodi':'body','body':'body',  'law':'law','moses':'law','mosaic':'law','commandment':'law','sabbath':'sabbath','sunday':'sabbath',  'pray':'prayer','prayer':'prayer','suffer':'suffering','afflict':'suffering','persecut':'suffering',  'marri':'marriage','marriag':'marriage','wife':'marriage','husband':'marriage','single':'marriage','divorc':'marriage',  'die':'death','death':'death','dead':'death','hell':'hell','hade':'hell','gehenna':'hell','sheol':'hell'};
function stem(w){w=w.toLowerCase().replace(/\u2019/g,"'").replace(/'s$/,'').replace(/[^a-z0-9]/g,'');
if(w.length>4&&/ies$/.test(w))w=w.slice(0,-3)+'y';else if(w.length>5&&/sses$/.test(w))w=w.slice(0,-2);else if(w.length>5&&/ing$/.test(w))w=w.slice(0,-3);else if(w.length>4&&/ed$/.test(w))w=w.slice(0,-2);else if(w.length>4&&/es$/.test(w)&&!/ses$/.test(w))w=w.slice(0,-2);else if(w.length>3&&/s$/.test(w)&&!/ss$/.test(w))w=w.slice(0,-1);
if(w.length>4&&/ly$/.test(w))w=w.slice(0,-2);return CANON.hasOwnProperty(w)?CANON[w]:w}
function toks(t){var o=[];(t.match(/[A-Za-z0-9\u2019']+/g)||[]).forEach(function(w){var l=w.toLowerCase();if(STOP[l]||l.length<2)return;var s=stem(w);if(s&&!STOP[s])o.push(s)});return o}
var BOOKS="(?:[1-3] ?)?(?:Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|Samuel|Kings|Chronicles|Ezra|Nehemiah|Esther|Job|Psalms?|Proverbs|Ecclesiastes|Song of Solomon|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|Corinthians|Galatians|Ephesians|Philippians|Colossians|Thessalonians|Timothy|Titus|Philemon|Hebrews|James|Peter|Jude|Revelation)";
function qrefs(t){var o=[],re=new RegExp("\\b("+BOOKS+")\\s+(\\d{1,3})(?::\\d|\\b)","gi"),m;while((m=re.exec(t)))o.push(m[1].replace(/\s+/g,' ').replace(/^(\d) /,'$1 ').toLowerCase().replace(/^(\d)(?=[a-z])/,'$1 ')+' '+m[2]);return o}
var D=window.STUDY_FINDER;if(!D)return;
var EXPAND=[[['paul','israel'],['synagogue','commission','apostle']],[['paul','kingdom'],['synagogue','commission']],[['peter','paul'],['commission','apostle']],[['paul','gentile'],['commission','apostle']]];
var RAP=[3,7,8,29,49,74,6];var SIGN=[25,38,34,81,20];var END=[2,10,24,28,29,46,84];var POINT=[[['sign'],SIGN],[['heal'],SIGN],[['tongue'],SIGN],[['endure'],END],[['endureth'],END],[['endur'],END],[['endured'],END],[['persever'],END],[['perseverance'],END],[['fall','away'],RAP],[['apostasy'],RAP],[['depart'],RAP],[['departure'],RAP],[['rapture'],RAP],[['catch','away'],RAP],[['gather','together'],RAP],[['catch','up'],RAP],[['paul','israel'],[14,18,21,43]],[['paul','kingdom'],[14,18,21,43]],[['paul','synagogue'],[14,18,21,43]]];
function pointed(u,n){var b=0;POINT.forEach(function(p){if(p[0].every(function(t){return u.indexOf(t)>-1})&&p[1].indexOf(n)>-1)b=12});return b}
function expand(u){var add=[];EXPAND.forEach(function(e){if(e[0].every(function(t){return u.indexOf(t)>-1}))e[1].forEach(function(t){if(u.indexOf(t)<0&&add.indexOf(t)<0)add.push(t)})});return add}
function rank(q){var qt=toks(q),seen={},u=[];qt.forEach(function(t){if(!seen[t]){seen[t]=1;u.push(t)}});var qr=qrefs(q),known=[];u.forEach(function(t){if(D.idf[t]){known.push(t);return}if(t.length>=4){var c=Object.keys(D.idf).filter(function(k){return k.length>=4&&(k.indexOf(t)===0||t.indexOf(k)===0)}).slice(0,3);c.forEach(function(k){if(known.indexOf(k)<0)known.push(k)})}});
if(!known.length&&!qr.length)return{res:[],terms:[]};var extra=expand(u).filter(function(t){return D.idf[t]}),out=[];
D.studies.forEach(function(s){var sc=0,hit=[];known.forEach(function(t){var w=s.w[t];if(w){sc+=w*D.idf[t];hit.push(t)}});extra.forEach(function(t){var w=s.w[t];if(w)sc+=0.6*w*D.idf[t]});
qr.forEach(function(r){if(s.r.indexOf(r)>-1){sc+=25;hit.push(r)}});
var np=' '+q.toLowerCase().replace(/[\u2019']/g,'').replace(/-/g,' ').replace(/[^a-z0-9 ]/g,' ').replace(/\b(who|what|why|how|is|are|the|does|do|did|a|an|when|should|can|i|of|to|in|for|me)\b/g,' ').replace(/\s+/g,' ').trim()+' ';if(np.length>5&&s.p&&s.p.indexOf(np)>-1){sc+=40;hit.push('t')}
var pb=pointed(u,s.n);if(pb){sc+=pb;hit.push('p')}
if(hit.length>1)sc*=1+0.15*(hit.length-1);if(sc>0)out.push({s:s,sc:sc,hit:hit})});
out.sort(function(a,b){return b.sc-a.sc});return{res:out.slice(0,6),terms:known}}
window.StudyFinderRank=rank;
var root=document.getElementById('study-finder');if(!root)return;
var form=root.querySelector('form'),inp=root.querySelector('input'),box=root.querySelector('.sf-results');
function esc(t){return t.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function run(q){q=q.trim();if(!q){box.hidden=true;box.innerHTML='';return}var r=rank(q);box.hidden=false;
if(!r.res.length){box.innerHTML='<p class="sf-none">No study matched that wording. Try a passage (for example <em>Acts 2:38</em>) or a key word such as <em>baptism</em>, <em>Israel</em> or <em>grace</em>, or use the Find a study box below.</p>';return}
var top=r.res[0].sc;box.innerHTML='<p class="sf-lead">Studies that treat what you asked, best match first:</p><ol class="sf-list">'+r.res.map(function(x,i){var s=x.s,strong=x.sc>=top*0.55;
return '<li'+(strong?'':' class="sf-weak"')+'><a href="'+s.h+'"><span class="sf-num">Study '+s.n+'</span><span class="sf-title">'+esc(s.t)+'</span></a>'+(s.q?'<span class="sf-q">It takes up: '+esc(s.q)+'</span>':'')+'</li>'}).join('')+'</ol><p class="sf-note">These point to the studies that examine the passages involved; the answer is in the study, not here.</p>';
try{var u=new URL(location.href);u.searchParams.set('ask',q);history.replaceState(null,'',u.pathname+u.search+u.hash)}catch(e){}}
form.addEventListener('submit',function(e){e.preventDefault();run(inp.value)});
/* Rotating "Try" chips: anchors always first; 15 more drawn from the pool, preferring ones this browser has not shown yet
   (window.STUDY_CHIPS from study-finder-data.js, built from build-tools/study-finder/chips.md). The static chips in the page are the no-script fallback.
   On wide screens each row is filled by measured width so ten chips always sit on one line. */
var tryBox=root.querySelector('.sf-try');
(function(){var C=window.STUDY_CHIPS;if(!tryBox||!C||!C.a||!C.p||C.p.length<15)return;var KEY='sf-chips-seen',wide=window.matchMedia&&window.matchMedia('(min-width:900px)'),GAP=4;
var rows=tryBox.querySelectorAll('.sf-row');if(rows.length<2)return;
function shuf(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function load(){try{var v=JSON.parse(localStorage.getItem(KEY)||'[]');return Array.isArray(v)?v:[]}catch(e){return[]}}
function save(v){try{localStorage.setItem(KEY,JSON.stringify(v))}catch(e){}}
function mk(c){var b=document.createElement('button');b.type='button';b.setAttribute('data-ex',c[1]);b.textContent=c[0];return b}
function paint(r,list){r.textContent='';list.forEach(function(c){r.appendChild(mk(c))})}
function widths(){var r=rows[0],all=C.a.concat(C.p),W={};r.textContent='';r.style.flexWrap='wrap';r.style.justifyContent='flex-start';var bs=all.map(function(c){var b=mk(c);b.style.visibility='hidden';r.appendChild(b);return b});
bs.forEach(function(b,i){W[all[i][0]]=b.getBoundingClientRect().width});r.textContent='';r.style.flexWrap='';r.style.justifyContent='';return W}
function build(seen,un,W){var old=C.p.filter(function(c){return un.indexOf(c)<0}),cands=shuf(un).concat(shuf(old)),r1=C.a.slice(),r2=[],need1=5,need2=10,ok=true;
if(W){function room(r,list){return r.clientWidth-list.reduce(function(a,c){return a+W[c[0]]},0)-GAP*list.length-1}
var left=[];cands.forEach(function(c){if(r1.length<C.a.length+need1&&W[c[0]]<=room(rows[0],r1))r1.push(c);else left.push(c)});
var left2=[];left.forEach(function(c){if(r2.length<need2&&W[c[0]]<=room(rows[1],r2))r2.push(c);else left2.push(c)});
if(r1.length<C.a.length+need1||r2.length<need2){ok=false;while(r1.length<C.a.length+need1&&left2.length)r1.push(left2.shift());while(r2.length<need2&&left2.length)r2.push(left2.shift())}}
else{r1=C.a.concat(cands.slice(0,need1));r2=cands.slice(need1,need1+need2)}
return{r1:r1,r2:r2,ok:ok}}
function render(){var seen=load(),un=C.p.filter(function(c){return seen.indexOf(c[0])<0});if(un.length<15){seen=[];un=C.p.slice()}
var W=wide&&wide.matches?widths():null,res=build(seen,un,W),n=0;while(!res.ok&&n++<40)res=build(seen,un,W);
var r1=res.r1,r2=res.r2;paint(rows[0],r1);paint(rows[1],r2);var fin=r1.slice(C.a.length).concat(r2).map(function(c){return c[0]});save(seen.filter(function(l){return fin.indexOf(l)<0}).concat(fin))}
render();
var sh=tryBox.querySelector('.sf-shuf');if(sh)sh.addEventListener('click',render);
if(wide&&wide.addEventListener)wide.addEventListener('change',render);
})();
tryBox&&tryBox.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-ex]');if(b&&tryBox.contains(b)){inp.value=b.getAttribute('data-ex');run(inp.value)}});

var clr=root.querySelector('.sf-clear');if(clr)clr.addEventListener('click',function(){inp.value='';run('');inp.focus();try{var u=new URL(location.href);u.searchParams.delete('ask');history.replaceState(null,'',u.pathname+u.search+u.hash)}catch(e){}});
try{var a=new URLSearchParams(location.search).get('ask');if(a){inp.value=a;run(a)}}catch(e){}
})();
