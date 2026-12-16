"""Writes revelation-chronological-event-map.html. Run from repo root after gen_derivatives.py."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from walk_content import section
PAGE = r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Revelation Chronological Event Map | Zay-Marie Press</title>
<meta name="description" content="Explore Revelation 1–22 in a panoramic visual map showing the book’s canonical order, judgment sequences, major events and established chronological relationships."/>
<link rel="canonical" href="https://zaymariepress.com/revelation-chronological-event-map.html"/><link rel="icon" href="assets/zay-marie-press-favicon.png" type="image/png"/>
<meta property="og:type" content="website"/><meta property="og:title" content="Revelation Chronological Event Map | Zay-Marie Press"/><meta property="og:description" content="Explore Revelation 1–22 in a panoramic visual map showing the book’s canonical order, judgment sequences, major events and established chronological relationships."/><meta property="og:url" content="https://zaymariepress.com/revelation-chronological-event-map.html"/><meta property="og:image" content="https://zaymariepress.com/assets/revelation-chronological-event-map-share-1200x630.jpg"/><meta property="og:image:width" content="1200"/><meta property="og:image:height" content="630"/>
<meta name="twitter:card" content="summary_large_image"/><meta name="twitter:title" content="Revelation Chronological Event Map | Zay-Marie Press"/><meta name="twitter:description" content="Explore Revelation 1–22 in a panoramic visual map showing the book’s canonical order, judgment sequences, major events and established chronological relationships."/><meta name="twitter:image" content="https://zaymariepress.com/assets/revelation-chronological-event-map-share-1200x630.jpg"/>
<style>
:root{--navy:#0b1628;--panel:#14223a;--gold:#d4af37;--white:#f7f7f2;--muted:#c4cad4;--line:#32435f}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:radial-gradient(circle at 50% 0,#12213a 0,var(--navy) 55%);color:var(--muted);font:17px/1.6 Arial,sans-serif;overflow-x:hidden}
a{color:var(--gold)}.wrap{width:min(1180px,94%);margin:auto}
.skip{position:absolute;left:-999px;top:8px;background:var(--gold);color:#091426;padding:8px 12px;z-index:99}.skip:focus{left:8px}
.top{background:rgba(8,17,32,.96);border-bottom:1px solid #1d2a40}.nav{display:flex;justify-content:space-between;align-items:center;min-height:62px;gap:12px}
.brand{font:700 20px Georgia,serif;color:var(--gold);text-decoration:none}.back{font-weight:700;font-size:14px;color:var(--muted);text-decoration:none;margin-left:auto}
.closex{width:44px;height:44px;border-radius:50%;border:2px solid var(--gold);color:var(--gold);background:transparent;display:flex;align-items:center;justify-content:center;font:700 24px/1 Arial,sans-serif;text-decoration:none;flex:none}.closex:hover,.closex:focus-visible{background:var(--gold);color:#091426;outline:2px solid var(--white);outline-offset:2px}
.hero{text-align:center;padding:56px 0 20px}.eyebrow{color:var(--gold);font-weight:700;letter-spacing:.24em;font-size:13px}
h1{font:700 clamp(32px,6vw,58px)/1.08 Georgia,serif;color:var(--gold);margin:16px 0 6px}
.intro{max-width:820px;margin:20px auto 0}
.preview{margin:26px auto 0;width:100%}
.preview button{display:block;width:100%;padding:0;border:1px solid var(--line);background:#050b16;cursor:pointer;border-radius:4px}
.preview img{display:block;width:100%;height:auto;border-radius:3px}
.preview button:hover,.preview button:focus-visible{border-color:var(--gold);outline:2px solid var(--gold);outline-offset:2px}
figcaption{font-size:14px;color:#9aa6b8;margin:10px 0 0;text-align:center}
.actions{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin:22px 0 0}
.btn{border:1px solid var(--gold);background:var(--gold);color:#091426;padding:13px 20px;border-radius:5px;font-weight:800;text-decoration:none;cursor:pointer;font-size:15px;font-family:inherit}
.btn.alt{background:transparent;color:var(--white)}.btn:focus-visible,.btn:hover{outline:2px solid var(--white);outline-offset:2px}
.dlnote{text-align:center;font-size:14px;color:#9aa6b8;max-width:760px;margin:12px auto 0}
section.txt{max-width:820px;margin:40px auto 0}h2{font:700 26px Georgia,serif;color:var(--white);margin:0 0 10px}
details{border:1px solid var(--line);background:var(--panel);border-radius:6px;padding:14px 18px}summary{cursor:pointer;font-weight:700;color:var(--white)}summary:focus-visible{outline:2px solid var(--gold)}
details ul{padding-left:20px}.walk details{margin:0 0 8px}.walk summary{font-size:17px}.walk details p{margin:12px 0 0}.walkback{margin:16px 0 0}.loc{margin:12px 0 0!important}.noteref{display:inline;position:relative;background:none;border:0;padding:0 1px;margin:0;font:inherit;line-height:inherit;color:var(--gold);text-decoration:underline;text-underline-offset:3px;cursor:pointer}.noteref::after{content:"";position:absolute;left:-10px;right:-10px;top:50%;height:44px;transform:translateY(-50%)}.noteref:focus-visible,.noteref:hover{outline:2px solid var(--white);outline-offset:2px;border-radius:2px}.btn.sm{padding:8px 14px;font-size:14px;min-height:44px}.orient ul,.orient ol{padding-left:22px}.orient li{margin:0 0 6px}details h3{color:var(--white);font-size:17px;margin:16px 0 4px}
.rel{max-width:820px;margin:34px auto 60px;font-size:15px}
/* viewer */
dialog#v{border:0;padding:0;margin:0;width:100vw;height:100vh;max-width:none;max-height:none;background:#050b16;color:var(--white)}
dialog#v::backdrop{background:#050b16}
.vwrap{position:fixed;inset:0;display:flex;flex-direction:column}
.bar{display:flex;gap:8px;align-items:center;padding:8px 10px;background:rgba(5,11,22,.95);border-bottom:1px solid #1d2a40;flex-wrap:wrap}
.bar button{min-width:44px;height:44px;border:1px solid var(--gold);background:transparent;color:var(--gold);font:700 15px Arial,sans-serif;border-radius:4px;cursor:pointer;padding:0 12px}
.bar button:hover,.bar button:focus-visible{background:var(--gold);color:#050b16;outline:2px solid #fff;outline-offset:1px}
.bar .st{flex:1;font-size:14px;color:var(--muted);min-width:120px}.bar .cl{border-radius:50%;font-size:24px;padding:0}
#cv{flex:1;min-height:0;width:100%;display:block;touch-action:none;cursor:grab;background:#050b16}#cv:active{cursor:grabbing}#cv:focus-visible{outline:3px solid var(--gold);outline-offset:-3px}
@media(max-width:600px){.hero{padding-top:36px}.bar{padding:6px}.bar .txt{display:none}.bar button{min-width:40px;height:40px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"The Book of Revelation: Chronological Event Map","url":"https://zaymariepress.com/revelation-chronological-event-map.html","description":"A panoramic visual map of Revelation 1–22 showing the book’s canonical order, judgment sequences, major events and established chronological relationships.","image":"https://zaymariepress.com/assets/revelation-chronological-event-map-share-1200x630.jpg","isAccessibleForFree":true,"inLanguage":"en","publisher":{"@type":"Organization","name":"Zay-Marie Press"},"mainEntity":{"@type":"ImageObject","name":"The Book of Revelation: Chronological Event Map","contentUrl":"https://zaymariepress.com/assets/zay-marie-press-revelation-chronological-event-map-22500x4500.jpg","width":"22500","height":"4500","encodingFormat":"image/jpeg"}}</script>
</head><body><a class="skip" href="#main">Skip to the map</a>
<header class="top"><div class="wrap nav"><a class="brand" href="resources.html">Zay-Marie Press</a><a class="back" href="eschatology.html">← Eschatology overview</a><a class="closex" id="x" href="eschatology.html" aria-label="Close this page and return to where you were" title="Close and go back">&times;</a></div></header>
<main id="main"><div class="wrap">
<div class="hero"><div class="eyebrow">ZAY-MARIE PRESS · RESOURCES</div><h1>The Book of Revelation: Chronological Event Map</h1>
<p class="intro">A panoramic visual map of Revelation 1–22 that follows the book’s order while marking where chronological relationships are established, alongside judgment sequences, explanatory sections and recurring figures.</p>
<p class="intro">Designed for personal Bible study, group discussion, and teaching, this map helps readers distinguish Revelation’s stated chronology from the book’s literary order and the chart’s interpretive conclusions.</p></div>
<figure class="preview" style="margin-bottom:0"><button type="button" id="open1" aria-haspopup="dialog" aria-label="Open the full-screen viewer for the Revelation Chronological Event Map"><picture><source srcset="assets/revelation-map/preview-2400x480.webp" type="image/webp"/><img src="assets/revelation-map/preview-2400x480.jpg" width="2400" height="480" decoding="async" alt="Panoramic chart of Revelation chapters 1 to 22 in order, with the seals, trumpets and bowls as three separate sequences and arrows marking the order the text sets in the later chapters."/></picture></button>
<figcaption>Revelation 1–22 on one panoramic chart, shown here in full. Too small to read at page width; open the viewer to examine it.</figcaption></figure>
<div class="actions"><button type="button" class="btn" id="open2" aria-haspopup="dialog">Open Full-Screen Viewer</button><a class="btn alt" href="assets/zay-marie-press-revelation-chronological-event-map-22500x4500.jpg" download>Download High-Resolution Map</a></div>
<p class="dlnote">Download: JPEG image, 22,500 × 4,500 pixels (300 ppi), about 16.5 MB. For close viewing or large-format printing.</p>
@@WALK@@<section class="txt" aria-labelledby="d"><h2 id="d">How to Read the Chart</h2>
<details><summary>Read how the chart works</summary>
<h3>Orientation</h3>
<p>The chart runs left to right through Revelation 1–22, with a ruler across the top marking the chapters. The seals, trumpets and bowls are drawn as three separate sequences and are not lined up with one another. A time strip keeps the phrases “1,260 days,” “42 months” and “a time, and times, and half a time” apart from “a thousand years.” For what happens in each part of the book, see Walk Through Revelation above.</p>
<h3>How the legend reads</h3>
<ul><li><b>Where it sits in the book:</b> the position of a scene in the canonical order.</li><li><b>Order inside one series:</b> the sequence within the seals, the trumpets or the bowls.</li><li><b>Same company or figure:</b> an identity link between scenes that name the same group or person.</li><li><b>Fills out an earlier scene:</b> a section that expands a scene already given.</li><li><b>Matching scene elsewhere:</b> an echo between passages.</li><li><b>The text does not settle this:</b> a relationship left unresolved.</li><li><b>Our reading:</b> numbered marks, each tied to a note on the chart.</li><li><b>Book order; chronological link is our reading:</b> dashed gold arrows, where the chart relates two scenes in time but the text does not state the link.</li></ul>
<p>Each of these is marked by shape and label as well as by color. The chart does not treat every relationship as explicit; it marks which ones the text states and which it leaves open.</p>
</details></section>
<p class="rel">Related: <a href="eschatology.html">Eschatology: A Survey of the Views</a> · <a href="second-coming-map.html">The Second Coming Map</a></p>
</div></main>
<dialog id="v" aria-label="Revelation Chronological Event Map viewer"><div class="vwrap">
<div class="bar" role="toolbar" aria-label="Map viewer controls"><button type="button" id="zi" aria-label="Zoom in">+</button><button type="button" id="zo" aria-label="Zoom out">−</button><button type="button" id="zf" aria-label="Reset zoom and fit the whole chart"><span class="txt">Fit </span>⤢</button><span class="st" id="st" role="status" aria-live="polite"></span><button type="button" class="cl" id="cx" aria-label="Close the viewer">&times;</button></div>
<canvas id="cv" tabindex="0" role="img" aria-label="Revelation Chronological Event Map. Drag to pan, scroll or pinch to zoom, plus and minus keys to zoom, arrow keys to pan, zero to fit."></canvas></div></dialog>
<script>
(function(){var x=document.getElementById('x');x.addEventListener('click',function(e){e.preventDefault();var same=false;try{same=document.referrer&&new URL(document.referrer).origin===location.origin}catch(_){}
if(same&&history.length>1){history.back()}else{location.href='eschatology.html'}})})();
(function(){
var d=document.getElementById('v'),cv=document.getElementById('cv'),st=document.getElementById('st'),ctx=cv.getContext('2d');
var meta=null,loading=null,opener=null,W=22500,H=4500,s=1,fit=1,tx=0,ty=0,cache={},ptrs={},last=null,raf=0;
function say(t){st.textContent=t}
function load(){if(meta)return Promise.resolve();if(!loading)loading=fetch('assets/revelation-map/levels.json').then(function(r){return r.json()}).then(function(j){meta=j});return loading}
function size(){var r=cv.getBoundingClientRect(),k=window.devicePixelRatio||1;cv.width=Math.round(r.width*k);cv.height=Math.round(r.height*k);fit=Math.min(r.width/W,r.height/H)}
function clamp(){var r=cv.getBoundingClientRect(),w=W*s,h=H*s;tx=w<=r.width?(r.width-w)/2:Math.min(0,Math.max(r.width-w,tx));ty=h<=r.height?(r.height-h)/2:Math.min(0,Math.max(r.height-h,ty))}
function tile(l,c,r){var k=l+'/'+c+'_'+r;if(!cache[k]){var i=new Image();i.decoding='async';i.onload=function(){draw()};i.src='assets/revelation-map/tiles/L'+l+'/'+c+'_'+r+'.webp';cache[k]=i}return cache[k]}
function layer(l,vx0,vy0,vx1,vy1){var L=meta.levels[l],f=L.w/W,T=meta.tile,k=window.devicePixelRatio||1;
 var c0=Math.max(0,Math.floor(vx0*f/T)),c1=Math.min(L.cols-1,Math.floor(vx1*f/T)),r0=Math.max(0,Math.floor(vy0*f/T)),r1=Math.min(L.rows-1,Math.floor(vy1*f/T));
 for(var r=r0;r<=r1;r++)for(var c=c0;c<=c1;c++){var im=tile(l,c,r);if(im.complete&&im.naturalWidth){var sc=s/f;ctx.drawImage(im,(tx+c*T*sc)*k,(ty+r*T*sc)*k,im.naturalWidth*sc*k,im.naturalHeight*sc*k)}}}
function draw(){if(!meta||!d.open)return;cancelAnimationFrame(raf);raf=requestAnimationFrame(function(){
 var k=window.devicePixelRatio||1,r=cv.getBoundingClientRect();ctx.fillStyle='#050b16';ctx.fillRect(0,0,cv.width,cv.height);ctx.imageSmoothingQuality='high';
 var vx0=-tx/s,vy0=-ty/s,vx1=(r.width-tx)/s,vy1=(r.height-ty)/s,need=W*s*k,l=0;
 while(l<meta.levels.length-1&&meta.levels[l].w<need)l++;
 layer(0,vx0,vy0,vx1,vy1);if(l>0)layer(l,vx0,vy0,vx1,vy1)})}
function zoomAt(f,cx,cy){var n=Math.min(1,Math.max(fit,s*f));if(n===s)return;tx=cx-(cx-tx)*n/s;ty=cy-(cy-ty)*n/s;s=n;clamp();draw();say('Zoom '+Math.round(s/fit*100)+'%')}
function reset(){s=fit;tx=ty=0;clamp();draw();say('Showing the whole chart')}
function focusR(r,name,mn){var b=cv.getBoundingClientRect(),w=r[2]-r[0],h=r[3]-r[1];s=Math.min(1,Math.max(fit,Math.min(b.width/w,b.height/h)));tx=b.width/2-(r[0]+w/2)*s;ty=b.height/2-(r[1]+h/2)*s;if(mn&&s<mn){s=mn;tx=16-r[0]*s;ty=b.height/2-(r[1]+h/2)*s}clamp();draw();say('Showing '+name+'. Zoom '+Math.round(s/fit*100)+'%')}
function open(from,r,name,mn){opener=from;d.showModal();size();s=fit;clamp();say('Loading the map…');load().then(function(){if(r)focusR(r,name,mn);else reset();say((r?'Showing '+name+'. ':'Showing the whole chart. ')+'Drag to pan · scroll or pinch to zoom · + − 0 and arrow keys');if(r&&mn)requestAnimationFrame(function(){size();focusR(r,name,mn);say('Showing '+name+'. Drag to pan · scroll or pinch to zoom · + − 0 and arrow keys')});cv.focus()})}
function close(){d.close()}
d.addEventListener('close',function(){if(opener)opener.focus()});
document.getElementById('open1').onclick=function(){open(this)};document.getElementById('open2').onclick=function(){open(this)};var o3=document.getElementById('open3');if(o3)o3.onclick=function(){open(this)};
var lb=document.querySelectorAll('.locate');for(var i=0;i<lb.length;i++)lb[i].addEventListener('click',function(){open(this,this.getAttribute('data-r').split(',').map(Number),this.getAttribute('data-n'),parseFloat(this.getAttribute('data-min'))||0)});
document.getElementById('cx').onclick=close;
function cen(){var r=cv.getBoundingClientRect();return[r.width/2,r.height/2]}
document.getElementById('zi').onclick=function(){var c=cen();zoomAt(1.5,c[0],c[1])};
document.getElementById('zo').onclick=function(){var c=cen();zoomAt(1/1.5,c[0],c[1])};
document.getElementById('zf').onclick=reset;
window.addEventListener('resize',function(){if(d.open){var z=s/fit;size();s=Math.min(1,Math.max(fit,z*fit));clamp();draw()}});
cv.addEventListener('wheel',function(e){e.preventDefault();var r=cv.getBoundingClientRect();zoomAt(e.deltaY<0?1.25:0.8,e.clientX-r.left,e.clientY-r.top)},{passive:false});
cv.addEventListener('pointerdown',function(e){cv.setPointerCapture(e.pointerId);ptrs[e.pointerId]=[e.clientX,e.clientY];last=null});
cv.addEventListener('pointermove',function(e){if(!ptrs[e.pointerId])return;var ids=Object.keys(ptrs),p=ptrs[e.pointerId],r=cv.getBoundingClientRect();
 if(ids.length===1){tx+=e.clientX-p[0];ty+=e.clientY-p[1];ptrs[e.pointerId]=[e.clientX,e.clientY];clamp();draw()}
 else{var o=ptrs[ids[0]==e.pointerId?ids[1]:ids[0]],d0=Math.hypot(p[0]-o[0],p[1]-o[1]);ptrs[e.pointerId]=[e.clientX,e.clientY];var d1=Math.hypot(e.clientX-o[0],e.clientY-o[1]);if(d0>0)zoomAt(d1/d0,(e.clientX+o[0])/2-r.left,(e.clientY+o[1])/2-r.top)}});
function up(e){delete ptrs[e.pointerId]}cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
cv.addEventListener('keydown',function(e){var c=cen(),m=80,h=true;
 if(e.key==='+'||e.key==='=')zoomAt(1.5,c[0],c[1]);else if(e.key==='-'||e.key==='_')zoomAt(1/1.5,c[0],c[1]);else if(e.key==='0')reset();
 else if(e.key==='ArrowLeft'){tx+=m;clamp();draw()}else if(e.key==='ArrowRight'){tx-=m;clamp();draw()}else if(e.key==='ArrowUp'){ty+=m;clamp();draw()}else if(e.key==='ArrowDown'){ty-=m;clamp();draw()}else h=false;
 if(h)e.preventDefault()});
})();
</script></body></html>'''
open('revelation-chronological-event-map.html','w').write(PAGE.replace('@@WALK@@',section()))
