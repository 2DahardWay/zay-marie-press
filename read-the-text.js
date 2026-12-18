/* Read the Text: game logic (Version 1). Browser-local only; nothing is sent to a server. */
/* Today's Five selector (Read the Text). Deterministic by local calendar date.
   Shared verbatim by read-the-text.js (browser) and the simulation (node). */
(function(root){
  var EPOCH='2026-12-01', WINDOW=20;
  function h32(s){var h=2166136261>>>0;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)>>>0;}
    h^=h>>>16;h=Math.imul(h,2246822507)>>>0;h^=h>>>13;h=Math.imul(h,3266489909)>>>0;h^=h>>>16;return h>>>0;}
  function rng(seed){var a=seed>>>0;return function(){a=(a+0x6D2B79F5)>>>0;var t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};}
  function shuffle(arr,r){var a=arr.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(r()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
  function addDays(ds,n){var p=ds.split('-').map(Number);var d=new Date(Date.UTC(p[0],p[1]-1,p[2]+n));return d.toISOString().slice(0,10);}
  function daysBetween(a,b){var pa=a.split('-').map(Number),pb=b.split('-').map(Number);return Math.round((Date.UTC(pb[0],pb[1]-1,pb[2])-Date.UTC(pa[0],pa[1]-1,pa[2]))/864e5);}
  function pickDay(bank,date,recent,stats){
    var tiers=[{say:3,vol:2,win:WINDOW},{say:4,vol:2,win:WINDOW},{say:4,vol:3,win:WINDOW},{say:5,vol:5,win:WINDOW},{say:5,vol:5,win:10},{say:5,vol:5,win:0}];
    for(var t=0;t<tiers.length;t++){
      var T=tiers[t],ex={};
      for(var k=Math.max(0,recent.length-T.win);k<recent.length;k++)recent[k].forEach(function(id){ex[id]=1;});
      var pool=shuffle(bank.filter(function(a){return!ex[a.id];}),rng(h32('read-the-text|'+date)));
      var pick=[],ent={},c={say:0,unsaid:0,speaker:0,context:0},vol={},hi=0;
      for(var i=0;i<pool.length&&pick.length<5;i++){var a=pool[i],e=a.v+'-'+a.q;
        if(ent[e])continue;
        if(a.cat==='unsaid'&&c.unsaid>=1)continue;
        if(a.cat==='speaker'&&c.speaker>=1)continue;
        if(a.cat==='say'&&c.say>=T.say)continue;
        if((vol[a.v]||0)>=T.vol)continue;
        if(a.risk==='high'&&hi>=1)continue;
        pick.push(a.id);ent[e]=1;c[a.cat]++;vol[a.v]=(vol[a.v]||0)+1;if(a.risk==='high')hi++;}
      if(pick.length===5){if(stats&&t>0)stats.fallback[t]=(stats.fallback[t]||0)+1;return pick;}
    }
    return null;
  }
  /* Replays from EPOCH so the recency window is deterministic for any date. */
  function setForDate(bank,date,stats){
    var n=Math.max(0,daysBetween(EPOCH,date)),hist=[],last=null;
    for(var i=0;i<=n;i++){var d=addDays(EPOCH,i);last=pickDay(bank,d,hist,i===n?stats:null);hist.push(last);}
    return last;
  }
  function replay(bank,start,count,stats){ /* sets for count consecutive days from start (>=EPOCH) */
    var hist=[],out=[],n0=Math.max(0,daysBetween(EPOCH,start));
    for(var i=0;i<n0+count;i++){var d=addDays(EPOCH,i);var s=pickDay(bank,d,hist,i>=n0?stats:null);hist.push(s);if(i>=n0)out.push(s);}
    return out;
  }
  var api={EPOCH:EPOCH,WINDOW:WINDOW,h32:h32,rng:rng,shuffle:shuffle,addDays:addDays,daysBetween:daysBetween,pickDay:pickDay,setForDate:setForDate,replay:replay};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.RTT_SEL=api;
})(typeof window!=='undefined'?window:this);
(function(){
'use strict';
var BANK=window.RTT_BANK||[],SEL=window.RTT_SEL,KEY='rtt-v1',SITE='https://zaymariepress.com/read-the-text.html';
var CATS={say:'What does the text say?',unsaid:'What does the text leave unsaid?',context:'Read the context',speaker:'Who is speaking? To whom?'};
var byId={};BANK.forEach(function(a){byId[a.id]=a;});
/* ---------- storage with safe fallback ---------- */
var mem=null,persistent=true;
function load(){try{var s=window.localStorage.getItem(KEY);if(window.localStorage.getItem(KEY+'-t')===null)window.localStorage.setItem(KEY+'-t','1');return s?JSON.parse(s):{};}catch(e){persistent=false;return mem||{};}}
function save(st){mem=st;try{window.localStorage.setItem(KEY,JSON.stringify(st));persistent=true;}catch(e){persistent=false;}}
var state=load();state.daily=state.daily||{};state.history=state.history||[];state.streak=state.streak||{count:0,last:''};state.best=state.best||0;state.practiceRecent=state.practiceRecent||[];
/* ---------- helpers ---------- */
function $(s,r){return(r||document).querySelector(s);}
function el(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e;}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function localDate(){var d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');}
function prettyDate(ds){var p=ds.split('-').map(Number);return new Date(p[0],p[1]-1,p[2]).toLocaleDateString(undefined,{weekday:'long',year:'numeric',month:'long',day:'numeric'});}
function choiceOrder(a,seed){var list=[{t:a.ok,ok:true}].concat(a.bad.map(function(b){return{t:b[0],ok:false};}));return SEL.shuffle(list,SEL.rng(SEL.h32(seed+'|'+a.id)));}
var LETTERS=['A','B','C','D'];
/* ---------- streak ---------- */
function currentStreak(){var t=localDate(),y=SEL.addDays(t,-1);return(state.streak.last===t||state.streak.last===y)?state.streak.count:0;}
function completeDaily(date,score){
  var s=state.streak;if(s.last!==date){s.count=(s.last===SEL.addDays(date,-1))?s.count+1:1;s.last=date;}
  state.history=state.history.filter(function(h){return h.date!==date;});state.history.push({date:date,score:score});state.history=state.history.slice(-60);
  if(score>state.best)state.best=score;
}
/* ---------- shared question rendering ---------- */
var live=$('#rtt-live');
function announce(m){if(!live)return;live.textContent='';setTimeout(function(){live.textContent=m;},30);}
function renderQuestion(host,a,opts){
  /* opts: {seed, label, onAnswer(correct,choiceIndex), answeredIndex, nextLabel, onNext} */
  host.innerHTML='';
  var order=choiceOrder(a,opts.seed);
  var card=el('div','rtt-q');
  card.appendChild(el('p','rtt-cat',esc(opts.label||'')+'<span class="rtt-catname">'+esc(CATS[a.cat])+'</span>'));
  var h=el('h3','rtt-stem',esc(a.stem));h.id='rtt-stem';card.appendChild(h);
  /* Open the Passage */
  var pb=el('button','rtt-open','Open the Passage');pb.type='button';pb.setAttribute('aria-expanded','false');pb.setAttribute('aria-controls','rtt-passage');
  var pp=el('div','rtt-passage');pp.id='rtt-passage';pp.hidden=true;
  pp.innerHTML=a.kjv.map(function(k){return'<p><b>'+esc(k[0])+'</b> '+esc(k[1])+'</p>';}).join('')+'<p class="rtt-kjvnote">King James Version</p>';
  pb.addEventListener('click',function(){var o=pp.hidden;pp.hidden=!o;pb.setAttribute('aria-expanded',String(o));pb.textContent=o?'Close the Passage':'Open the Passage';});
  card.appendChild(pb);card.appendChild(pp);
  card.appendChild(el('p','rtt-hint','Opening the passage does not cost you anything. This game tests careful reading, not memory.'));
  var list=el('div','rtt-choices');list.setAttribute('role','group');list.setAttribute('aria-labelledby','rtt-stem');
  var btns=[];
  order.forEach(function(c,i){
    var b=el('button','rtt-choice','<span class="rtt-letter" aria-hidden="true">'+LETTERS[i]+'</span><span class="rtt-ctext">'+esc(c.t)+'</span><span class="rtt-mark"></span>');
    b.type='button';b.dataset.i=i;btns.push(b);
    b.addEventListener('click',function(){if(card.dataset.done)return;choose(i);});
    list.appendChild(b);
  });
  card.appendChild(list);
  var reveal=el('div','rtt-reveal');reveal.hidden=true;reveal.setAttribute('tabindex','-1');card.appendChild(reveal);
  host.appendChild(card);
  function choose(i,silent){
    card.dataset.done='1';var right=order[i].ok;
    btns.forEach(function(b,j){b.disabled=true;b.setAttribute('aria-disabled','true');
      var m=b.querySelector('.rtt-mark');
      if(order[j].ok){b.classList.add('is-right');m.textContent=(j===i)?'Your answer · Correct':'Correct answer';}
      else if(j===i){b.classList.add('is-wrong');m.textContent='Your answer · Not quite';}});
    var head=right?'Correct':'Not quite';
    var html='<h4 class="rtt-verdict '+(right?'ok':'no')+'"><span aria-hidden="true">'+(right?'✓':'✕')+'</span> '+head+'</h4>';
    if(!right)html+='<p class="rtt-was">The text reads: <b>'+esc(a.ok)+'</b></p>';
    html+='<h5>Read the Text</h5>'+a.kjv.map(function(k){return'<blockquote><b>'+esc(k[0])+'</b> '+esc(k[1])+'</blockquote>';}).join('')+'<p class="rtt-kjvnote">King James Version</p>';
    html+='<h5>What to Notice</h5><p>'+esc(a.notice)+'</p><h5>Evidence</h5><p class="rtt-evid">STATED</p>';
    html+='<p class="rtt-more">The Reader Question takes the interpretation further.</p><p><a class="rtt-rq" href="'+esc(a.rq)+'">Explore the Full Question →</a></p>';
    reveal.innerHTML=html;reveal.hidden=false;
    if(opts.nextLabel){var nb=el('button','rtt-next',esc(opts.nextLabel));nb.type='button';nb.addEventListener('click',opts.onNext);reveal.appendChild(nb);}
    if(!silent){announce(right?'Correct.':'Not quite. The text reads: '+a.ok+'.');reveal.focus({preventScroll:false});}
    if(opts.onAnswer&&!silent)opts.onAnswer(right,i);
  }
  return{choose:choose,order:order,card:card};
}
/* ---------- Today's Five ---------- */
var dailyHost=$('#rtt-daily-host'),today=localDate();
function dailyRec(date){
  var r=state.daily[date];
  if(!r){r={ids:SEL.setForDate(BANK,date),answers:[],done:false};state.daily[date]=r;
    var keys=Object.keys(state.daily).sort();while(keys.length>14)delete state.daily[keys.shift()];save(state);}
  return r;
}
function stats(){var sn=currentStreak();$('#rtt-streak').textContent=sn+' day'+(sn===1?'':'s');$('#rtt-best').textContent=state.best+' / 5';}
function renderDaily(){
  today=localDate();var rec=dailyRec(today);stats();
  $('#rtt-date').textContent=prettyDate(today);
  if(rec.done||rec.answers.length>=5){renderDailyDone(rec);return;}
  var i=rec.answers.length,a=byId[rec.ids[i]];
  $('#rtt-progress').innerHTML='<span class="rtt-pn">Question '+(i+1)+' of 5</span><span class="rtt-bar" role="progressbar" aria-valuemin="0" aria-valuemax="5" aria-valuenow="'+i+'" aria-label="Questions answered"><span style="width:'+(i*20)+'%"></span></span>';
  var last=(i===4);
  renderQuestion(dailyHost,a,{seed:today,label:'Question '+(i+1)+' · ',nextLabel:last?'See your score':'Next question',
    onAnswer:function(ok,ci){var r=state.daily[today];r.answers.push({id:a.id,ok:ok});
      if(r.answers.length>=5){r.done=true;completeDaily(today,r.answers.filter(function(x){return x.ok;}).length);}save(state);stats();},
    onNext:function(){renderDaily();var h=$('#rtt-daily');if(h)h.scrollIntoView({block:'start'});}});
}
function renderDailyDone(rec){
  var score=rec.answers.filter(function(x){return x.ok;}).length;
  $('#rtt-progress').innerHTML='<span class="rtt-pn">Today’s Five complete</span>';
  var sym=rec.answers.map(function(x){return x.ok?'🟩':'⬜';}).join('');
  var share='How Well Do You Read In Context · '+today+'\n'+score+'/5 '+sym+'\n'+SITE;
  var box=el('div','rtt-done');
  box.innerHTML='<h3>Your score: <span class="rtt-score">'+score+' out of 5</span></h3><p class="rtt-syms" aria-label="Results in order: '+rec.answers.map(function(x){return x.ok?'correct':'not quite';}).join(', ')+'">'+rec.answers.map(function(x,i){return'<span class="rtt-sym '+(x.ok?'ok':'no')+'"><span class="rtt-symn">'+(i+1)+'</span>'+(x.ok?'✓':'✕')+'</span>';}).join('')+'</p>'
   +'<p>Streak: <b>'+currentStreak()+'</b> day'+(currentStreak()===1?'':'s')+'. A perfect score is not needed to keep it. Come back tomorrow for a new five.</p>';
  var row=el('div','rtt-actions');
  var sb=el('button','rtt-btn','Share result');sb.type='button';
  var msg=el('p','rtt-sharemsg','');msg.setAttribute('role','status');
  sb.addEventListener('click',function(){doShare(share,msg);});
  var pbtn=el('button','rtt-btn alt','Try Practice');pbtn.type='button';pbtn.addEventListener('click',function(){setMode('practice');});
  row.appendChild(sb);row.appendChild(pbtn);box.appendChild(row);box.appendChild(msg);
  var pre=el('pre','rtt-sharepre',esc(share));pre.setAttribute('aria-label','Share text preview');box.appendChild(pre);
  /* review */
  var rv=el('div','rtt-review');rv.appendChild(el('h4','','Review today’s five'));
  rec.answers.forEach(function(x,i){var a=byId[x.id];var d=el('details','rtt-rev');
    d.innerHTML='<summary><span class="rtt-revv '+(x.ok?'ok':'no')+'">'+(x.ok?'✓ Correct':'✕ Not quite')+'</span> '+(i+1)+'. '+esc(a.stem)+'</summary>'+(x.ok?'':'<p class="rtt-was">The text reads: <b>'+esc(a.ok)+'</b></p>')+a.kjv.map(function(k){return'<blockquote><b>'+esc(k[0])+'</b> '+esc(k[1])+'</blockquote>';}).join('')+'<p><b>What to Notice.</b> '+esc(a.notice)+'</p><p class="rtt-evid">Evidence: STATED</p><p><a class="rtt-rq" href="'+esc(a.rq)+'">Explore the Full Question →</a></p>';
    rv.appendChild(d);});
  box.appendChild(rv);
  dailyHost.innerHTML='';dailyHost.appendChild(box);
}
function doShare(text,msg){
  function ok(t){msg.textContent=t;}
  if(navigator.share){navigator.share({text:text}).then(function(){ok('Shared.');}).catch(function(e){if(e&&e.name==='AbortError')return;copy();});}else copy();
  function copy(){
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(function(){ok('Copied to your clipboard.');},fallback);}else fallback();
  }
  function fallback(){var pre=$('.rtt-sharepre');if(pre){var r=document.createRange();r.selectNodeContents(pre);var s=window.getSelection();s.removeAllRanges();s.addRange(r);}ok('Select the text above and copy it.');}
}
/* ---------- Practice ---------- */
var pHost=$('#rtt-practice-host'),pf={cat:'all',vol:'all'},pSession={n:0,c:0},pCurrent=null;
function filtered(){return BANK.filter(function(a){return(pf.cat==='all'||a.cat===pf.cat)&&(pf.vol==='all'||String(a.v)===pf.vol);});}
function pickPractice(){
  var pool=filtered();if(!pool.length)return null;
  var rec=state.practiceRecent,limit=Math.min(40,Math.max(0,pool.length-1));
  var ex={};rec.slice(-limit).forEach(function(i){ex[i]=1;});
  var fresh=pool.filter(function(a){return!ex[a.id];});if(!fresh.length)fresh=pool;
  return fresh[Math.floor(Math.random()*fresh.length)];
}
function renderPractice(){
  var pn=filtered().length;$('#rtt-pcount').textContent=pn+(pn===1?' question matches.':' questions match.');
  var a=pickPractice();pCurrent=a;
  if(!a){pHost.innerHTML='<p class="rtt-empty">No questions match these filters. Choose a different category or volume.</p>';return;}
  state.practiceRecent.push(a.id);state.practiceRecent=state.practiceRecent.slice(-60);save(state);
  renderQuestion(pHost,a,{seed:'p'+Math.random(),label:'Practice · ',nextLabel:'Next practice question',
    onAnswer:function(ok){pSession.n++;if(ok)pSession.c++;$('#rtt-psession').textContent=pSession.c+' of '+pSession.n+' correct this session';},
    onNext:function(){renderPractice();$('#rtt-practice').scrollIntoView({block:'start'});}});
}
function setupFilters(){
  var cf=$('#rtt-fcat'),vf=$('#rtt-fvol');
  cf.innerHTML='<option value="all">All categories</option>'+Object.keys(CATS).map(function(k){return'<option value="'+k+'">'+CATS[k]+'</option>';}).join('');
  var vols=[];for(var v=1;v<=10;v++)vols.push(v);
  vf.innerHTML='<option value="all">All volumes</option>'+vols.map(function(v){return'<option value="'+v+'">Volume '+v+'</option>';}).join('');
  cf.addEventListener('change',function(){pf.cat=cf.value;renderPractice();});vf.addEventListener('change',function(){pf.vol=vf.value;renderPractice();});
}
/* ---------- modes ---------- */
var mode='daily';
function setMode(m){mode=m;
  $('#rtt-daily').hidden=(m!=='daily');$('#rtt-practice').hidden=(m!=='practice');
  ['daily','practice'].forEach(function(k){var t=$('#rtt-tab-'+k);t.setAttribute('aria-selected',String(k===m));t.tabIndex=(k===m)?0:-1;});
  if(m==='practice'&&!pCurrent)renderPractice();
  if(m==='daily')renderDaily();
}
function init(){
  if(!BANK.length||!SEL){$('#rtt-app').innerHTML='<p>The game could not load. Please refresh the page.</p>';return;}
  if(!persistent){$('#rtt-nostore').hidden=false;}
  setupFilters();
  var tabs=[$('#rtt-tab-daily'),$('#rtt-tab-practice')];
  tabs.forEach(function(t,i){t.addEventListener('click',function(){setMode(i?'practice':'daily');});
    t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowLeft'){var n=tabs[1-i];n.focus();setMode(i?'daily':'practice');e.preventDefault();}});});
  setMode('daily');
  function recheck(){if(localDate()!==today&&mode==='daily'){renderDaily();}else if(localDate()!==today){today=localDate();}}
  document.addEventListener('visibilitychange',function(){if(!document.hidden)recheck();});window.addEventListener('focus',recheck);window.addEventListener('pageshow',recheck);
}
init();
})();
