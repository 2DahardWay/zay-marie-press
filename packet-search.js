(function(){
var input=document.getElementById('packet-search-input'),none=document.getElementById('packet-search-none'),cnt=document.getElementById('packet-search-count');
if(!input)return;
input.hidden=false;
var cards=[].slice.call(document.querySelectorAll('.packet-hub-card'));
var sections=[].slice.call(document.querySelectorAll('.set-series'));
function norm(t){return t.toLowerCase().replace(/[’‘']/g,'').replace(/\s+/g,' ').trim();}
var text=cards.map(function(c){return norm(c.textContent);});
function run(){
var q=norm(input.value),shown=0;
cards.forEach(function(c,i){var ok=!q||q.split(' ').every(function(w){return text[i].indexOf(w)>-1;});c.hidden=!ok;if(ok)shown++;});
sections.forEach(function(s){s.hidden=!s.querySelector('.packet-hub-card:not([hidden])');});
none.hidden=shown>0;
if(cnt){cnt.hidden=!q||shown===0;cnt.textContent='Showing '+shown+' of '+cards.length+' companions';}
}
input.addEventListener('input',run);
})();
