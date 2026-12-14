(function(){
var D=__DATA__,NS='http://www.w3.org/2000/svg',MP={},ST=[],PH={},cur=null,M=null,PR=null,view='whole',hidden={},nowOn=false,PL={},PLK=[],reg=null,accOpen={},dOpen=false,dFrom=null,dTo=null,dAuto=false,stg=null,trace=false,follow=false,forced={},mvi=null;
var LOC={S:['Named','Place named in the text'],C:['Shown by the context','Region named; the marker is a placement'],I:['Inferred','Site uncertain; the marker is a placement']};
D.maps.forEach(function(m){MP[m.id]=m});
function e(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
function X(lon){return (lon-PR.lo0)*PR.K*PR.C}function Y(lat){return (PR.la1-lat)*PR.K}
function vb(b){return [X(b[2]),Y(b[1]),X(b[3])-X(b[2]),Y(b[0])-Y(b[1])]}
function VW(v){return vb(M.views[v][1])}
function inView(v,x,y){var b=VW(v);return x>=b[0]&&x<=b[0]+b[2]&&y>=b[1]&&y<=b[1]+b[3]}
function kjv(vs){var h='',c=null;vs.forEach(function(v){if(c!==null&&v.c!==c)h+='<span class="chp">Chapter '+v.c+'</span>';c=v.c;h+='<sup>'+v.v+'</sup>'+e(v.t)+' '});return '<div class="kjv">'+h+'</div>'}
function pass(p,open){return '<details class="pass"'+(open?' open':'')+'><summary><span class="ref">'+e(p.ref)+'</span></summary>'+kjv(p.vs)+'</details>'}
function visit(s,open){var p=PH[s.ph];
 var h='<details class="visit"'+(open?' open':'')+' id="v-'+s.id+'"><summary><span class="pill" style="background:'+p.color+'">'+e(p.name)+'</span><span class="tag t-'+s.loc+'" title="'+e(LOC[s.loc][1])+'">'+LOC[s.loc][0]+'</span><div class="vt">'+s.n+'. '+e(s.label)+'</div></summary><div class="vb">';
 h+='<div class="now"><b>Today:</b> '+e(s.now)+'</div><p>'+e(s.happens)+'</p><h4>The passages</h4>';
 s.passages.forEach(function(q){h+=pass(q,open&&s.passages.length===1)});
 if(s.silent.length){h+='<h4>What Scripture does not say</h4><ul class="silent">';s.silent.forEach(function(t){h+='<li>'+e(t)+'</li>'});h+='</ul>'}
 return h+'</div></details>'}
function fact(k,v){return '<dt>'+k+'</dt><dd>'+v+'</dd>'}
function stepline(){var h='<p class="stepline" aria-label="The sequence of stops">';ST.forEach(function(s,i){h+=(i?' → ':'')+(cur===s?'<span aria-current="step">'+e(s.card.name)+'</span>':e(s.card.name))});return h+'</p>'}
function card(s,print){var c=s.card,p=PH[s.ph];
 var h='<div class="gcard" id="v-'+s.id+'"><div class="chead"><span class="pill" style="background:'+p.color+'">'+e(p.name)+'</span><span class="tag t-'+s.loc+'">'+LOC[s.loc][0]+'</span><span class="step">Stop '+s.n+' of '+ST.length+'</span></div>';
 h+='<h3 tabindex="-1" id="ct-'+s.id+'">'+e(c.name)+'</h3><p class="sub">'+e(s.label)+' · '+e(LOC[s.loc][1])+'</p><dl class="facts">';
 h+=fact('Where',e(c.where))+fact('When in the Biblical Story',e(c.when))+fact('What Happened',e(s.happens));
 h+=fact('People','<div><b>Persons:</b> '+c.persons.map(e).join(', ')+'</div><div><b>Places and events:</b> '+c.places.map(e).join('; ')+'</div>');
 h+=fact('Key Passages',s.passages.map(function(q){return e(q.ref)}).join(' · '));
 h+=fact('Why This Matters',e(c.why));
 if(nowOn||print)h+='<dt>Modern location</dt><dd>'+e(s.now)+' <span class="muted">(an orientation aid, not an exact identification)</span></dd>';
 h+='</dl><p class="orient">Where and When are the map’s orientation. What Happened and the passages come from the text.</p><h4>Read the Passage</h4>';
 s.passages.forEach(function(q){h+=pass(q,s.passages.length===1||print)});
 if(s.silent.length){h+='<h4>What Scripture does not say</h4><ul class="silent">';s.silent.forEach(function(t){h+='<li>'+e(t)+'</li>'});h+='</ul>'}
 return h+'</div>'}
function gnav(s){var i=s.n-1,pv=ST[i-1],nx=ST[i+1];
 return stepline()+'<div class="nav2 gnav">'+(pv?'<button class="btn alt" data-nav="-1" aria-label="Previous stop: '+e(pv.card.name)+'">← Previous: '+e(pv.card.name)+'</button>':'')+'<button class="btn alt" data-reset="1">Back to the whole map</button>'+(nx?'<button class="btn" data-nav="1" aria-label="Next stop: '+e(nx.card.name)+'">Next: '+e(nx.card.name)+' →</button>':'')+'</div>'}
function timeline(){var h='';
 if(M.pg)M.moves.forEach(function(w,i){h+='<button class="tlb" data-mv="'+i+'"'+(mvi===i?' aria-current="step"':'')+'><b>'+e(w.title)+'</b><span>'+e(w.strip)+'</span></button>'});else if(M.story)M.when.forEach(function(w){var ids=w[2]||[],on=!!cur&&ids.indexOf(cur.id)>=0;h+='<button class="tlb" data-go="'+ids[0]+'"'+(on?' aria-current="step"':'')+'><b>'+e(w[0])+'</b><span>'+e(w[1])+'</span></button>'});
 else if(!M.guided){M.when.forEach(function(w){h+='<div><b>'+e(w[0])+'</b><span>'+e(w[1])+'</span></div>'});h+=''}
 else M.when.forEach(function(w,i){var s=ST[i];h+='<button class="tlb" data-go="'+s.id+'"'+(cur===s?' aria-current="step"':'')+'><b>'+e(w[0])+'</b><span>'+e(w[1])+'</span></button>'});
 document.getElementById('tl').innerHTML=h;
 var tn=document.getElementById('tlnote');tn.hidden=!(M.guided||M.regional||M.story||M.pg);tn.textContent=M.pg?PGTL:M.story?(M.tlnote||'Where? On the map. When in the story? Along this strip. The text gives the order of events and the lengths of the reigns, not calendar dates. Choose a part of the strip to go to its first place.'):M.regional?'These periods are secondary orientation. The Land is learned by region and place, and a place can matter in more than one period.':M.guided?'Where? On the map. When in the story? Along this strip, in the order the powers enter the biblical record. Dates are approximate, the powers overlap, and the strip is not a succession in which each power replaced the one before. Choose a stop to move through the story.':''}
function focusCard(){if(!(M.guided||M.regional||M.journey||M.story||M.pg))return;var h=document.querySelector('#panel h3');if(h)h.focus({preventScroll:true})}

function RGC(){return M.regional}
function dirw(dx,dy){var a=Math.atan2(dy,dx)*180/Math.PI,n=['east','north-east','north','north-west','west','south-west','south','south-east'];return n[((Math.round(a/45)%8)+8)%8]}
function nearby(s){var c=[];ST.forEach(function(o){if(o===s)return;var dy=(o.lat-s.lat)*111.2,dx=(o.lon-s.lon)*111.2*Math.cos(s.lat*Math.PI/180),d=Math.sqrt(dx*dx+dy*dy);if(d<=40)c.push({s:o,d:d,w:d<3?'close by':dirw(dx,dy)})});c.sort(function(a,b){return (a.d-(a.s.id==='is-jerusalem'?3:0))-(b.d-(b.s.id==='is-jerusalem'?3:0))});
 var out=[];c.forEach(function(n){if(out.length>=4)return;if(n.d>=3&&out.some(function(m){if(m.d<3)return false;var dy=(m.s.lat-n.s.lat)*111.2,dx=(m.s.lon-n.s.lon)*111.2*Math.cos(n.s.lat*Math.PI/180);return Math.sqrt(dx*dx+dy*dy)<3}))return;out.push(n)});return out}
function regPhase(id){return PH[id]}
function regStops(id){return ST.filter(function(s){return s.ph===id})}
function regView(id){var rs=regStops(id),ks=M.vkeys.slice().sort(function(a,b){var A=VW(a),B=VW(b);return A[2]*A[3]-B[2]*B[3]});
 for(var i=0;i<ks.length;i++){var ok=rs.every(function(s){return inView(ks[i],X(s.lon),Y(s.lat))});if(ok)return ks[i]}return 'whole'}
function rtag(s){return '<span class="tag t-'+s.loc+'">'+LOC[s.loc][0]+'</span>'}
function rcard(s,print){var c=s.card,p=PH[s.ph],nb=nearby(s);
 var h='<div class="gcard rcard" id="v-'+s.id+'"><div class="chead"><span class="pill" style="background:'+p.color+'">'+e(p.name)+'</span>'+rtag(s)+'</div>';
 h+='<h3 tabindex="-1" id="ct-'+s.id+'">'+e(s.label)+'</h3><p class="sub">'+e(LOC[s.loc][1])+'</p><dl class="facts">';
 h+=fact('Region',e(p.name)+(print?'':' <button class="lnk" data-region="'+s.ph+'">See all places in this region</button>'));
 h+=fact('Where',e(c.where));
 if(nb.length){h+='<dt>Nearby</dt><dd>';nb.forEach(function(n,i){h+=(print?(i?'; ':''):'')+(print?e(n.s.label):'<button class="lnk" data-gop="'+n.s.id+'">'+e(n.s.label)+'</button>')+' <span class="muted">('+n.w+')</span>'+(print?'':' ')});h+='</dd>'}
 h+=fact('In Scripture',e(s.happens));
 if(c.events&&c.events.length){h+='<dt>Key Events</dt><dd><ul class="evl">';c.events.forEach(function(x){h+='<li>'+e(x)+'</li>'});h+='</ul></dd>'}
 if(c.persons&&c.persons.length)h+=fact('People',c.persons.map(e).join(', '));
 h+=fact('Key Passages',s.passages.map(function(q){return e(q.ref)}).join(' · '));
 h+=fact('Why This Place Matters',e(c.why));
 if(nowOn||print)h+='<dt>Modern Location</dt><dd>'+e(s.now)+' <span class="muted">(an orientation aid, not an exact identification)</span></dd>';
 h+='</dl><p class="orient">Region, Where and Nearby are the map’s orientation. In Scripture, People and the passages come from the text.</p><h4>Read the Passage</h4>';
 s.passages.forEach(function(q){h+=pass(q,s.passages.length===1||print)});
 if(s.silent.length){h+='<h4>What Scripture does not say</h4><ul class="silent">';s.silent.forEach(function(t){h+='<li>'+e(t)+'</li>'});h+='</ul>'}
 return h+'</div>'}
function rnav(s){return '<div class="nav2 gnav"><button class="btn alt" data-region="'+s.ph+'">← '+e(PH[s.ph].name)+'</button><button class="btn alt" data-reset="1">Back to the whole Land</button></div>'}
function regionList(){var h='<ul class="rlist">';M.phases.forEach(function(p){var n=regStops(p.id).length;h+='<li><button class="btn alt rbtn" data-region="'+p.id+'" aria-pressed="'+(reg===p.id)+'"><i style="background:'+p.color+'"></i><span><b>'+e(p.name)+'</b> <small>'+e(p.sub)+' · '+n+' places</small></span></button></li>'});return h+'</ul>'}
function rpanel(){var el=document.getElementById('panel');
 if(cur){el.innerHTML=rcard(cur)+rnav(cur);return}
 if(reg){var p=PH[reg],R=M.regions[reg],rs=regStops(reg),ix=M.phases.map(function(q){return q.id}).indexOf(reg),pv=M.phases[ix-1],nx=M.phases[ix+1];
  var h='<div class="chead"><span class="pill" style="background:'+p.color+'">'+e(p.name)+'</span></div><h3 tabindex="-1">'+e(p.name)+'</h3><p class="sub">'+e(p.sub)+' · '+rs.length+' places</p><dl class="facts">'+fact('Where',e(R.where))+'<dt>Places on This Map</dt><dd><ul class="plist">';
  rs.forEach(function(s){h+='<li><button class="btn alt" data-gop="'+s.id+'"><span>'+e(s.label)+'</span>'+rtag(s)+'</button></li>'});
  h+='</ul></dd>'+fact('Why This Region Helps',e(R.why))+'</dl><p class="orient">Select any place to read about it. The regions are a grouping this map uses; the text does not draw them.</p>';
  h+='<div class="nav2 gnav">'+(pv?'<button class="btn alt" data-region="'+pv.id+'">← '+e(pv.name)+'</button>':'')+'<button class="btn alt" data-reset="1">Back to the whole Land</button>'+(nx?'<button class="btn" data-region="'+nx.id+'">'+e(nx.name)+' →</button>':'')+'</div>';
  el.innerHTML=h;return}
 el.innerHTML='<h3 tabindex="-1">Explore the Land</h3><p class="sub">'+ST.length+' places · '+M.phases.length+' regions</p><p>Find the places the text names within their setting in the Land, and see how they lie beside one another.</p><p><button class="btn" data-region="'+M.phases[0].id+'">Explore by Region</button></p><p>Or choose any region below. You can also tap any marker, or any place in the list under the map, to go straight to it.</p>'+regionList()}
function regionSel(id,fromList){reg=id;cur=null;view=regView(id);chips();timeline();draw();rpanel();seq();try{history.replaceState(null,'','#'+M.id)}catch(x){}focusCard();if(window.innerWidth<=900)document.querySelector('.mapbox').scrollIntoView({block:'start'});else if(fromList)document.getElementById('map').scrollIntoView()}

/* From Egypt to the Land: journey architecture (Stage > Stop > Movement > Event > Scripture). Used only by maps flagged journey. */
var BK=['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','1 Samuel','2 Samuel','Galatians'];
var JLEG='<b>How to Read the Route</b><ul class="rr"><li><b>Numbers</b> are the order of the stops in the atlas’s sequence. A place visited more than once shows the first number and a count.</li><li><b>Solid line</b>: a leg between two places the text names (both stops tagged Named).</li><li><b>Dashed line</b>: a leg that starts or ends at a place the map has placed (Shown by the context or Inferred).</li><li>A line takes the color of the stage it arrives in, and its arrow shows the direction of the sequence. Choosing a stage keeps the lines that arrive in it bright and fades the others.</li><li>The route lines show the atlas’s sequence of stops. They are not claims about exact ancient roads.</li><li>Where places lie close together, a marker is moved aside and a small dot with a thin line shows the true spot. With Show Modern Locations on, today’s names appear beside the markers as an aid to orientation only.</li></ul>';
function recRange(refs){var by={};refs.forEach(function(r){var m=r.match(/^(\d?\s?[A-Za-z]+) (\d+):/);if(!m)return;var c=parseInt(m[2],10);by[m[1]]=by[m[1]]||[];if(by[m[1]].indexOf(c)<0)by[m[1]].push(c)});
 return Object.keys(by).sort(function(a,b){return BK.indexOf(a)-BK.indexOf(b)}).map(function(b){var cs=by[b].sort(function(x,y){return x-y}),out=[],i=0;while(i<cs.length){var j=i;while(j+1<cs.length&&cs[j+1]===cs[j]+1)j++;out.push(j>i?cs[i]+'–'+cs[j]:''+cs[i]);i=j+1}return b+' '+out.join(', ')}).join(' · ')}
function stIdx(id){for(var i=0;i<M.phases.length;i++)if(M.phases[i].id===id)return i;return -1}
function stRefs(id){var r=[];regStops(id).forEach(function(s){s.passages.forEach(function(p){r.push(p.ref)})});return r}
function curStage(){return cur?cur.ph:stg}
function jsay(t){var l=document.getElementById('jlive');if(!l){l=document.createElement('div');l.id='jlive';l.className='sr';l.setAttribute('role','status');l.setAttribute('aria-live','polite');document.body.appendChild(l)}l.textContent=t}
function jlink(s,print){return print?e(s.label):'<button class="lnk" data-gop="'+s.id+'">'+e(s.label)+'</button>'}
function jcard(s,print){var c=s.card,p=PH[s.ph],si=stIdx(s.ph)+1,pv=ST[s.n-2],nx=ST[s.n],pl=PL[s.pk];
 var h='<div class="gcard jcard'+(print?' jp':'')+'" id="v-'+s.id+(print?'-p':'')+'"><div class="chead"><span class="pill" style="background:'+p.color+'">'+e(p.name)+'</span>'+rtag(s)+'<span class="step">Stop '+s.n+' of '+ST.length+'</span></div>';
 h+='<h3 tabindex="-1" id="ct-'+s.id+(print?'-p':'')+'">'+e(s.label)+'</h3><p class="sub">'+e(LOC[s.loc][1])+'</p>';
 if(trace&&!print)h+='<p class="trl">Tracing the Journey: the route already followed is bright, and the route still ahead is faint.</p>';
 h+='<dl class="facts">'+fact('Journey Stage','Stage '+si+' of '+M.phases.length+' · '+e(p.name)+(print?'':' <button class="lnk" data-stage="'+s.ph+'">See this stage</button>'));
 h+=fact('Journey Progress','Stop '+s.n+' of '+ST.length);
 h+=fact('Where',e(c.where));
 if(pv)h+=fact('Arriving From',jlink(pv,print));
 if(nx)h+=fact('Next Stop',jlink(nx,print));
 if(pl&&pl.stops.length>1){var o=pl.stops.filter(function(x){return x!==s});h+=fact('Repeated Location','This place appears '+pl.stops.length+' times in the atlas sequence (stops '+pl.stops.map(function(x){return x.n}).join(', ')+'). This card is for stop '+s.n+'. Also: '+o.map(function(x){return print?'stop '+x.n:'<button class="lnk" data-gop="'+x.id+'">stop '+x.n+'</button>'}).join(', ')+'.')}
 h+=fact('What Happens Here',e(s.happens));
 if(c.persons&&c.persons.length)h+=fact('People',c.persons.map(e).join(', '));
 h+=fact('In the Biblical Record',e(recRange(s.passages.map(function(q){return q.ref}))));
 h+=fact('Key Passages',s.passages.map(function(q){return e(q.ref)}).join(' · '));
 if(c.why)h+=fact('Why This Stop Matters',e(c.why));
 if(nowOn||print)h+='<dt>Modern Location</dt><dd>'+e(s.now)+' <span class="muted">(an orientation aid, not an exact identification)</span></dd>';
 h+='</dl><p class="orient">Journey Stage, Journey Progress, Where, Arriving From and Next Stop are the map’s orientation. What Happens Here, People, In the Biblical Record and the passages come from the text.</p><h4>Read the Passage</h4>';
 s.passages.forEach(function(q){h+=pass(q,s.passages.length===1||print)});
 if(s.silent.length){h+='<h4>What Scripture does not say</h4><ul class="silent">';s.silent.forEach(function(t){h+='<li>'+e(t)+'</li>'});h+='</ul>'}
 return h+'</div>'}
function jnav(s){var pv=ST[s.n-2],nx=ST[s.n];
 return '<div class="nav2 gnav">'+(pv?'<button class="btn alt" data-nav="-1" aria-label="Previous stop: '+e(pv.label)+'">← Previous: '+e(pv.label)+'</button>':'')+(nx?'<button class="btn" data-nav="1" aria-label="Next stop: '+e(nx.label)+'">Next: '+e(nx.label)+' →</button>':'')+'</div><div class="nav2 gnav"><button class="btn alt" data-trace="toggle" aria-pressed="'+trace+'">'+(trace?'Stop Tracing':'Trace the Journey from Here')+'</button><button class="btn alt" data-reset="1">The Whole Journey</button></div>'}
function stageList(){var h='<ul class="rlist">';M.phases.forEach(function(p,i){var n=regStops(p.id).length;h+='<li><button class="btn alt rbtn" data-stage="'+p.id+'" aria-pressed="'+(curStage()===p.id)+'"><i style="background:'+p.color+'"></i><span><b>'+(i+1)+'. '+e(p.name)+'</b> <small>'+e(p.sub)+' · '+n+' stops</small></span></button></li>'});return h+'</ul>'}
function jpanel(){var el=document.getElementById('panel');
 if(cur){el.innerHTML=jcard(cur)+jnav(cur);return}
 if(stg){var p=PH[stg],i=stIdx(stg),rs=regStops(stg),pv=M.phases[i-1],nx=M.phases[i+1],h='<div class="chead"><span class="pill" style="background:'+p.color+'">'+e(p.name)+'</span></div><h3 tabindex="-1">'+e(p.name)+'</h3><p class="sub">'+e(p.sub)+' · '+rs.length+' stops</p><dl class="facts">';
  h+=fact('Where in the Journey','Stage '+(i+1)+' of '+M.phases.length+' · Stops '+rs[0].n+'–'+rs[rs.length-1].n+' of '+ST.length)+'<dt>Stops in This Stage</dt><dd><ul class="plist">';
  rs.forEach(function(s){h+='<li><button class="btn alt" data-gop="'+s.id+'"><span>'+s.n+'. '+e(s.label)+'</span>'+rtag(s)+'</button></li>'});
  h+='</ul></dd>'+fact('What Changes in This Stage',e(M.stages[stg].change))+fact('Where in Scripture',e(recRange(stRefs(stg))))+'</dl><p class="orient">A stage is a way of grouping the journey. It is not a territory, and the map draws no border around it. Select any stop to read about it.</p>';
  h+='<div class="nav2 gnav">'+(pv?'<button class="btn alt" data-stage="'+pv.id+'">← '+e(pv.name)+'</button>':'')+(nx?'<button class="btn" data-stage="'+nx.id+'">'+e(nx.name)+' →</button>':'')+'</div><div class="nav2 gnav"><button class="btn alt" data-gop="'+rs[0].id+'" data-trace="start">Trace the Journey from Stop '+rs[0].n+'</button><button class="btn alt" data-reset="1">The Whole Journey</button></div>';
  el.innerHTML=h;return}
 el.innerHTML='<h3 tabindex="-1">Follow the Journey</h3><p class="sub">'+ST.length+' stops · '+M.phases.length+' stages</p><p>Follow Israel from Egypt, through the wilderness, east of the Jordan, and into the Land.</p><p><button class="btn" data-trace="start">Begin in Egypt</button></p><p>Or find a particular stop: choose a stage below, tap any marker, or choose any stop from the list under the map.</p>'+stageList()}
function stageSel(id,fromList){stg=id;cur=null;trace=false;view=regView(id);chips();timeline();draw();panel();seq();try{history.replaceState(null,'','#'+M.id)}catch(x){}focusCard();jsay('Stage '+(stIdx(id)+1)+' of '+M.phases.length+', '+PH[id].name+'.');if(window.innerWidth<=900)document.querySelector('.mapbox').scrollIntoView({block:'start'});else if(fromList)document.getElementById('map').scrollIntoView()}
function traceBtn(m,id){if(m==='start'){trace=true;jsay('Tracing the Journey.');select(id||ST[0].id,'map');return}
 if(trace){trace=false;chips();draw();panel();seq();focusCard();jsay('Tracing stopped.');return}
 trace=true;jsay('Tracing the Journey.');if(cur)select(cur.id,false);else select(ST[0].id,'map')}
/* David: story-map architecture (Story Part > Place > Event > Narrative Context > Scripture). Used only by maps flagged story.
   Two independent systems sit beside it: story layers (hidden{}: which parts are visible) and Map View (view: which area is enlarged). */
var SLEG='<b>How to Read the Story Map</b><ul class="rr"><li><b>Numbers</b> are the order of the places in the atlas’s story sequence. They are not dates.</li><li><b>Marker color</b> is the story part. Explore the Story shows or hides the parts; Map View enlarges an area and never changes which parts are shown.</li><li><b>Solid line</b>: a leg between two places the text names (both Named). <b>Dashed line</b>: a leg that starts or ends at a place the map has placed (Shown by the context or Inferred).</li><li>A line takes the color of the part it arrives in, and its arrow shows the direction of the sequence. Lines show the story order, not exact roads, and connecting two displayed places does not claim that Scripture gives a direct, uninterrupted journey between them.</li><li>A marker’s placement is governed by its tag: Named, Shown by the context, or Inferred.</li><li>Where places lie close together, a marker is moved aside and a small dot with a thin line shows the true spot. With Show Modern Locations on, today’s names appear beside the markers as an aid to finding the place, not as a claim about the exact site.</li></ul>';
function HN(){return M.hero||'David'}
function UN(){return M.unit||'place'}
function UP(n){return n+' '+UN()+(n===1?'':'s')}
function UC(){var u=UN();return u.charAt(0).toUpperCase()+u.slice(1)}
var MLEG='<b>How to Read the Ministry Map</b><ul class="rr"><li><b>Numbers</b> are the textual order of the scenes the atlas selects. They are not dates.</li><li><b>Marker color</b> is the ministry part. The four parts belong to three larger movements: Elijah (Drought and Carmel; Flight and Horeb), the Transition (Elisha Called, Elijah Taken) and Elisha (The Ministry of Elisha). Ministry Focus on every card names the movement in words.</li><li><b>Repeated places.</b> A geographic place may appear more than once in the ministry sequence when different biblical scenes occur there. The atlas uses one marker with a scene count while keeping the scenes separately addressable. Jezreel, Bethel and Jericho each appear twice.</li><li><b>Ministry Focus</b> may differ within a ministry part: the Naboth scene at Jezreel belongs to the part between Elisha’s call and Elijah’s taking up, and its focus is Elijah.</li><li><b>Explore the Ministries</b> shows or hides ministry parts. <b>Map View</b> changes the geographic scale and never changes which parts are shown.</li><li><b>Solid line</b>: a leg between two places the text names (both Named). <b>Dashed line</b>: a leg that starts or ends at a place the map has placed (Shown by the context or Inferred).</li><li>A line takes the color of the part it arrives in, and its arrow shows the direction of the sequence. Lines show the atlas’s sequence, not exact ancient roads. Connecting two scenes does not mean Scripture records a direct, uninterrupted journey between them.</li><li>A marker’s placement is governed by its tag: Named, Shown by the context, or Inferred. Where a marker is not Named, it is an atlas placement. A Named place does not automatically mean its exact site is fixed.</li><li>Where places lie close together, a marker is moved aside and a small dot with a thin line shows the true spot. With Show Modern Locations on, today’s names appear beside the markers as an aid to finding the place, not as a claim about the exact site.</li></ul>';
var MG={'Elijah':'Elijah','Transition':'Transition: Elijah → Elisha','Elisha':'Elisha'};
function mgrp(id){return M.mgroups?M.mgroups[id]:''}
function mfoc(id){var g=mgrp(id);return MG[g]||g}
function mfs(s){return (M.mover&&M.mover[s.id])||mfoc(s.ph)}
function sRep(s){var p=PL[s.pk];return !!p&&p.stops.length>1}
function sShort(s){return sRep(s)?s.label:s.label.split(':')[0]}
function sScene(s){var q=s.label.split(': ')[1]||s.label;return q.charAt(0).toUpperCase()+q.slice(1)}
var RLEG='<b>How to Read the Story Map</b><ul class="rr"><li><b>Numbers</b> are the order of the scenes in the atlas’s story sequence. They are not dates.</li><li><b>Marker color</b> is the story part. Explore the Story shows or hides the parts; Map View enlarges an area and never changes which parts are shown.</li><li>The story makes one large movement, from Moab back to Bethlehem, and its last three scenes stay in the setting of Bethlehem. Bethlehem is the geographic anchor for scenes 3, 4 and 5. The atlas uses one marker, which shows the first number and a count (×3), because Scripture does not fix separate locations for all three settings. Each scene has its own card.</li><li><b>Solid line</b>: a leg between two places the text names (both Named). <b>Dashed line</b>: a leg that starts or ends at a place the map has placed (Shown by the context or Inferred).</li><li>A line takes the color of the part it arrives in, and its arrow shows the direction of the sequence. Lines show the atlas’s story order. They do not claim to reproduce every movement of the people in the story, or an exact ancient road.</li><li>A marker’s placement is governed by its tag: Named, Shown by the context, or Inferred. Where a place is not Named, the marker is a map placement and does not establish the ancient site.</li><li>With Show Modern Locations on, today’s names appear beside the markers as an aid to finding the place, not as a claim about the exact site.</li></ul>';
function slg(){if(M.min)return MLEG;if(M.hero==='Ruth')return RLEG;if(M.hero!=='Samson')return SLEG;return '<b>How to Read the Story Map</b><ul class="rr"><li><b>Numbers</b> are the order of the scenes in the atlas’s story sequence. They are not dates.</li><li><b>Marker color</b> is the story part. Explore the Story shows or hides the parts; Map View enlarges an area and never changes which parts are shown.</li><li>A place can appear in more than one scene. Gaza is the setting of scenes 5 and 7: its marker shows the first number and a count (×2), and each scene has its own card.</li><li><b>Solid line</b>: a leg between two places the text names (both Named). <b>Dashed line</b>: a leg that starts or ends at a place the map has placed (Shown by the context or Inferred).</li><li>A line takes the color of the part it arrives in, and its arrow shows the direction of the sequence. Lines show the story order, not exact roads, and connecting two displayed places does not claim that Scripture gives a direct, uninterrupted journey between them.</li><li>A marker’s placement is governed by its tag: Named, Shown by the context, or Inferred. Where a place is Inferred, the marker does not establish the ancient site.</li><li>Where places lie close together, a marker is moved aside and a small dot with a thin line shows the true spot. With Show Modern Locations on, today’s names appear beside the markers as an aid to finding the place, not as a claim about the exact site.</li></ul>'}
function sCur(){return cur?cur.ph:stg}
function sUnforce(){Object.keys(forced).forEach(function(k){if(!(cur&&cur.ph===k))hidden[k]=true});forced={}}
function slink(s,print){return print?e(sShort(s)):'<button class="lnk" data-gop="'+s.id+'">'+e(sShort(s))+'</button>'}
function sPartList(){var h='<ul class="rlist">';M.phases.forEach(function(p,i){var n=regStops(p.id).length;if(M.min&&(i===0||mgrp(M.phases[i-1].id)!==mgrp(p.id)))h+='<li class="pgl">'+e(mfoc(p.id))+'</li>';h+='<li><button class="btn alt rbtn" data-part="'+p.id+'"'+(sCur()===p.id?' aria-current="true"':'')+'><i style="background:'+p.color+'"></i><span><b>'+(i+1)+'. '+e(p.name)+'</b> <small>'+e(p.sub)+' · '+UP(n)+'</small></span></button></li>'});return h+'</ul>'}
function scard(s,print){var c=s.card,p=PH[s.ph],pv=ST[s.n-2],nx=ST[s.n],rs=regStops(s.ph),pi=rs.indexOf(s)+1,hn=HN(),ppl=M.min?c.persons:c.persons.filter(function(x){return x!==hn}),pl=PL[s.pk],rep=pl.stops.length>1,ri=pl.stops.indexOf(s)+1;
 var h='<div class="gcard jcard scard'+(print?' jp':'')+'" id="v-'+s.id+(print?'-p':'')+'">'+(print&&M.min?'<div class="opn">':'')+'<div class="chead"><span class="pill" style="background:'+p.color+'">'+e(p.name)+'</span>'+rtag(s)+(M.min?'<span class="pill foc">'+e(mfs(s))+'</span>':'')+'<span class="step">'+UC()+' '+s.n+' of '+ST.length+'</span></div>';
 h+='<h3 tabindex="-1" id="ct-'+s.id+(print?'-p':'')+'">'+e(s.label)+'</h3><p class="sub">'+e(LOC[s.loc][1])+'</p>';
 if(follow&&!print)h+='<p class="trl">'+(M.min?'Following the Ministries':'Following the Story')+': the current part is bright and the other parts are dimmed. The parts you chose to show or hide are kept.</p>';
 h+='<dl class="facts">'+(M.min?fact('Ministry Focus',e(mfs(s))):'')+fact(M.min?'Ministry Part':'Story Part',e(p.name)+' · '+UN()+' '+pi+' of '+rs.length+' in this part'+(print?'':' <button class="lnk" data-part="'+s.ph+'">About this '+(M.min?'ministry':'story')+' part</button>'));
 if(print&&M.min)h+='</dl></div><dl class="facts">';
 if(rep){h+=fact('Place',e(pl.name))+fact('Scene',e(sScene(s))+' · scene '+ri+' of '+pl.stops.length+' at this place');h+=fact('Same Place, Other '+(pl.stops.length>2?'Scenes':'Scene'),pl.stops.filter(function(x){return x!==s}).map(function(x){return slink(x,print)}).join(' · '))}
 h+=fact('Where',e(c.where));
 if(pv)h+=fact(M.pn?'Previous Scene':hn+' Comes From',slink(pv,print));
 if(nx)h+=fact(M.pn?'Next Scene':hn+' Goes Next',slink(nx,print));
 h+=fact('What Happens Here',e(s.happens));
 if(ppl.length)h+=fact('People',(M.hero?ppl.map(function(x){return x.charAt(0).toUpperCase()+x.slice(1)}):c.persons).map(e).join(', '));
 var nr=c.narr||c.david;if(nr)h+=fact(M.min?'In the Ministry':'In '+hn+'’s Story',e(nr));
 h+=fact('Key Passages',s.passages.map(function(q){return e(q.ref)}).join(' · '));
 if(nowOn||print)h+='<dt>Modern Location</dt><dd>'+e(s.now)+' <span class="muted">(an orientation aid, not an exact identification)</span></dd>';
 h+='</dl><p class="orient">'+(M.min?'Ministry Focus, Ministry Part, Where, ':'Story Part, Where, ')+(M.pn?'Previous Scene and Next Scene':hn+' Comes From and '+hn+' Goes Next')+' are the map’s orientation'+(M.pn?': they follow the atlas’s '+(M.min?'':'story ')+'sequence and do not claim that '+(M.min?'a prophet travels directly':hn+' travels')+' from one scene to the next, or that a road joins them':M.hero?': they follow the atlas’s story sequence and do not claim a direct journey or an ancient road':'')+'. What Happens Here, People, In '+(M.min?'the Ministry':hn+'’s Story')+' and the passages come from the text.'+(rep?' A place that appears in more than one scene has a separate card for each scene.':'')+'</p><h4>Read the Passage</h4>';
 s.passages.forEach(function(q){h+=pass(q,s.passages.length===1||print)});
 if(s.silent.length){h+='<h4>What Scripture does not say</h4><ul class="silent">';s.silent.forEach(function(t){h+='<li>'+e(t)+'</li>'});h+='</ul>'}
 return h+'</div>'}
function snav(s){var pv=ST[s.n-2],nx=ST[s.n],h='<div class="nav2 gnav">';
 if(follow)return h+(pv?'<button class="btn alt" data-nav="-1" aria-label="Previous '+UN()+': '+e(sShort(pv))+'">← Previous'+(M.pn?' Scene':'')+': '+e(sShort(pv))+'</button>':'')+(nx?'<button class="btn" data-nav="1" aria-label="Next '+UN()+': '+e(sShort(nx))+'">Next'+(M.pn?' Scene':'')+': '+e(sShort(nx))+' →</button>':'')+'</div><div class="nav2 gnav"><button class="btn alt" data-follow="stop">Stop Following</button><button class="btn alt" data-reset="1">Back to the whole map</button></div>';
 return h+'<button class="btn" data-follow="start" data-gop="'+s.id+'">'+(M.min?'Follow the Ministries from Here':'Follow the Story from Here')+'</button><button class="btn alt" data-reset="1">Back to the whole map</button></div>'}
function spanel(){var el=document.getElementById('panel');
 if(cur){el.innerHTML=scard(cur)+snav(cur);return}
 if(stg){var p=PH[stg],i=stIdx(stg),rs=regStops(stg),pv=M.phases[i-1],nx=M.phases[i+1],S=M.stages[stg],out=rs.filter(function(s){return !inView(view,X(s.lon),Y(s.lat))}).length;
  var h='<div class="chead"><span class="pill" style="background:'+p.color+'">'+e(p.name)+'</span>'+(M.min?'<span class="pill foc">'+e(mfoc(stg))+'</span>':'')+'</div><h3 tabindex="-1">'+e(p.name)+'</h3><p class="sub">'+(M.min?'Ministry part ':'Story part ')+(i+1)+' of '+M.phases.length+' · '+UP(rs.length)+'</p><dl class="facts">';
  h+=(M.min?fact('Ministry Focus',e(mfoc(stg))):'')+fact(M.min?'Where in the Ministries':'Where in '+HN()+'’s Story',e(S.where))+'<dt>'+UC()+'s in This Part</dt><dd><ul class="plist">';
  rs.forEach(function(s){h+='<li><button class="btn alt" data-gop="'+s.id+'"><span>'+s.n+'. '+e(sShort(s))+'</span>'+rtag(s)+'</button></li>'});
  h+='</ul></dd>';if(S.geo)h+=fact('Geographic Setting',e(S.geo));if(S.change)h+=fact('What Changes in This Part',e(S.change));
  h+=fact('Where in Scripture',e(recRange(stRefs(stg))))+'</dl><p class="orient">'+(M.min?'A ministry part is a way of grouping the scenes this map shows. It belongs to the larger movement named in Ministry Focus.':'A story part is a way of grouping the places this map shows.')+' It is not a territory, and the map draws no border around it. Select any '+UN()+' to read about it.'+(out?' Some '+UN()+'s in this part are outside the current Map View; choose The whole map to see them all.':'')+'</p>';
  h+='<div class="nav2 gnav">'+(pv?'<button class="btn alt" data-part="'+pv.id+'">← '+e(pv.name)+'</button>':'')+(nx?'<button class="btn" data-part="'+nx.id+'">'+e(nx.name)+' →</button>':'')+'</div><div class="nav2 gnav"><button class="btn" data-follow="start" data-gop="'+rs[0].id+'">Start This Part</button><button class="btn alt" data-reset="1">Back to the whole map</button></div>';
  el.innerHTML=h;return}
 if(M.min){el.innerHTML='<h3 tabindex="-1">Follow the Ministries</h3><p class="sub">'+ST.length+' scenes · '+PLK.length+' places · '+M.phases.length+' ministry parts</p><p>'+e(M.startp)+'</p><p><button class="btn" data-gop="'+ST[0].id+'">'+e(M.begin)+'</button> <button class="btn alt" data-follow="start">Follow the Ministries</button></p><p class="orient">Follow the Ministries steps through the '+ST.length+' scenes in order, one at a time, and you choose when to move on. Every card names its Ministry Focus: Elijah, Transition: Elijah → Elisha, or Elisha.</p><p>Or choose a ministry part below, tap any marker, or choose any scene from The Ministries in Order under the map. Explore the Ministries, above the map, shows or hides ministry parts; Map View changes only the area enlarged.</p>'+sPartList();return}
 var f=ST[0];var rp=PLK.some(function(k){return PL[k].stops.length>1});el.innerHTML='<h3 tabindex="-1">Follow '+HN()+'’s Story</h3><p class="sub">'+ST.length+' '+UN()+'s · '+M.phases.length+' story parts</p><p>'+e(M.startp||'Follow David from Bethlehem and the Valley of Elah, through the places connected with Saul’s pursuit, to Hebron and Jerusalem.')+'</p><p><button class="btn" data-gop="'+f.id+'">'+(M.begin?e(M.begin):'Begin at '+e(sShort(f)))+'</button> <button class="btn alt" data-follow="start">Follow the Story</button></p><p class="orient">Follow the Story steps through the '+UN()+'s in order, one at a time, and you choose when to move on.'+(rp?' A place that appears in more than one scene has a card for each scene.':'')+'</p><p>Or choose a story part below, tap any marker, or choose any '+UN()+' from The Story in Order under the map. Explore the Story, above the map, shows or hides parts of the story; Map View changes only the area enlarged.</p>'+sPartList()}
function partSel(id,fromList){if(follow){follow=false;sUnforce()}stg=id;cur=null;if(hidden[id])hidden[id]=false;chips();timeline();draw();panel();seq();try{history.replaceState(null,'','#'+M.id)}catch(x){}focusCard();jsay((M.min?'Ministry part ':'Story part ')+(stIdx(id)+1)+' of '+M.phases.length+', '+PH[id].name+'.'+(M.min?' Ministry Focus: '+mfoc(id)+'.':''));if(window.innerWidth<=900)document.querySelector('.mapbox').scrollIntoView({block:'start'});else if(fromList)document.getElementById('map').scrollIntoView()}
function sFollow(m,id){if(m==='stop'){follow=false;sUnforce();chips();draw();panel();seq();focusCard();jsay('Following stopped.');return}
 follow=true;jsay(M.min?'Following the Ministries.':'Following the Story.');select(id||ST[0].id,id?true:'map')}
function sCtl(t){var d=t.dataset,sel=null,msg='';
 if(d.ph){hidden[d.ph]=!hidden[d.ph];delete forced[d.ph];sel='[data-ph="'+d.ph+'"]';msg=PH[d.ph].name+(hidden[d.ph]?' hidden.':' shown.')}
 else if(d.all!==undefined){M.phases.forEach(function(p){hidden[p.id]=d.all==='0'});forced={};sel='[data-all="'+d.all+'"]';msg=d.all==='0'?(M.min?'All ministry parts hidden.':'All parts of the story hidden.'):(M.min?'All ministry parts shown.':'All parts of the story shown.')}
 else if(d.view){view=d.view;sel='[data-view="'+d.view+'"]';msg='Map View: '+M.views[d.view][0]+'.'}
 else{nowOn=!nowOn;sel='[data-now]';msg=nowOn?'Modern locations shown.':'Modern locations hidden.'}
 chips();draw();if(d.now&&cur)panel();
 var b=document.querySelector(sel);if(b)b.focus({preventScroll:true});jsay(msg)}

/* Acts 11:19–26: passage geography (Textual Movement > Place/Region > Passage Role > Scripture). Used only by maps flagged pg.
   No routes, no marker numbers, no distance tool. Passage movements follow the verses; layers (hidden{}) show places by role; Map View (view) is independent. */
var PGTL='Where? On the map. What changes, verse by verse? Along this strip. The strip follows the order of the verses in Acts 11:19–26, not a route from city to city. Choose a movement to see what changes in it and the part each place plays.';
var PGSUB='Six places connected to Acts 11:19–26, listed in the order the passage first names them. This is textual order, not travel order. The markers carry no numbers because the passage gives no order among the six places. Choosing a place does not change the map beyond selecting it.';
var PGREL='<b>Related resource.</b> Looking for Paul’s broader journeys across Acts? <a href="paul-missionary-journeys.html">Open Paul’s Missionary Journeys.</a>';
var PGLEG='<b>How to Read the Acts Map</b><ul class="rr"><li>This map focuses on Acts 11:19–26 only. <b>Marker color</b> is the role a place plays in the passage, not a step in a journey. Explore the Passage shows or hides places by role.</li><li>Markers identify places and regions connected to this passage. They carry no numbers because the passage gives no order among the six places.</li><li>A place may be a destination, a place of origin, background, a sending location or an event location, and not every place has the same role. Cyrene, for example, is named as where some of the men were from, and the passage describes no event there.</li><li>The map draws <b>no route</b>, because the passage does not provide a complete itinerary. Geographic nearness does not establish travel order.</li><li>The strip above the map follows the verses, not a path between cities.</li><li><b>Map View</b> changes scale, not textual meaning. With Cyrene shows Cyrene beside the eastern Mediterranean places; it does not claim that anyone travelled to or from Cyrene by any route.</li><li><b>Named</b>, <b>Shown by the context</b> and <b>Inferred</b> mark how a marker is placed. Where a marker is not Named it is the atlas’s placement; Phenice and Cyprus are regions.</li><li>Modern labels are orientation aids and do not establish exact ancient sites.</li></ul>';
function pgOrder(){return ST.map(function(s,i){return {s:s,i:i,v:s.passages[0].vs[0].v}}).sort(function(a,b){return a.v-b.v||a.i-b.i}).map(function(o){return o.s})}
function pgsay(c){if(typeof c.says==='string')return fact('What the Passage Says',e(c.says));var h='<dt>What the Passage Says</dt><dd><ul class="evl pgsay">';c.says.forEach(function(x){h+='<li><b>'+e(x[0])+'</b> '+e(x[1])+'</li>'});return h+'</ul></dd>'}
function pgpills(s){var h='<span class="pill" style="background:'+PH[s.ph].color+'">'+e(PH[s.ph].name)+'</span>';(s.also||[]).forEach(function(a){h+='<span class="pill" style="background:'+PH[a].color+'">'+e(PH[a].name)+'</span>'});return h}
function pgcard(s,print){var c=s.card;
 var h='<div class="gcard pgcard'+(print?' jp':'')+'" id="v-'+s.id+'"><div class="chead">'+pgpills(s)+rtag(s)+'</div><h3 tabindex="-1" id="ct-'+s.id+'">'+e(s.label)+'</h3><p class="sub">'+e(LOC[s.loc][1])+'</p><dl class="facts">';
 h+=fact('Passage Role','<b>'+e(c.role)+'</b>')+fact('Where',e(c.where))+fact('Text Connection',e(c.text))+pgsay(c);
 if(c.persons&&c.persons.length)h+=fact('People',c.persons.map(e).join(', '));
 if(c.ctx)h+=fact('In Acts 11:19–26',e(c.ctx));
 if(nowOn||print)h+='<dt>Modern Location</dt><dd>'+e(s.now)+' <span class="muted">(an orientation aid, not an exact identification)</span></dd>';
 h+='</dl><p class="orient">Where is the map’s orientation. Passage Role, Text Connection, What the Passage Says and the passage itself come from the text.</p><h4>Read the Passage</h4>';
 s.passages.forEach(function(q){h+=pass(q,s.passages.length===1||print)});
 if(s.silent.length){h+='<h4>What Scripture does not say</h4><ul class="silent">';s.silent.forEach(function(x){h+='<li>'+e(x)+'</li>'});h+='</ul>'}
 return h+'</div>'}
function pgPlaceBtn(id,role){var s=stopById(id);return '<li><button class="btn alt" data-gop="'+id+'"><span><b>'+e(s.label)+'</b><small class="rl">'+e(role)+'</small></span>'+rtag(s)+'</button></li>'}
function pgmove(i,print){var v=M.moves[i],n=M.moves.length,out=v.places.filter(function(q){var s=stopById(q.id);return !inView(view,s.x,s.y)});
 var h='<div class="gcard pgmove'+(print?' jp':'')+'" id="mv-'+i+'">'+(follow&&!print?'<p class="stepline">Following the Passage · step '+(i+1)+' of '+n+'</p>':'')+'<div class="chead"><span class="pill" style="background:#e8e8e0">Passage movement '+(i+1)+' of '+n+'</span></div><h3 tabindex="-1">'+e(v.title)+'</h3><p class="sub">'+e(v.ref)+' · '+v.places.length+' places</p><dl class="facts">';
 h+=fact('What Changes',e(v.change));
 if(print){h+='<dt>Places in This Movement</dt><dd><ul class="evl">';v.places.forEach(function(q){h+='<li><b>'+e(stopById(q.id).label)+'</b>: '+e(q.role)+'</li>'});h+='</ul></dd>'}
 else{h+='<dt>Places in This Movement</dt><dd><ul class="plist">';v.places.forEach(function(q){h+=pgPlaceBtn(q.id,q.role)});h+='</ul></dd>'}
 h+=fact('Where in Scripture',e(v.ref))+'</dl><h4>Read the Passage</h4>'+pass({ref:v.ref,vs:v.vs},true);
 h+='<h4>What this movement does not say</h4><ul class="silent">';v.silent.forEach(function(x){h+='<li>'+e(x)+'</li>'});h+='</ul>';
 if(!print&&out.length)h+='<p class="orient">'+out.map(function(q){return e(stopById(q.id).label)}).join(' and ')+' lie'+(out.length===1?'s':'')+' outside the current Map View. Choose With Cyrene to see '+(out.length===1?'it':'them')+'.</p>';
 if(!print)h+='<p class="orient">This is a step through the verses of the passage, not a route between places. Select any place above to read about it.</p>';
 return h+'</div>'}
function pgmnav(i){var n=M.moves.length,pv=M.moves[i-1],nx=M.moves[i+1];
 return '<div class="nav2 gnav">'+(pv?'<button class="btn alt" data-mv="'+(i-1)+'" aria-label="Previous movement: '+e(pv.title)+'">← '+e(pv.title)+'</button>':'')+(nx?'<button class="btn" data-mv="'+(i+1)+'" aria-label="Next movement: '+e(nx.title)+'">'+e(nx.title)+' →</button>':'')+'</div><div class="nav2 gnav">'+(follow?'<button class="btn alt" data-mvstop="1">Stop Following</button>':'')+'<button class="btn alt" data-reset="1">Back to the whole map</button></div>'}
function pgMvList(){var h='<ul class="rlist">';M.moves.forEach(function(v,i){h+='<li><button class="btn alt rbtn" data-mv="'+i+'" aria-pressed="'+(mvi===i)+'"><span><b>'+(i+1)+'. '+e(v.title)+'</b> <small>'+e(v.ref)+'</small></span></button></li>'});return h+'</ul>'}
function pgpanel(){var el=document.getElementById('panel');
 if(cur){var mv=mvi!==null?M.moves[mvi]:null;el.innerHTML=pgcard(cur)+'<div class="nav2 gnav">'+(mv?'<button class="btn alt" data-mv="'+mvi+'">← Back to “'+e(mv.title)+'”</button>':'')+'<button class="btn alt" data-reset="1">Back to the whole map</button></div>';return}
 if(mvi!==null){el.innerHTML=pgmove(mvi)+pgmnav(mvi);return}
 el.innerHTML='<h3 tabindex="-1">Explore Acts 11:19–26</h3><p class="sub">'+ST.length+' places · '+M.moves.length+' passage movements</p><p>Acts 11:19–26 names six places and states certain movements. It does not give a route among them. Choose a place to see the part it plays in the passage, or follow the passage verse by verse.</p><p><button class="btn" data-mv="0">Begin with Verse 19</button> <button class="btn alt" data-mv="0" data-mvf="1">Follow the Passage</button></p><p class="orient">Follow the Passage steps through the four movements of the text in order, one at a time, and you choose when to move on. Each movement says what changes in the passage and the part each place plays in it. It is a path through the verses, not a route between places.</p><p>Or tap any marker, or choose a place under Places in the Passage below the map. Explore the Passage, above the map, shows or hides places by role; Map View changes only the scale.</p><h4>The passage in four movements</h4>'+pgMvList()}
function pgSeq(){var h='<ul class="seq pgseq">';pgOrder().forEach(function(s){var r=s.card.rs;h+='<li><button style="--c:'+PH[s.ph].color+'" data-go="'+s.id+'" aria-pressed="'+(cur===s)+'"><span class="pgn"><b>'+e(s.label)+'</b><small>'+e(r.charAt(0).toUpperCase()+r.slice(1))+' · '+e(s.card.text)+'</small></span><span class="q">'+LOC[s.loc][0]+'</span></button></li>'});document.getElementById('seq').innerHTML=h+'</ul>'}
function mvSel(i,sf){if(sf)follow=true;mvi=i;cur=null;M.moves[i].places.forEach(function(q){var s=stopById(q.id);if(!visible(s))hidden[s.ph]=false});chips();timeline();draw();panel();seq();try{history.replaceState(null,'','#'+M.id)}catch(x){}focusCard();jsay((follow?'Following the Passage. ':'')+'Passage movement '+(i+1)+' of '+M.moves.length+', '+M.moves[i].title+', '+M.moves[i].ref+'.');if(window.innerWidth<=900)document.querySelector('.mapbox').scrollIntoView({block:'start'})}
function mvStop(){follow=false;panel();focusCard();jsay('Following stopped.')}
function pgCtl(t){var d=t.dataset,sel=null,msg='';
 if(d.ph){hidden[d.ph]=!hidden[d.ph];sel='[data-ph="'+d.ph+'"]';msg=PH[d.ph].name+(hidden[d.ph]?' hidden.':' shown.')}
 else if(d.all!==undefined){M.phases.forEach(function(p){hidden[p.id]=d.all==='0'});sel='[data-all="'+d.all+'"]';msg=d.all==='0'?'All places hidden.':'All places shown.'}
 else if(d.view){view=d.view;sel='[data-view="'+d.view+'"]';msg='Map View: '+M.views[d.view][0]+'.'}
 else{nowOn=!nowOn;sel='[data-now]';msg=nowOn?'Modern locations shown.':'Modern locations hidden.'}
 chips();draw();if(d.now||d.view)panel();
 var b=document.querySelector(sel);if(b)b.focus({preventScroll:true});jsay(msg)}
function pgPrint(){var h='<div id="printmap"></div><div class="jpst sjp"><h3>The passage in four movements</h3><p>The movements follow the verses of Acts 11:19–26, not a route between places.</p></div>';
 M.moves.forEach(function(v,i){h+='<div class="jpst pgmvp">'+pgmove(i,true)+'</div>'});
 h+='<div class="jpst sjp"><h3>Places in the Passage</h3><p>Six places connected to Acts 11:19–26, listed in the order the passage first names them. This is textual order, not travel order.</p></div>';
 pgOrder().forEach(function(s){h+=pgcard(s,true)});return h}
function prepPrint(){if(!M||!(M.journey||M.story||M.pg))return;var pm=document.getElementById('printmap');if(!pm)return;var sv=[view,cur,stg,trace,hidden,follow];view='whole';cur=null;stg=null;trace=false;hidden={};follow=false;draw();var c=document.getElementById('svg').cloneNode(true);c.removeAttribute('id');pm.innerHTML='';pm.appendChild(c);var lg=document.createElement('div');lg.className='jlegp';lg.innerHTML=M.pg?PGLEG:M.story?slg():JLEG;pm.appendChild(lg);view=sv[0];cur=sv[1];stg=sv[2];trace=sv[3];hidden=sv[4];follow=sv[5];draw()}
function panel(){var el=document.getElementById('panel');if(M.pg){pgpanel();return}if(M.story){spanel();return}if(M.journey){jpanel();return}if(M.regional){rpanel();return}
 if(M.guided){if(!cur){el.innerHTML='<h3 tabindex="-1">Follow the Biblical Story</h3><p class="sub">'+ST.length+' stops · '+e(M.span)+'</p><p>See how the Land sits among the major powers encountered throughout the biblical record.</p>'+stepline()+'<p><button class="btn" data-go="'+ST[0].id+'">Start with the Land</button></p><p class="orient">You can also tap any marker or any power above to go straight to it.</p>'}else el.innerHTML=card(cur)+gnav(cur);return}
 if(!cur){var f=ST[0],l=ST[ST.length-1];el.innerHTML='<h3>Start Anywhere</h3><p class="sub">'+ST.length+' stops on this map.</p><p>'+e(M.intro)+'</p><p>Tap a marker on the map, or choose a stop from the list below it. Each stop shows what happens there, the passage in the KJV, and what Scripture does not say about it.</p><p><button class="btn" data-go="'+f.id+'">Begin at '+e(f.label)+'</button> <button class="btn alt" data-go="'+l.id+'">Go to '+e(l.label)+'</button></p>';return}
 var pl=PL[cur.pk],i=cur.n-1,h='<h3>'+e(pl.name)+'</h3><p class="sub">'+(pl.stops.length>1?pl.stops.length+' stops here; the one you chose is open.':'Stop '+cur.n+' of '+ST.length)+'</p>';
 pl.stops.forEach(function(s){h+=visit(s,s===cur)});
 h+='<div class="nav2"><button class="btn alt" data-nav="-1"'+(i<1?' disabled':'')+'>← Previous stop</button><button class="btn alt" data-nav="1"'+(i>=ST.length-1?' disabled':'')+'>Next stop →</button></div>';
 el.innerHTML=h}
function svgEl(n,a,t){var x=document.createElementNS(NS,n);for(var k in a)x.setAttribute(k,a[k]);if(t!=null)x.textContent=t;return x}
function visible(s){if(M.pg&&s.also&&s.also.length)return !hidden[s.ph]||s.also.some(function(a){return !hidden[a]});return !hidden[s.ph]}
function dsp(t){var p=PL[t.pk];return {x:p.px,y:p.py,loc:t.loc,ph:t.ph,pk:t.pk,n:t.n}}
function foc(c){var q=cur?cur.ph:stg;return !q||q===c.ph}
var placed,VB;
function spread(s){var a=PLK.map(function(k){var p=PL[k];p.px=p.x;p.py=p.y;return p}).filter(function(p){return inView(view,p.x,p.y)&&PL[p.k].stops.some(visible)}),D0=33*s;
 for(var it=0;it<80;it++){var mv=false;for(var i=0;i<a.length;i++)for(var j=i+1;j<a.length;j++){var p=a[i],q=a[j],dx=q.px-p.px,dy=q.py-p.py,d=Math.sqrt(dx*dx+dy*dy);
  if(d<D0){if(d<0.01){dx=Math.cos(i+j);dy=Math.sin(i+j);d=1}var f=(D0-d)/2/d;p.px-=dx*f;p.py-=dy*f;q.px+=dx*f;q.py+=dy*f;mv=true}}if(!mv)break}}
function free(r){if(r[0]<VB[0]+2||r[2]>VB[0]+VB[2]-2||r[1]<VB[1]||r[3]>VB[1]+VB[3])return false;for(var i=0;i<placed.length;i++){var q=placed[i];if(r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1])return false}return true}
function draw(){placed=[];VB=VW(view);var G=M.geo;
 var svg=document.getElementById('svg'),b=VB;svg.setAttribute('viewBox',b.join(' '));svg.setAttribute('aria-label','Map: '+M.title);
 var cw=svg.clientWidth||440,s=b[2]/cw;svg.innerHTML='';spread(s);
 svg.appendChild(svgEl('rect',{x:0,y:0,width:PR.W,height:PR.H,fill:'#0e2a4a'}));
 svg.appendChild(svgEl('path',{d:G.land,fill:'#22395a','fill-rule':'evenodd',stroke:'#3a5780','stroke-width':1.2*s}));
 if(G.lakes)svg.appendChild(svgEl('path',{d:G.lakes,fill:'#0e2a4a',stroke:'#3a5780','stroke-width':1*s}));
 (M.lines||[]).forEach(function(l){if(hidden.F)return;var d='';l.p.forEach(function(q,i){d+=(i?'L':'M')+X(q[1])+','+Y(q[0])});svg.appendChild(svgEl('path',{d:d,fill:'none',stroke:'#4a78b0','stroke-width':1.6*s,'stroke-linecap':'round','stroke-linejoin':'round',opacity:.9}))});
 if(G.rivers)svg.appendChild(svgEl('path',{d:G.rivers,fill:'none',stroke:'#4a78b0','stroke-width':1.5*s,'stroke-linecap':'round'}));
 function lab(t,x,y,f,c,up){svg.appendChild(svgEl('text',{x:x,y:y,'font-size':f*s,fill:c,'font-style':up?'normal':'italic','letter-spacing':up?(1.5*s):0,'text-anchor':'middle','font-family':'Georgia,serif','pointer-events':'none'},t))}
 (D.labels[M.id]||[]).forEach(function(l){var sea=/Sea|Gulf/.test(l[0]);var x=X(l[1]),y=Y(l[2]);if(x<VB[0]||x>VB[0]+VB[2]||y<VB[1]||y>VB[1]+VB[3])return;lab(l[0],x,y,(l[3]||11)*(M.id==='lands'?1.4:1),sea?'#8fb2dd':'#7f9cc4',!sea&&l[0]===l[0].toUpperCase())});
 var anc={};(D.labels[M.id]||[]).forEach(function(l){anc[l[0].toUpperCase()]=1});
 if(nowOn)(G.countries||[]).forEach(function(c){if(anc[c.name.toUpperCase()])return;if(c.x<VB[0]||c.x>VB[0]+VB[2]||c.y<VB[1]||c.y>VB[1]+VB[3])return;var f=(M.id==='lands'?15:12)*s,w=c.name.length*f*.75/2+6*s,h=f*.7,y0=c.y,ys=[0,-1.6*f,1.6*f,-3.2*f,3.2*f],ok=false;
  for(var q=0;q<ys.length&&!ok;q++){var yy=y0+ys[q],hit=PLK.some(function(k){var p=PL[k];if(!p.stops.some(visible)||!inView(view,p.x,p.y))return false;return (c.x+w>p.px-30*s)&&(c.x-w<p.px+(nowOn?135:95)*s)&&Math.abs(p.py-yy)<h+24*s});if(!hit){ok=true;lab(c.name.toUpperCase(),c.x,yy,(M.id==='lands'?15:12),'#5fc4c4',true)}}});
 if(M.legs!==false){var seen={},legs=[];
  for(var i=1;i<ST.length;i++){var a=ST[i-1],c=ST[i];if(a.pk===c.pk||hidden[c.ph]||(M.story&&hidden[a.ph]))continue;a=dsp(a);c=dsp(c);a.pk=ST[i-1].pk;c.pk=ST[i].pk;var pk=[a.pk,c.pk].sort().join('|');seen[pk]=(seen[pk]||0);var k=seen[pk]++;legs.push([a,c,k])}
  legs.forEach(function(l){var a=l[0],c=l[1],k=l[2],dx=c.x-a.x,dy=c.y-a.y,L=Math.sqrt(dx*dx+dy*dy);if(L<0.5)return;
   var off=(k===0?0:(k%2?1:-1)*Math.ceil(k/2)*4.5*s),nx=-dy/L*off,ny=dx/L*off,mx=(a.x+c.x)/2+nx,my=(a.y+c.y)/2+ny;
   var col=PH[c.ph].color,dash=(a.loc!=='S'||c.loc!=='S')?(5*s)+' '+(4*s):'';
   var d='M'+a.x+','+a.y+' Q'+mx+','+my+' '+c.x+','+c.y;
   var lo=foc(c)?.95:.5,lw=foc(c)?3*s:1.7*s;if(M.journey&&trace&&cur){if(c.n<=cur.n){lo=.95;lw=(c.n===cur.n?4.4:3)*s}else{lo=.28;lw=1.7*s}}var pth=svgEl('path',{d:d,fill:'none',stroke:col,'stroke-width':lw,opacity:lo,'stroke-linecap':'round'});if(dash)pth.setAttribute('stroke-dasharray',dash);svg.appendChild(pth);
   if(L>34*s){var t=.5,bx=(1-t)*(1-t)*a.x+2*(1-t)*t*mx+t*t*c.x,by=(1-t)*(1-t)*a.y+2*(1-t)*t*my+t*t*c.y,tx=2*(1-t)*(mx-a.x)+2*t*(c.x-mx),ty=2*(1-t)*(my-a.y)+2*t*(c.y-my),tl=Math.sqrt(tx*tx+ty*ty)||1;tx/=tl;ty/=tl;var z=5*s;
    svg.appendChild(svgEl('path',{d:'M'+(bx+tx*z)+','+(by+ty*z)+' L'+(bx-tx*z-ty*z*.8)+','+(by-ty*z+tx*z*.8)+' L'+(bx-tx*z+ty*z*.8)+','+(by-ty*z-tx*z*.8)+'Z',fill:col}));if(M.journey)svg.lastChild.setAttribute('opacity',lo)}})}
 if(M.guided&&cur&&cur.ph!=='L'){var la=PL[ST[0].pk],sp=PL[cur.pk];svg.appendChild(svgEl('line',{x1:la.px,y1:la.py,x2:sp.px,y2:sp.py,stroke:PH[cur.ph].color,'stroke-width':2.6*s,'stroke-dasharray':(1*s)+' '+(7*s),'stroke-linecap':'round',opacity:.9,'pointer-events':'none'}))}
 var gs=[];
 PLK.forEach(function(k){var pl=PL[k],vs=pl.stops.filter(visible);if(!vs.length)return;if(!inView(view,pl.x,pl.y))return;
  var first=vs[0];
  var g=svgEl('g',{class:'mk',tabindex:0,role:'button','aria-label':pl.name+(M.story?', '+(vs.length>1?UN()+'s '+vs.map(function(x){return x.n}).reduce(function(a,b,i,r){return a+(i===r.length-1?' and ':', ')+b})+', '+LOC[vs[0].loc][0]+'. Select again to move between its scenes.':UN()+' '+vs[0].n+', '+LOC[vs[0].loc][0]):', stop'+(vs.length>1?'s ':' ')+vs.map(function(x){return x.n}).join(', ')),'data-pk':k});
  var sel=cur&&cur.pk===k;if(M.regional){var nbm=cur?nearby(cur):[],isN=nbm.some(function(n){return n.s===first}),dm=1;if(cur){if(!(sel||isN))dm=(reg&&first.ph===reg)?.65:.35}else if(reg&&first.ph!==reg)dm=.35;
  g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:21*s,fill:'transparent'}));if(dm<1)g.setAttribute('opacity',dm);
  if(reg&&!cur&&first.ph===reg)g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:16.5*s,fill:'none',stroke:'#d4af37','stroke-width':2.2*s,'stroke-dasharray':(4*s)+' '+(3*s)}));
  if(isN)g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:16*s,fill:'none',stroke:'#f7f7f2','stroke-width':1.6*s,'stroke-dasharray':(2.5*s)+' '+(3*s)}))}
  if(M.guided){g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:21*s,fill:'transparent'}));if(first.ph==='L')g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:16*s,fill:'none',stroke:'#d4af37','stroke-width':2.2*s,'stroke-dasharray':(4*s)+' '+(3*s)}));if(cur&&first.ph!==cur.ph&&first.ph!=='L')g.setAttribute('opacity',.42)}
  if(M.pg){g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:21*s,fill:'transparent'}));var inm=mvi!==null&&M.moves[mvi].places.some(function(q){return q.id===first.id});if(mvi!==null&&!inm)g.setAttribute('opacity',.4);if(inm&&!sel)g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:16.5*s,fill:'none',stroke:'#d4af37','stroke-width':2.2*s,'stroke-dasharray':(4*s)+' '+(3*s)}));g.setAttribute('aria-label',pl.name+', '+first.card.rs+', '+LOC[first.loc][0]+'. Select to read about it.');if(sel)g.setAttribute('aria-current','true')}
  if(M.story){var q0s=sCur();g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:21*s,fill:'transparent'}));if((follow||(stg&&!cur))&&q0s&&first.ph!==q0s)g.setAttribute('opacity',.45);if(sel)g.setAttribute('aria-current','true')}
  if(M.journey){var q0=cur?cur.ph:stg,dmj=1;g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:21*s,fill:'transparent'}));if(trace&&cur){if(first.n>cur.n)dmj=.45}else if(q0&&first.ph!==q0)dmj=.5;if(dmj<1)g.setAttribute('opacity',dmj)}
  if(Math.hypot(pl.px-pl.x,pl.py-pl.y)>4*s){g.appendChild(svgEl('line',{x1:pl.x,y1:pl.y,x2:pl.px,y2:pl.py,stroke:'#f7f7f2','stroke-width':1.2*s,opacity:.8}));g.appendChild(svgEl('circle',{cx:pl.x,cy:pl.y,r:2.6*s,fill:'#f7f7f2'}))}
  if(sel)g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:17*s,fill:'none',stroke:'#fff','stroke-width':2.2*s}));
  if(sel&&((M.journey&&trace)||(M.story&&follow)))g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:22.5*s,fill:'none',stroke:'#fff','stroke-width':1.6*s,'stroke-dasharray':(3*s)+' '+(3*s)}));
  g.appendChild(svgEl('circle',{class:'body',cx:pl.px,cy:pl.py,r:11*s,fill:PH[first.ph].color,stroke:'#0b1628','stroke-width':2*s}));
  if(M.pg)g.appendChild(svgEl('circle',{cx:pl.px,cy:pl.py,r:3.4*s,fill:'#0b1628',opacity:.6}));else g.appendChild(svgEl('text',{x:pl.px,y:pl.py+4*s,'text-anchor':'middle','font-size':(first.n>9?11:12)*s,'font-weight':700,fill:'#0b1628','font-family':'Arial,sans-serif'},first.n));
  if(vs.length>1){g.appendChild(svgEl('circle',{cx:pl.px+10*s,cy:pl.py-10*s,r:6.5*s,fill:'#0b1628',stroke:'#d4af37','stroke-width':1.2*s}));g.appendChild(svgEl('text',{x:pl.px+10*s,y:pl.y-7.4*s,'text-anchor':'middle','font-size':8.5*s,'font-weight':700,fill:'#d4af37','font-family':'Arial,sans-serif'},'×'+vs.length))}
  g.appendChild(svgEl('title',{},pl.name));
  g._lab=pl.name;g._pl=pl;g._sel=sel;g._now=first.now;
  svg.appendChild(g);gs.push(g)});
 labels(svg,gs,s)}
