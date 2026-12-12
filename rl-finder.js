/* Resource Library finder: ranks the library's resources against a reader's question, verse or word.
   Same method as rq-finder.js (stems, synonym map, verse references, weighted phrasings); phrasings are in rl-finder-data.js. */
(function(){
var STOP={};"a an the and or but if of to in on at by for with from as is are was were be been being it its this that these those i you he she we they me my your his her our their them us what which who whom whose why how when where do does did done can could should would will shall may might must not no nor so than then there here into onto about over under again also just very more most some any all each every other such only own same too s t via per vs one two three bible biblical scripture scriptures verse verses use used free".split(/\s+/).forEach(function(w){STOP[w]=1});
var CANON={'map':'map','atlas':'map','geograph':'map','journey':'map','travel':'map','route':'map','chronolog':'timeline','timelin':'timeline','timeline':'timeline','chart':'chart','diagram':'chart','worksheet':'worksheet','templat':'worksheet','form':'worksheet','printabl':'worksheet','beginn':'start','begin':'start','start':'start','newbi':'start','introduc':'start','convert':'start','jew':'israel','jewish':'israel','hebrew':'israel','israelit':'israel','israelite':'israel',  'proclaim':'preach','preach':'preach','teach':'preach','declar':'preach','announc':'preach','evangel':'preach',  'apostl':'apostle','gentil':'gentile','nation':'gentile','heathen':'gentile',  'synagogu':'synagogue','kingdom':'kingdom','reign':'kingdom',  'grace':'grace','save':'salvation','salvat':'salvation','sav':'salvation','rescu':'salvation',  'heal':'heal','sick':'heal','miracl':'sign','miracle':'sign','miraculous':'sign','sign':'sign','wonder':'sign',  'tongue':'tongue','languag':'tongue','baptis':'baptism','baptiz':'baptism','baptism':'baptism',  'rapture':'rapture','caught':'rapture','harpaz':'rapture','antichrist':'antichrist','beast':'antichrist',  'tribul':'tribulation','millenni':'millennium','thousand':'millennium',  'church':'church','assembl':'church','ecclesia':'church','bodi':'body','body':'body',  'law':'law','moses':'law','mosaic':'law','commandment':'law','sabbath':'sabbath','sunday':'sabbath',  'pray':'prayer','prayer':'prayer','suffer':'suffering','afflict':'suffering','persecut':'suffering',  'marri':'marriage','marriag':'marriage','wife':'marriage','husband':'marriage','single':'marriage','divorc':'marriage',  'die':'death','death':'death','dead':'death','hell':'hell','hade':'hell','gehenna':'hell','sheol':'hell'};
function stem(w){w=w.toLowerCase().replace(/\u2019/g,"'").replace(/'s$/,'').replace(/[^a-z0-9]/g,'');
if(w.length>4&&/ies$/.test(w))w=w.slice(0,-3)+'y';else if(w.length>5&&/sses$/.test(w))w=w.slice(0,-2);else if(w.length>5&&/ing$/.test(w))w=w.slice(0,-3);else if(w.length>4&&/ed$/.test(w))w=w.slice(0,-2);else if(w.length>4&&/es$/.test(w)&&!/ses$/.test(w))w=w.slice(0,-2);else if(w.length>3&&/s$/.test(w)&&!/ss$/.test(w))w=w.slice(0,-1);
if(w.length>4&&/ly$/.test(w))w=w.slice(0,-2);return CANON.hasOwnProperty(w)?CANON[w]:w}
function toks(t){var o=[];(t.match(/[A-Za-z0-9\u2019']+/g)||[]).forEach(function(w){var l=w.toLowerCase();if(STOP[l]||l.length<2)return;var s=stem(w);if(s&&!STOP[s])o.push(s)});return o}
var BOOKS="(?:[1-3] ?)?(?:Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|Samuel|Kings|Chronicles|Ezra|Nehemiah|Esther|Job|Psalms?|Proverbs|Ecclesiastes|Song of Solomon|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|Corinthians|Galatians|Ephesians|Philippians|Colossians|Thessalonians|Timothy|Titus|Philemon|Hebrews|James|Peter|Jude|Revelation)";
function qrefs(t){var o=[],re=new RegExp("\\b("+BOOKS+")\\s+(\\d{1,3})(?::\\d|\\b)","gi"),m;while((m=re.exec(t)))o.push(m[1].replace(/\s+/g,' ').replace(/^(\d) /,'$1 ').toLowerCase().replace(/^(\d)(?=[a-z])/,'$1 ')+' '+m[2]);return o}

var cache=null;
function build(R){var P=window.RL_PHRASINGS||{},N=R.length,df={},items=R.map(function(r){var w={},add=function(t,wt){toks(t).forEach(function(k){if(!w[k]||w[k]<wt)w[k]=wt})};
add(r.title,10);add((r.tags||[]).join(' '),6);add(r.subtitle||'',5);(P[r.id]||[]).forEach(function(p){add(p,8)});add(r.desc||'',2);add(r.category||'',1);
Object.keys(w).forEach(function(k){df[k]=(df[k]||0)+1});
var ph=(P[r.id]||[]).concat([r.title]).map(function(p){return ' '+p.toLowerCase().replace(/[\u2019']/g,'').replace(/-/g,' ').replace(/[^a-z0-9 ]/g,' ').replace(/\s+/g,' ').trim()+' '}).join('|');
var rf=qrefs((P[r.id]||[]).concat([r.title,r.subtitle||'',(r.tags||[]).join(' ')]).join(' ; '));
return{id:r.id,w:w,p:ph,r:rf}});
var idf={};Object.keys(df).forEach(function(k){idf[k]=Math.log(1+N/df[k])});return{items:items,idf:idf}}
function rank(R,q){if(!cache||cache.n!==R.length){cache=build(R);cache.n=R.length}var D=cache;
var qt=toks(q),seen={},u=[];qt.forEach(function(t){if(!seen[t]){seen[t]=1;u.push(t)}});var qr=qrefs(q),known=[];
u.forEach(function(t){if(D.idf[t]){known.push(t);return}if(t.length>=4){Object.keys(D.idf).filter(function(k){return k.length>=4&&(k.indexOf(t)===0||t.indexOf(k)===0)}).slice(0,3).forEach(function(k){if(known.indexOf(k)<0)known.push(k)})}});
var out={};if(!known.length&&!qr.length)return out;
var np=' '+q.toLowerCase().replace(/[\u2019']/g,'').replace(/-/g,' ').replace(/[^a-z0-9 ]/g,' ').replace(/\b(who|what|why|how|is|are|the|does|do|did|a|an|when|should|can|i|of|to|in|for|me|show|where|my|about)\b/g,' ').replace(/\s+/g,' ').trim()+' ';
var arr=[];D.items.forEach(function(s){var sc=0,hit=0;known.forEach(function(t){var w=s.w[t];if(w){sc+=w*D.idf[t];hit++}});
qr.forEach(function(r){if(s.r.indexOf(r)>-1){sc+=25;hit++}});
if(np.length>5&&s.p.indexOf(np)>-1){sc+=40;hit++}
if(hit>1)sc*=1+0.15*(hit-1);if(sc>0)arr.push([s.id,sc])});
if(!arr.length)return out;arr.sort(function(a,b){return b[1]-a[1]});var t0=arr[0][1];arr.forEach(function(x){if(x[1]>=t0*0.3)out[x[0]]=x[1]});return out}
window.RLFinder={rank:rank,toks:toks,isStop:function(w){return !!STOP[w.toLowerCase()]}};
})();
