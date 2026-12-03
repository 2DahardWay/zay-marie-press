/* Close (X) on full-page resources: return the reader to the exact page and place they came from.
   In-page links replace the history entry (no extra back steps); X goes back in history when the reader
   came from a page on this site, and otherwise to Resources. */
(function(){var x=document.querySelector('.closex');if(!x)return;
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a||a.getAttribute('href').length<2)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();try{t.scrollIntoView({behavior:'smooth'});history.replaceState(null,'',a.getAttribute('href'))}catch(_){}});
x.addEventListener('click',function(e){e.preventDefault();var same=false;try{same=document.referrer&&new URL(document.referrer).origin===location.origin}catch(_){}
if(same&&history.length>1){history.back()}else{location.href=x.getAttribute('href')||'resources.html'}});})();