function labels(svg,gs,s){
 gs.forEach(function(g){var p=g._pl;placed.push([p.px-14*s,p.py-14*s,p.px+14*s,p.py+14*s])});
 gs.sort(function(a,b){return (b._sel?1:0)-(a._sel?1:0)});
 gs.forEach(function(g){var p=g._pl,fs=12.5*s,w=g._lab.length*fs*.6+4*s,h=fs*1.2,ok=false;
  var pos=[[p.px+15*s,0],[p.px-15*s-w,0],[p.px-w/2,17*s+h/2],[p.px-w/2,-17*s-h/2],[p.px+13*s,16*s+h/2],[p.px+13*s,-16*s-h/2],[p.px-13*s-w,16*s+h/2],[p.px-13*s-w,-16*s-h/2]];
  for(var i=0;i<pos.length;i++){var dy=pos[i][1],r=[pos[i][0],p.py+dy-h/2,pos[i][0]+w,p.py+dy+h/2];if(free(r)){placed.push(r);g.appendChild(svgEl('text',{x:pos[i][0],y:p.py+dy+4*s,'font-size':fs,'font-weight':700,fill:'#f7f7f2','font-family':'Arial,sans-serif','paint-order':'stroke',stroke:'#0b1628','stroke-width':3.4*s,'stroke-linejoin':'round','pointer-events':'none'},g._lab));ok=true;
    if(nowOn){var fs2=10.5*s,w2=g._now.length*fs2*.56+4*s,r2=[pos[i][0],p.py+dy+h/2+0.5*s,pos[i][0]+w2,p.py+dy+h/2+fs2*1.25];if(free(r2)){placed.push(r2);g.appendChild(svgEl('text',{x:pos[i][0],y:p.py+dy+h/2+fs2*.95,'font-size':fs2,fill:'#8fe0e0','font-style':'italic','font-family':'Georgia,serif','paint-order':'stroke',stroke:'#0b1628','stroke-width':3*s,'stroke-linejoin':'round','pointer-events':'none'},g._now))}}
    break}}})}

