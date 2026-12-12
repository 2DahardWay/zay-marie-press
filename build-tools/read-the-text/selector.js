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