function miles(a,b){var R=3958.8,r=Math.PI/180,dl=(b.lat-a.lat)*r,dn=(b.lon-a.lon)*r,h=Math.sin(dl/2)*Math.sin(dl/2)+Math.cos(a.lat*r)*Math.cos(b.lat*r)*Math.sin(dn/2)*Math.sin(dn/2);return 2*R*Math.asin(Math.sqrt(h))}
function dround(m){if(m<0.5)return 'Less than 1 mi';var v=m<10?Math.max(1,Math.round(m)):Math.round(m/5)*5;return 'Approx. '+v+' mi'}
function stopById(id){for(var i=0;i<ST.length;i++)if(ST[i].id===id)return ST[i];return null}
function distOpts(sel){var h='<option value="">Choose a place…</option>';M.phases.forEach(function(p){h+='<optgroup label="'+e(p.name)+'">';regStops(p.id).forEach(function(s){h+='<option value="'+s.id+'"'+(sel===s.id?' selected':'')+'>'+e(s.label)+'</option>'});h+='</optgroup>'});return h}
function distMsg(){var a=stopById(dFrom),b=stopById(dTo);
 if(!a&&!b)return {t:'Choose two places to compare.',r:false};
 if(a&&!b)return {t:'Choose a second place (To) to see the distance.',r:false};
 if(!a&&b)return {t:'Choose a starting place (From) to see the distance.',r:false};
 if(a===b)return {t:'Choose two different places.',r:false};
 return {t:dround(miles(a,b))+' apart',r:true}}
function distUI(){var c=document.getElementById('distctl');if(!M.regional){c.hidden=true;c.innerHTML='';return}
 c.hidden=false;
 var h='<button class="chip dtog" data-dist="toggle" aria-expanded="'+dOpen+'" aria-controls="dist-body"><span class="chev" aria-hidden="true">'+(dOpen?'▾':'▸')+'</span>Distance Between Places</button>';
 h+='<div class="dbody" id="dist-body" role="group" aria-label="Distance Between Places"'+(dOpen?'':' hidden')+'><div class="drow"><div class="dfld"><label for="dist-from">From</label><select id="dist-from" data-dsel="from">'+distOpts(dFrom)+'</select></div><button class="chip dswap" data-dist="swap" aria-label="Swap places" title="Swap places"><span aria-hidden="true">⇄</span></button><div class="dfld"><label for="dist-to">To</label><select id="dist-to" data-dsel="to">'+distOpts(dTo)+'</select></div></div><p class="dres" id="dist-res" role="status" aria-live="polite"></p><p class="dnote">Straight-line distance between the locations as placed on this map. This is not an ancient road or travel route.</p></div>';
 c.innerHTML=h;distRes()}
function distRes(){var r=document.getElementById('dist-res');if(!r)return;var m=distMsg();r.textContent=m.t;r.classList.toggle('has',m.r)}
function distSet(){var f=document.getElementById('dist-from'),t=document.getElementById('dist-to');if(f)f.value=dFrom||'';if(t)t.value=dTo||''}
function distToggle(){dOpen=!dOpen;if(dOpen&&cur&&(!dFrom||dAuto)){dFrom=cur.id;dAuto=true;if(dTo===dFrom)dTo=null}distUI();var b=document.querySelector('.dtog');if(b)b.focus({preventScroll:true})}
function distSwap(){var x=dFrom;dFrom=dTo;dTo=x;dAuto=false;distSet();distRes()}
function chips(){
 if(M.pg){var pgc='<span class="lab lh">Explore the Passage</span><span class="lab">Show or hide places by the role they play in Acts 11:19–26.</span>';M.phases.forEach(function(p){pgc+='<button class="chip" data-ph="'+p.id+'" title="'+e(p.sub)+'" aria-pressed="'+!hidden[p.id]+'"><i style="background:'+p.color+'"></i>'+e(p.name)+'</button>'});pgc+='<button class="chip" data-all="1" aria-label="Show all places">Show All</button><button class="chip" data-all="0" aria-label="Hide all places">Hide All</button>';document.getElementById('phases').innerHTML=pgc;
  document.getElementById('nowctl').innerHTML='<button class="chip'+(nowOn?' on':'')+'" data-now="1" aria-pressed="'+nowOn+'">'+(nowOn?'Hide Modern Locations':'Show Modern Locations')+'</button>';
  var pgv='<span class="vlab">Map View <small>Map View changes geographic scale; it does not add a route or change what the passage says about a place.</small></span>';M.vkeys.forEach(function(v){pgv+='<button class="chip" data-view="'+v+'" aria-pressed="'+(v===view)+'">'+e(M.views[v][0])+'</button>'});document.getElementById('views').innerHTML=pgv;return}
 if(M.story){var mn=M.min,sg='<span class="lab lh">'+(mn?'Explore the Ministries':'Explore the Story')+'</span><span class="lab">'+(mn?'Show or hide parts of Elijah and Elisha’s mapped ministries.':'Show or hide parts of '+HN()+'’s story on the map.')+'</span>';var lgp='';M.phases.forEach(function(p){var ch='<button class="chip" data-ph="'+p.id+'" aria-pressed="'+!hidden[p.id]+'"><i style="background:'+p.color+'"></i>'+e(p.name)+'</button>';if(mn){var g=mgrp(p.id);if(g!==lgp){if(lgp)sg+='</span>';lgp=g;sg+='<span class="cgrp" role="group" aria-label="'+e(g)+'"><span class="mgl">'+e(g)+'</span>'}}sg+=ch});if(mn&&lgp)sg+='</span>';sg+='<button class="chip" data-all="1" aria-label="Show all '+(mn?'ministry parts':'parts of the story')+'">Show All</button><button class="chip" data-all="0" aria-label="Hide all '+(mn?'ministry parts':'parts of the story')+'">Hide All</button>';document.getElementById('phases').innerHTML=sg;
  document.getElementById('nowctl').innerHTML='<button class="chip'+(nowOn?' on':'')+'" data-now="1" aria-pressed="'+nowOn+'">'+(nowOn?'Hide Modern Locations':'Show Modern Locations')+'</button>';
  var sv='<span class="vlab">Map View <small>enlarges an area; it does not change which '+(M.min?'ministry parts':'parts of the story')+' are shown</small></span>';M.vkeys.forEach(function(v){sv+='<button class="chip" data-view="'+v+'" aria-pressed="'+(v===view)+'">'+e(M.views[v][0])+'</button>'});document.getElementById('views').innerHTML=sv;return}
 if(M.journey){var jg='<span class="lab">Follow the Journey: choose a stage</span>';M.phases.forEach(function(p,i){jg+='<button class="chip" data-stage="'+p.id+'" aria-pressed="'+(curStage()===p.id)+'"><i style="background:'+p.color+'"></i>'+(i+1)+'. '+e(p.name)+'</button>'});jg+='<button class="chip" data-trace="toggle" aria-pressed="'+trace+'">Trace the Journey</button><button class="chip" data-reset="1">The Whole Journey</button>';document.getElementById('phases').innerHTML=jg;
  document.getElementById('nowctl').innerHTML='<button class="chip'+(nowOn?' on':'')+'" data-now="1">'+(nowOn?'Hide Modern Locations':'Show Modern Locations')+'</button>';
  var jv='';M.vkeys.forEach(function(v){jv+='<button class="chip" data-view="'+v+'" aria-pressed="'+(v===view)+'">'+e(M.views[v][0])+'</button>'});document.getElementById('views').innerHTML=jv;return}
 if(M.regional){var rg='<span class="lab">Explore by Region</span>';M.phases.forEach(function(p){rg+='<button class="chip" data-region="'+p.id+'" aria-pressed="'+(reg===p.id)+'"><i style="background:'+p.color+'"></i>'+e(p.name)+'</button>'});rg+='<button class="chip" data-reset="1">Show All Places</button>';document.getElementById('phases').innerHTML=rg;
  document.getElementById('nowctl').innerHTML='<button class="chip'+(nowOn?' on':'')+'" data-now="1">'+(nowOn?'Hide Modern Locations':'Show Modern Locations')+'</button>';
  var vr='';M.vkeys.forEach(function(v){vr+='<button class="chip" data-view="'+v+'" aria-pressed="'+(v===view)+'">'+e(M.views[v][0])+'</button>'});document.getElementById('views').innerHTML=vr;return}
 if(M.guided){var g='<span class="lab">Explore the Powers</span>';M.phases.forEach(function(p,i){g+='<button class="chip" data-go="'+ST[i].id+'" aria-pressed="'+(!!cur&&cur.ph===p.id)+'"><i style="background:'+p.color+'"></i>'+e(p.name)+'</button>'});g+='<button class="chip" data-reset="1">Show All Powers</button>';document.getElementById('phases').innerHTML=g;
  document.getElementById('nowctl').innerHTML='<button class="chip'+(nowOn?' on':'')+'" data-now="1">'+(nowOn?'Hide Modern Locations':'Show Modern Locations')+'</button>';
  var vh='';M.vkeys.forEach(function(v){vh+='<button class="chip" data-view="'+v+'" aria-pressed="'+(v===view)+'">'+e(M.views[v][0])+'</button>'});document.getElementById('views').innerHTML=vh;return}
 var h='<span class="lab">Parts of the story (tap to hide or show)</span>';M.phases.forEach(function(p){h+='<button class="chip" data-ph="'+p.id+'" aria-pressed="'+!hidden[p.id]+'"><i style="background:'+p.color+'"></i>'+e(p.name)+'</button>'});h+='<button class="chip" data-all="1">Show all</button><button class="chip" data-all="0">Hide all</button>';document.getElementById('phases').innerHTML=h;
 document.getElementById('nowctl').innerHTML='<button class="chip" data-now="1" aria-pressed="'+nowOn+'">Then and Now: show today’s names</button>';
 h='';M.vkeys.forEach(function(v){h+='<button class="chip" data-view="'+v+'" aria-pressed="'+(v===view)+'">'+e(M.views[v][0])+'</button>'});document.getElementById('views').innerHTML=h}
function seq(){if(M.pg){pgSeq();return}if(M.regional||M.journey||M.story){var rh='';M.phases.forEach(function(p,pi){var rs=regStops(p.id),op=!!accOpen[p.id];if(M.min&&(pi===0||mgrp(M.phases[pi-1].id)!==mgrp(p.id)))rh+='<h3 class="seqgrp">'+e(mfoc(p.id))+'</h3>';rh+='<div class="racc"><'+(M.min?'h4':'h3')+' class="seqph"><button class="acc" data-acc="'+p.id+'" aria-expanded="'+op+'" aria-controls="rg-'+p.id+'"><span class="chev" aria-hidden="true">'+(op?'▾':'▸')+'</span><span class="ahead">'+e(p.name)+'<small>'+e(p.sub)+' · '+(M.journey?rs.length+' stops':M.story?UP(rs.length):rs.length+' '+(M.unit||'place')+'s')+'</small></span></button></'+(M.min?'h4':'h3')+'><button class="lnk" data-'+(M.story?'part':M.journey?'stage':'region')+'="'+p.id+'" data-from="list">'+(M.story?'About this '+(M.min?'ministry':'story')+' part':'Show this '+(M.journey?'stage':'region')+' on the map')+'</button><ul class="seq" id="rg-'+p.id+'"'+(op?'':' hidden')+'>';rs.forEach(function(s){rh+='<li><button style="--c:'+p.color+'" data-go="'+s.id+'" aria-pressed="'+(cur===s)+'"><span class="n">'+s.n+'</span><span>'+e(s.label)+'</span><span class="q">'+LOC[s.loc][0]+'</span></button></li>'});rh+='</ul></div>'});document.getElementById('seq').innerHTML=rh;return}
 var h='',last='';ST.forEach(function(s){if(s.ph!==last){last=s.ph;var p=PH[s.ph];h+='<div class="seqph">'+e(p.name)+'<small>'+e(p.sub)+'</small></div><ul class="seq">'}
 h+='<li><button style="--c:'+PH[s.ph].color+'" data-go="'+s.id+'" aria-pressed="'+(cur===s)+'"><span class="n">'+s.n+'</span><span>'+e(s.label)+'</span><span class="q">'+LOC[s.loc][0]+'</span></button></li>';
 var nx=ST[s.n];if(!nx||nx.ph!==s.ph)h+='</ul>'});document.getElementById('seq').innerHTML=h}
function maps(){var h='',gs=[],by={};D.maps.forEach(function(m){if(!by[m.group]){by[m.group]=[];gs.push(m.group)}by[m.group].push(m)});
 var SUB={'Lands and Empires':'The land and the powers around it','Routes into the Promised Land':'Egypt, Sinai and Canaan','Bible Story Maps':'Four stories on the land','The Book of Acts':'Antioch, Cyprus and the coast','The Seven Churches':'Patmos and Asia'};
 gs.forEach(function(g){h+='<div class="mgrp"><h3>'+e(g)+'</h3><small>'+e(SUB[g]||'')+'</small>';by[g].forEach(function(m){h+='<button class="chip" data-map="'+m.id+'" aria-pressed="'+(M&&M.id===m.id)+'">'+e(m.tab)+'</button>'});h+='</div>'});
 document.getElementById('maps').innerHTML=h}
function setMap(id,keep){M=MP[id];document.body.classList.toggle('jprint',!!(M.journey||M.story||M.pg));document.body.classList.toggle('sprint',!!M.story);document.body.classList.toggle('pmsamson',id==='samson');document.body.classList.toggle('pmruth',id==='ruth');document.body.classList.toggle('pmelijah',id==='elijah');document.body.classList.toggle('pmacts',!!M.pg);PR=M.geo.proj;ST=M.stops;PH={};M.phases.forEach(function(p){PH[p.id]=p});hidden={};accOpen={};dOpen=false;dFrom=null;dTo=null;dAuto=false;stg=null;trace=false;follow=false;forced={};mvi=null;cur=null;reg=null;view=M.start;PL={};PLK=[];
 ST.forEach(function(s){s.x=X(s.lon);s.y=Y(s.lat);var k=s.lat+','+s.lon;if(!PL[k]){PL[k]={k:k,x:s.x,y:s.y,name:s.label.split(/[:,]/)[0],stops:[]};PLK.push(k)}PL[k].stops.push(s);s.pk=k});
 document.getElementById('mtitle').textContent=M.title;document.getElementById('msub').textContent=M.sub;
 var mi=document.getElementById('mintro');mi.hidden=!(M.guided||M.regional||M.journey||M.story||M.pg);mi.textContent=(M.guided||M.regional||M.journey||M.story||M.pg)?M.intro:'';document.getElementById('map').classList.toggle('guided',!!M.guided);document.getElementById('map').classList.toggle('regional',!!(M.regional||M.journey||M.story||M.pg));document.getElementById('route').classList.toggle('regional',!!(M.regional||M.journey||M.story||M.pg));document.getElementById('map').classList.toggle('pg',!!M.pg);document.getElementById('route').classList.toggle('pg',!!M.pg);document.getElementById('map').classList.toggle('story',!!M.story);document.getElementById('route').classList.toggle('story',!!M.story);
 var pe0=document.getElementById('phases'),ve0=document.getElementById('views');if(M.pg){pe0.setAttribute('role','group');pe0.setAttribute('aria-label','Explore the Passage: show or hide places by the role they play in Acts 11:19–26');ve0.setAttribute('role','group');ve0.setAttribute('aria-label','Map View: choose the area enlarged')}else if(M.story){pe0.setAttribute('role','group');pe0.setAttribute('aria-label',M.min?'Explore the Ministries: show or hide parts of the mapped ministries':'Explore the Story: show or hide parts of '+HN()+'’s story');ve0.setAttribute('role','group');ve0.setAttribute('aria-label','Map View: choose the area enlarged')}else{['role','aria-label'].forEach(function(a){pe0.removeAttribute(a);ve0.removeAttribute(a)})}document.getElementById('map').classList.toggle('journey',!!M.journey);document.getElementById('route').classList.toggle('journey',!!M.journey);
 document.getElementById('rtitle').textContent=M.pg?'Places in the Passage':M.story?(M.min?'The Ministries in Order':'The Story in Order'):M.regional?'Places by Region':'The Stops in Order';document.getElementById('navroute').textContent=M.pg?'Places in the Passage':M.story?(M.min?'The Ministries in Order':'The Story in Order'):M.regional?'Places by Region':'Stops in Order';
 var ml=document.querySelector('.maplegend');if(!ml._o)ml._o=ml.innerHTML;ml.innerHTML=M.pg?PGLEG:M.story?slg():M.regional?'<b>Numbers</b> identify the markers on the map. They are not a route, an order or a date. Choose a region to see its places together; the other markers stay in place, dimmed. The selected place has a white ring and the places near it a dashed ring. Where places lie close together, a marker is moved aside and a small dot with a thin line shows the true spot.':M.journey?JLEG:M.guided?'<b>Numbers</b> are the order the powers enter the biblical story. The dashed gold ring marks the Land, which stays in view. When you choose a power, a dotted line shows its direction from the Land; it is not a road or a border. Where places lie close together, a marker is moved aside and a small dot with a thin line shows the true spot.':ml._o;
 timeline();
 document.getElementById('rsub').textContent=M.pg?PGSUB:M.min?ST.length+' scenes · '+PLK.length+' places · '+M.phases.length+' ministry parts. Numbers are the order of the scenes in the atlas’s sequence. The sequence is the atlas’s arrangement of the mapped ministries and does not claim to reproduce every movement of Elijah or Elisha. Elijah, Transition and Elisha are the three larger movements. A place that has more than one scene shows a scene count on its marker. Opening or closing a group does not change the map.':M.story?ST.length+' '+UN()+'s · '+M.phases.length+' story parts. Numbers are the order of the '+UN()+'s in the atlas’s story sequence. The sequence is the atlas’s arrangement of the mapped story and does not claim to reproduce every movement '+HN()+' made.'+(PLK.some(function(k){return PL[k].stops.length>1})?' A place may appear in more than one scene.':'')+' Opening or closing a group does not change the map.':M.journey?ST.length+' stops in '+M.phases.length+' stages. Numbers are the order of the stops in the atlas’s sequence. Open a stage to see its stops; opening or closing a stage does not change the map.':M.regional?ST.length+' places in '+M.phases.length+' regions. Numbers identify map markers; they do not indicate a route, order, or date.':ST.length+' stops in '+M.phases.length+' parts. Dates on the timeline are approximate; the text gives order and lengths of time, not calendar dates.';
 var nc='';(M.pg?M.silent:M.silent.concat(D.glob.filter(function(x){return !((M.guided||M.regional||M.journey||M.story)&&x.indexOf('Then and Now')>=0)}))).forEach(function(x){nc+='<li>'+e(x)+'</li>'});document.getElementById('nc').innerHTML=nc;var sb=document.getElementById('atlas-sub');if(sb)sb.textContent=M.pg?'Then and Now: Egypt to Patmos, Place by Place':'Then and Now: Egypt to Patmos, Stop by Stop';
var i1=document.getElementById('intro1'),i2=document.getElementById('intro2');if(i1&&i2){if(!i1.dataset.o){i1.dataset.o=i1.innerHTML;i2.dataset.o=i2.innerHTML}
 if(M.pg){i1.innerHTML=i1.dataset.o.replace('Tap a stop to see what happens there and the passage in the KJV, and switch on Then and Now','Tap a place to see the role it plays in the passage and the passage in the KJV. This map shows the geographic relationships Acts 11:19–26 states without drawing a route the passage does not give. Switch on Show Modern Locations');i2.innerHTML=i2.dataset.o.replace('the stop says so. The lines between stops show the order of the visits, not the roads.','the card says so. This map draws no route.')}else{i1.innerHTML=i1.dataset.o;i2.innerHTML=i2.dataset.o}}
var rr=document.getElementById('relres');if(rr){rr.hidden=!M.pg;rr.innerHTML=M.pg?PGREL:''}
 var pa='<h2 class="section-title" style="margin-top:20px">'+e(M.title)+'</h2>';if(M.pg){pa+=pgPrint()}else if(M.story){pa+='<div id="printmap"></div><div class="jpst sjp"><h3>'+(M.min?'The broad context':'The broad story')+'</h3><p>'+M.when.map(function(w){return '<b>'+e(w[0])+'</b> ('+e(w[1])+')'}).join(' → ')+'</p></div>';M.phases.forEach(function(p,i){var rs=regStops(p.id),S=M.stages[p.id];if(M.min&&(i===0||mgrp(M.phases[i-1].id)!==mgrp(p.id)))pa+='<h3 class="jgrp">'+e(mfoc(p.id))+'</h3>';pa+='<div class="jpst sjp"><h3>'+(M.min?'Ministry part ':'Story part ')+(i+1)+' of '+M.phases.length+': '+e(p.name)+'</h3><p><b>'+UC()+'s:</b> '+rs.map(function(s){return s.n+'. '+e(sShort(s))}).join('; ')+'</p>'+(M.min?'<p><b>Ministry Focus:</b> '+e(mfoc(p.id))+'</p>':'')+'<p><b>'+(M.min?'Where in the ministries:':'Where in '+HN()+'’s story:')+'</b> '+e(S.where)+'</p>'+(S.geo?'<p><b>Geographic setting:</b> '+e(S.geo)+'</p>':'')+(S.change?'<p><b>What changes in this part:</b> '+e(S.change)+'</p>':'')+'<p><b>Where in Scripture:</b> '+e(recRange(stRefs(p.id)))+'</p></div>';rs.forEach(function(s){pa+=scard(s,true)})})}else if(M.journey){pa+='<div id="printmap"></div>';M.phases.forEach(function(p,i){var rs=regStops(p.id);pa+='<div class="jpst"><h3>Stage '+(i+1)+' of '+M.phases.length+': '+e(p.name)+'</h3><p><b>Stops:</b> '+rs[0].n+'–'+rs[rs.length-1].n+' of '+ST.length+'</p><p><b>What changes in this stage:</b> '+e(M.stages[p.id].change)+'</p><p><b>Where in Scripture:</b> '+e(recRange(stRefs(p.id)))+'</p></div>';rs.forEach(function(s){pa+=jcard(s,true)})})}else ST.forEach(function(s){pa+=(M.regional?rcard(s,true):M.guided?card(s,true):visit(s,true))});document.getElementById('printall').innerHTML=pa;
 maps();chips();distUI();seq();panel();draw();if(!keep)try{history.replaceState(null,'','#'+id)}catch(x){}}
function setView(v){view=v;chips();draw()}
function select(id,scroll){var s=null;ST.forEach(function(x){if(x.id===id)s=x});if(!s)return;cur=s;
 if(M.pg?!visible(s):hidden[s.ph]){hidden[s.ph]=false;if(M.story&&follow)forced[s.ph]=true;chips()}
 if(M.pg&&mvi!==null&&!M.moves[mvi].places.some(function(q){return q.id===s.id}))mvi=null;
 var pl=PL[s.pk];if(M.regional){if(reg&&s.ph!==reg)reg=null;if(!inView(view,pl.x,pl.y)){var vo=['north','centre','south','whole'];for(var i=0;i<vo.length;i++)if(inView(vo[i],pl.x,pl.y)){view=vo[i];break}}chips()}else if(M.zoom&&M.zoom[1].indexOf(s.id)>=0&&view!==M.zoom[0]){view=M.zoom[0];chips()}else if(!inView(view,pl.x,pl.y)){for(var i=0;i<M.vorder.length;i++)if(inView(M.vorder[i],pl.x,pl.y)){view=M.vorder[i];break}chips()}
 if(M.guided){var lp=PL[ST[0].pk];if(!inView(view,lp.x,lp.y)||!inView(view,pl.x,pl.y)){view='whole'}chips();timeline()}
 if(M.pg){timeline();jsay(s.label+', '+s.card.rs+'.')}
 if(M.story){stg=null;timeline();jsay(M.min?'Scene '+s.n+' of '+ST.length+', '+sShort(s)+'. Ministry part: '+PH[s.ph].name+'. Ministry Focus: '+mfs(s)+'.':'Place '+s.n+' of '+ST.length+', '+sShort(s)+'. Story part: '+PH[s.ph].name+'.')}
 if(M.journey){stg=s.ph;if(trace)accOpen[s.ph]=true;chips();jsay('Stop '+s.n+' of '+ST.length+', '+s.label+'. Stage '+(stIdx(s.ph)+1)+' of '+M.phases.length+', '+PH[s.ph].name+'.')}
 draw();panel();seq();try{history.replaceState(null,'','#'+id)}catch(x){}
 focusCard();var p=document.getElementById('panel');if(scroll==='map')document.getElementById('map').scrollIntoView();else if(scroll&&window.innerWidth<=900){p.scrollIntoView({block:'start'})}}
function init(){
 var h=(location.hash||'').replace('#',''),first=D.maps[0].id,go=null;
 D.maps.forEach(function(m){if(m.id===h)first=m.id;m.stops.forEach(function(s){if(s.id===h){first=m.id;go=s.id}})});
 setMap(first,true);if(go)select(go,false);
 document.addEventListener('click',function(ev){
  var t=ev.target.closest('[data-map],[data-reset],[data-all],[data-pk],[data-ph],[data-now],[data-view],[data-go],[data-nav],[data-region],[data-gop],[data-acc],[data-dist],[data-stage],[data-trace],[data-part],[data-follow],[data-mv],[data-mvstop]');if(!t)return;
  if(t.dataset.mvstop!==undefined){mvStop();return}
  if(t.dataset.mv!==undefined){mvSel(parseInt(t.dataset.mv,10),!!t.dataset.mvf);return}
  if(M.pg&&(t.dataset.ph||t.dataset.all!==undefined||t.dataset.view||t.dataset.now)){pgCtl(t);return}
  if(M.story&&(t.dataset.ph||t.dataset.all!==undefined||t.dataset.view||t.dataset.now)){sCtl(t);return}
  if(t.dataset.part){partSel(t.dataset.part,!!t.dataset.from);return}
  if(t.dataset.follow){sFollow(t.dataset.follow,t.dataset.gop);return}
  if(t.dataset.dist){if(t.dataset.dist==='swap')distSwap();else distToggle();return}
  if(t.dataset.acc){var id=t.dataset.acc,o=!accOpen[id];accOpen[id]=o;t.setAttribute('aria-expanded',o);t.querySelector('.chev').textContent=o?'▾':'▸';var ul=document.getElementById('rg-'+id);if(ul)ul.hidden=!o;return}
  if(t.dataset.map){setMap(t.dataset.map);document.getElementById('map').scrollIntoView();return}
  if(t.dataset.stage){stageSel(t.dataset.stage,!!t.dataset.from);return}
  if(t.dataset.trace){traceBtn(t.dataset.trace,t.dataset.gop);return}
  if(t.dataset.region){regionSel(t.dataset.region,!!t.dataset.from);return}
  if(t.dataset.gop){select(t.dataset.gop,true);return}
  if(t.dataset.reset){if(M.story){follow=false;cur=null;sUnforce()}if(M.pg){follow=false;mvi=null}cur=null;reg=null;stg=null;trace=false;view=M.start;chips();timeline();draw();panel();seq();try{history.replaceState(null,'','#'+M.id)}catch(x){}focusCard();return}
  if(t.dataset.all!==undefined){M.phases.forEach(function(p){hidden[p.id]=t.dataset.all==='0'});chips();draw();return}
  if(t.dataset.now){nowOn=!nowOn;chips();draw();if((M.guided||M.regional)&&(cur||reg))panel();return}
  if(t.dataset.pk){var pl=PL[t.dataset.pk],vs=pl.stops.filter(visible);var pick=(cur&&cur.pk===pl.k)?cur:vs[0];if(M.story&&vs.length>1){if(cur&&cur.pk===pl.k)pick=vs[(vs.indexOf(cur)+1)%vs.length];else if(cur)pick=vs.filter(function(x){return x.n>cur.n})[0]||vs[0]}select(pick.id,true);return}
  if(t.dataset.go){select(t.dataset.go,'map');return}
  if(t.dataset.nav){var i=cur.n-1+parseInt(t.dataset.nav,10);if(i>=0&&i<ST.length)select(ST[i].id,true);return}
  if(t.dataset.ph){hidden[t.dataset.ph]=!hidden[t.dataset.ph];chips();draw();return}
  if(t.dataset.view){setView(t.dataset.view)}});
 document.addEventListener('change',function(ev){var t=ev.target;if(!t.dataset||!t.dataset.dsel)return;if(t.dataset.dsel==='from'){dFrom=t.value||null;dAuto=false}else dTo=t.value||null;distRes()});
 document.addEventListener('keydown',function(ev){if((ev.key==='Enter'||ev.key===' ')&&ev.target.classList&&ev.target.classList.contains('mk')){ev.preventDefault();ev.target.dispatchEvent(new MouseEvent('click',{bubbles:true}))}});
 window.addEventListener('beforeprint',prepPrint);
 var rt;window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(draw,150)})}
init()})();
