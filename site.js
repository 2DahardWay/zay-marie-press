
const toggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.primary-nav');
if (toggle && nav) {
  if (!nav.querySelector('a[href="digital-studies.html"]')) {
    const seriesLink = nav.querySelector('a[href="series.html"]');
    const digitalStudiesLink = document.createElement('a');
    digitalStudiesLink.href = 'digital-studies.html';
    digitalStudiesLink.textContent = 'DIGITAL STUDIES';
    if (seriesLink) seriesLink.insertAdjacentElement('afterend', digitalStudiesLink); else nav.appendChild(digitalStudiesLink);
  }
  if (!nav.querySelector('a[href="biblical-hermeneutics-course.html"]')) {
    const digitalStudiesLink = nav.querySelector('a[href="digital-studies.html"]');
    const seriesLink = nav.querySelector('a[href="series.html"]');
    const courseLink = document.createElement('a');
    courseLink.href = 'biblical-hermeneutics-course.html';
    courseLink.textContent = 'COURSE';
    if (digitalStudiesLink) digitalStudiesLink.insertAdjacentElement('afterend', courseLink);
    else if (seriesLink) seriesLink.insertAdjacentElement('afterend', courseLink);
    else nav.appendChild(courseLink);
  }
  if (!nav.querySelector('.nav-group')) {
    const dsLink = nav.querySelector('a[href="digital-studies.html"]');
    if (dsLink) {
      const group = document.createElement('div'); group.className = 'nav-group';
      const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'nav-group-btn'; btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-haspopup', 'true'); btn.innerHTML = 'STUDIES <span aria-hidden="true">\u25BE</span>';
      const sub = document.createElement('div'); sub.className = 'nav-sub';
      [['digital-studies.html','DIGITAL STUDIES'],['commentary.html','COMMENTARY COLLECTION'],['parables.html','PARABLE STUDIES'],['bible-book-summaries.html','BIBLE BOOK SUMMARIES'],['doctrinal-packets.html','BIBLE BOOK COMPANION SERIES']].forEach(([href,label]) => { const a = (href === 'digital-studies.html') ? dsLink : (nav.querySelector('a[href="' + href + '"]') || document.createElement('a')); a.href = href; a.textContent = label; sub.appendChild(a); });
      group.appendChild(btn); group.appendChild(sub); nav.insertBefore(group, nav.querySelector('a[href="biblical-hermeneutics-course.html"]') || null);
      const setGroup = (open) => { btn.setAttribute('aria-expanded', String(open)); group.classList.toggle('open', open); };
      btn.addEventListener('click', (e) => { e.stopPropagation(); setGroup(btn.getAttribute('aria-expanded') !== 'true'); });
      document.addEventListener('click', (e) => { if (!group.contains(e.target)) setGroup(false); });
      group.addEventListener('keydown', (e) => { if (e.key === 'Escape') { setGroup(false); btn.focus(); } });
      group.addEventListener('focusout', (e) => { if (!group.contains(e.relatedTarget)) setGroup(false); });
      const groupPages = ['digital-studies','commentary','parables','doctrinal-packets','bible-book-summaries'];
      const here = (window.location.pathname.split('/').pop() || '').replace(/\.html$/, '').toLowerCase();
      if (groupPages.includes(here) || /^(packet|study|parable|commentary)-/.test(here)) btn.classList.add('current-group');
    }
  }
  if (!nav.querySelector('.nav-group-resources')) {
    const resLink = nav.querySelector('a[href="resources.html"]');
    if (resLink) {
      const group = document.createElement('div'); group.className = 'nav-group nav-group-resources';
      const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'nav-group-btn'; btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-haspopup', 'true'); btn.innerHTML = 'RESOURCES <span aria-hidden="true">\u25BE</span>';
      const sub = document.createElement('div'); sub.className = 'nav-sub';
      const qLink = document.createElement('a'); qLink.href = 'questions.html'; qLink.textContent = 'READER QUESTIONS';
      const sLink = document.createElement('a'); sLink.href = 'start-here.html'; sLink.textContent = 'START HERE';
      const resNext = resLink.nextElementSibling; resLink.textContent = 'RESOURCES'; sub.appendChild(sLink); sub.appendChild(resLink); sub.appendChild(qLink);
      group.appendChild(btn); group.appendChild(sub); nav.insertBefore(group, resNext);
      const setGroup = (open) => { btn.setAttribute('aria-expanded', String(open)); group.classList.toggle('open', open); };
      btn.addEventListener('click', (e) => { e.stopPropagation(); setGroup(btn.getAttribute('aria-expanded') !== 'true'); });
      document.addEventListener('click', (e) => { if (!group.contains(e.target)) setGroup(false); });
      group.addEventListener('keydown', (e) => { if (e.key === 'Escape') { setGroup(false); btn.focus(); } });
      group.addEventListener('focusout', (e) => { if (!group.contains(e.relatedTarget)) setGroup(false); });
      const here = (window.location.pathname.split('/').pop() || '').replace(/\.html$/, '').toLowerCase();
      if (['resources','start-here','eschatology','questions','acts-overlap-visual-guide','second-coming-map','jesus-ministry-map','bible-lands-atlas','harmony-of-the-gospels','synoptic-gospels','tabernacle-types-and-shadows','read-the-text','cults-and-world-religions','new-testament-use-of-old-testament'].includes(here) || /^reader-questions-/.test(here)) btn.classList.add('current-group');
    }
  }
  const sizeMenu = () => { if (!nav.classList.contains('open')) { nav.style.height = ''; return; } const hd = document.querySelector('.site-header'); const top = hd ? hd.getBoundingClientRect().bottom : 96; nav.style.height = Math.ceil(Math.max(200, window.innerHeight - top)) + 1 + 'px'; };
  window.addEventListener('resize', sizeMenu);
  const closeMenu = () => { toggle.setAttribute('aria-expanded', 'false'); toggle.textContent = 'MENU'; nav.classList.remove('open'); nav.style.height = ''; };
  toggle.addEventListener('click', () => { const open = toggle.getAttribute('aria-expanded') === 'true'; toggle.setAttribute('aria-expanded', String(!open)); toggle.textContent = open ? 'MENU' : 'CLOSE'; nav.classList.toggle('open', !open); sizeMenu(); });
  nav.addEventListener('click', (event) => { if (event.target.closest('a')) closeMenu(); });
  window.addEventListener('resize', () => { if (window.innerWidth > 820) closeMenu(); });
  document.addEventListener('keydown', (event) => { if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') { closeMenu(); toggle.focus(); } });
  const normalizePage = (value) => { const clean = (value || '').split('?')[0].split('#')[0].replace(/^.*\//, '').toLowerCase(); if (!clean || clean === 'index.html' || clean === 'index') return 'home'; return clean.replace(/\.html$/, ''); };
  const currentPage = normalizePage(window.location.pathname);
  const navSectionByPage = {home:'home',books:'books','full-framework':'books','rightly-dividing-the-word':'books','diagnostic-manual':'books',series:'series','digital-studies':'digital-studies',commentary:'commentary','biblical-hermeneutics-course':'biblical-hermeneutics-course',about:'about',resources:'resources','acts-overlap-visual-guide':'resources','start-here':'resources','new-testament-use-of-old-testament':'resources',contact:'contact',parables:'parables','doctrinal-packets':'doctrinal-packets','bible-book-summaries':'bible-book-summaries'};
  const activeSection = navSectionByPage[currentPage];
  if (activeSection) {
    nav.querySelectorAll('a').forEach((link) => { const linkPage = normalizePage(link.getAttribute('href')); const linkSection = navSectionByPage[linkPage] || linkPage; if (linkSection === activeSection) { link.classList.add('current-page'); link.setAttribute('aria-current','page'); } else { link.classList.remove('current-page'); link.removeAttribute('aria-current'); } });
    const currentNavStyle = document.createElement('style'); currentNavStyle.textContent = `.primary-nav a.current-page{color:#5a665f!important;border-bottom:2px solid #5a665f;padding-bottom:5px}`; document.head.appendChild(currentNavStyle);
  }
}

const coverTriggers = document.querySelectorAll('.cover-enlarge');
const coverLightbox = document.querySelector('#cover-lightbox');
const bookOnePreviewPages = [
  {src:'assets/full-framework-front-cover.webp',alt:'The Full Framework front cover'},
  {src:'assets/book1-preview-02.png',alt:'The Full Framework preview — Chapter 2 opening'},
  {src:'assets/book1-preview-03.png',alt:'The Full Framework preview — Chapter 2 continuation'},
  {src:'assets/appendix A Acts Timeline for the website insert.png',alt:'The Full Framework preview — canonical four-marker Acts timeline'},
  {src:'assets/book1-preview-05.png',alt:'The Full Framework preview — canonical Two Programs chart'},
  {src:'assets/book1-preview-06.png',alt:'The Full Framework preview — Full Master Chart'},
  {src:'assets/book1-preview-07.png',alt:'The Full Framework preview — Full Master Chart continuation'},
  {src:'assets/book1-preview-08.png',alt:'The Full Framework preview — Overlap Zone Diagram'},
  {src:'assets/full-framework-back-cover.webp',alt:'The Full Framework — back cover'}
];
const rdwPreviewPages = [
  {src:'assets/rightly-dividing-the-word-front-cover.webp',alt:'Rightly Dividing the Word front cover'},
  {src:'assets/rdw-preview-02-contents.webp',alt:'Rightly Dividing the Word preview — Table of Contents'},
  {src:'assets/rdw-preview-03-welcome.webp',alt:'Rightly Dividing the Word preview — Welcome'},
  {src:'assets/rdw-preview-04-how-to-use.webp',alt:'Rightly Dividing the Word preview — How to Use This Journal'},
  {src:'assets/rdw-preview-05-study-rules.webp',alt:'Rightly Dividing the Word preview — Five Study Rules'},
  {split:['assets/rdw-preview-06a-study-spread-guide.webp','assets/rdw-preview-06b-study-spread-guide.webp'],src:'assets/rdw-preview-06-study-spread-guide.webp',alt:'Rightly Dividing the Word preview — How to Use the Two-Page Study Spread',wide:true},
  {split:['assets/rdw-preview-07a-study-1.webp','assets/rdw-preview-07b-study-1.webp'],src:'assets/rdw-preview-07-study-1.webp',alt:'Rightly Dividing the Word preview — Study 1 (Genesis 12:1–3; 15:7–21), two-page spread',wide:true},
  {split:['assets/rdw-preview-08a-review-1.webp','assets/rdw-preview-08b-review-1.webp'],src:'assets/rdw-preview-08-review-1.webp',alt:'Rightly Dividing the Word preview — Review 1 (Studies 1–7), two-page spread',wide:true},
  {split:['assets/rdw-preview-09a-review-your-work.webp','assets/rdw-preview-09b-review-your-work.webp'],src:'assets/rdw-preview-09-review-your-work.webp',alt:'Rightly Dividing the Word preview — How to Review Your Work, two-page spread',wide:true},
  {src:'assets/rdw-preview-10-part-one-capstone.webp',alt:'Rightly Dividing the Word preview — Part One Capstone (Studies 1–30)'},
  {src:'assets/rightly-dividing-the-word-back-cover.webp',alt:'Rightly Dividing the Word — back cover'}
];
const previewSets = {'full-framework-front-cover.':{title:'The Full Framework',pages:bookOnePreviewPages.slice(),timeline:true},'rightly-dividing-the-word-front-cover.':{title:'Rightly Dividing the Word',pages:rdwPreviewPages}};
const previewSetFor=(trigger)=>{const img=trigger.querySelector('img'); const src=trigger.dataset.coverSrc||img?.getAttribute('src')||''; return Object.keys(previewSets).find(k=>src.includes(k))||null;};
const previewModal = document.createElement('div'); previewModal.className='book-preview-modal'; previewModal.hidden=true; previewModal.setAttribute('role','dialog'); previewModal.setAttribute('aria-modal','true'); previewModal.setAttribute('aria-label','Preview The Full Framework'); previewModal.innerHTML=`<div class="book-preview-shell"><div class="book-preview-topbar"><div class="book-preview-titleblock"><span class="book-preview-kicker">BOOK PREVIEW</span><div class="book-preview-heading"><em>The Full Framework</em></div></div><button class="book-preview-close" type="button" aria-label="Close book preview">×</button></div><div class="book-preview-stage"><button class="book-preview-arrow book-preview-prev" type="button" aria-label="Previous preview page">‹</button><img class="book-preview-image" alt=""/><button class="book-preview-arrow book-preview-next" type="button" aria-label="Next preview page">›</button></div><div class="book-preview-controls"><button class="book-preview-text-button book-preview-prev-bottom" type="button">‹ Previous</button><span class="book-preview-count" aria-live="polite"></span><button class="book-preview-text-button book-preview-next-bottom" type="button">Next ›</button></div></div>`; document.body.appendChild(previewModal);
const previewImage=previewModal.querySelector('.book-preview-image'), previewCount=previewModal.querySelector('.book-preview-count'), previewClose=previewModal.querySelector('.book-preview-close'), previewPrevButtons=previewModal.querySelectorAll('.book-preview-prev,.book-preview-prev-bottom'), previewNextButtons=previewModal.querySelectorAll('.book-preview-next,.book-preview-next-bottom'); let previewIndex=0, activePreviewTrigger=null, activePreviewSet=previewSets['full-framework-front-cover.'];
const renderBookPreview=()=>{const page=bookOnePreviewPages[previewIndex]; previewImage.src=page.src; previewImage.alt=page.alt; previewImage.classList.toggle('book-preview-image--timeline',!!activePreviewSet.timeline&&previewIndex===3); previewModal.classList.toggle('book-preview-modal--wide',!!page.wide); previewCount.textContent=`Preview ${previewIndex+1} of ${bookOnePreviewPages.length}`; previewPrevButtons.forEach(b=>b.disabled=previewIndex===0); previewNextButtons.forEach(b=>b.disabled=previewIndex===bookOnePreviewPages.length-1);};
const openBookPreview=(trigger)=>{activePreviewTrigger=trigger; activePreviewSet=previewSets[previewSetFor(trigger)]; bookOnePreviewPages.length=0; activePreviewSet.pages.forEach(p=>{if(p.split&&window.innerWidth<=700){p.split.forEach((u,k)=>bookOnePreviewPages.push({src:u,alt:p.alt.replace(/two-page spread|\)$/,m=>m)+(k?' (right page)':' (left page)')}));}else{bookOnePreviewPages.push(p);}}); previewModal.setAttribute('aria-label','Preview '+activePreviewSet.title); previewModal.querySelector('.book-preview-heading em').textContent=activePreviewSet.title; previewIndex=0; renderBookPreview(); previewModal.hidden=false; trigger.setAttribute('aria-expanded','true'); document.body.classList.add('lightbox-open'); previewClose.focus();};
const closeBookPreview=()=>{previewModal.hidden=true; document.body.classList.remove('lightbox-open'); if(activePreviewTrigger){activePreviewTrigger.setAttribute('aria-expanded','false');activePreviewTrigger.focus();}};
previewPrevButtons.forEach(b=>b.addEventListener('click',()=>{if(previewIndex>0){previewIndex--;renderBookPreview();}})); previewNextButtons.forEach(b=>b.addEventListener('click',()=>{if(previewIndex<bookOnePreviewPages.length-1){previewIndex++;renderBookPreview();}})); previewClose.addEventListener('click',closeBookPreview); previewModal.addEventListener('click',e=>{if(e.target===previewModal)closeBookPreview();});
const isBookOneTrigger=(trigger)=>!!previewSetFor(trigger);
if(coverTriggers.length){let activeCoverTrigger=null; const closeButton=coverLightbox?.querySelector('.cover-lightbox-close'), lightboxImage=coverLightbox?.querySelector('img'); const openCover=(trigger)=>{if(!coverLightbox)return; activeCoverTrigger=trigger; if(lightboxImage){const img=trigger.querySelector('img');lightboxImage.src=trigger.dataset.coverSrc||img?.src||lightboxImage.src;lightboxImage.alt=trigger.dataset.coverAlt||img?.alt||'Enlarged book cover';}coverLightbox.hidden=false;trigger.setAttribute('aria-expanded','true');document.body.classList.add('lightbox-open');closeButton?.focus();}; const closeCover=()=>{if(!coverLightbox)return;coverLightbox.hidden=true;document.body.classList.remove('lightbox-open');if(activeCoverTrigger){activeCoverTrigger.setAttribute('aria-expanded','false');activeCoverTrigger.focus();}}; coverTriggers.forEach(trigger=>trigger.addEventListener('click',()=>isBookOneTrigger(trigger)?openBookPreview(trigger):openCover(trigger))); closeButton?.addEventListener('click',closeCover); coverLightbox?.addEventListener('click',e=>{if(e.target===coverLightbox)closeCover();}); document.addEventListener('keydown',e=>{if(e.key==='Escape'){if(!previewModal.hidden)closeBookPreview();else if(coverLightbox&&!coverLightbox.hidden)closeCover();} if(!previewModal.hidden&&e.key==='ArrowLeft'&&previewIndex>0){previewIndex--;renderBookPreview();} if(!previewModal.hidden&&e.key==='ArrowRight'&&previewIndex<bookOnePreviewPages.length-1){previewIndex++;renderBookPreview();}});}

const resourceSearch=document.querySelector('#resource-search'), resourceCategory=document.querySelector('#resource-category'), resourceCards=Array.from(document.querySelectorAll('[data-resource-card]')), resourceEmpty=document.querySelector('#resource-empty');
if(resourceCards.length&&(resourceSearch||resourceCategory)){const normalize=v=>(v||'').toLowerCase().trim(); const filterResources=()=>{const searchTerm=normalize(resourceSearch?.value), category=normalize(resourceCategory?.value);let visibleCount=0;resourceCards.forEach(card=>{const haystack=normalize(card.dataset.search||card.textContent),cardCategory=normalize(card.dataset.category),visible=(!searchTerm||haystack.includes(searchTerm))&&(!category||category==='all'||cardCategory===category);card.hidden=!visible;if(visible)visibleCount++;});if(resourceEmpty)resourceEmpty.hidden=visibleCount!==0;};resourceSearch?.addEventListener('input',filterResources);resourceCategory?.addEventListener('change',filterResources);filterResources();}
const resourceModal=document.querySelector('#resource-modal'), resourceModalTitle=resourceModal?.querySelector('[data-modal-title]'), resourceModalDescription=resourceModal?.querySelector('[data-modal-description]'), resourceModalLink=resourceModal?.querySelector('[data-modal-link]'), resourceModalClose=resourceModal?.querySelector('[data-modal-close]'), resourceModalTriggers=document.querySelectorAll('[data-resource-open]');let lastResourceTrigger=null;
if(resourceModal&&resourceModalTriggers.length){const closeResourceModal=()=>{resourceModal.hidden=true;document.body.classList.remove('resource-modal-open');lastResourceTrigger?.focus();};resourceModalTriggers.forEach(trigger=>trigger.addEventListener('click',()=>{lastResourceTrigger=trigger;if(resourceModalTitle)resourceModalTitle.textContent=trigger.dataset.title||'Resource';if(resourceModalDescription)resourceModalDescription.textContent=trigger.dataset.description||'';if(resourceModalLink){resourceModalLink.href=trigger.dataset.href||'#';resourceModalLink.textContent=trigger.dataset.linkText||'OPEN RESOURCE';}resourceModal.hidden=false;document.body.classList.add('resource-modal-open');resourceModalClose?.focus();}));resourceModalClose?.addEventListener('click',closeResourceModal);resourceModal.addEventListener('click',e=>{if(e.target===resourceModal)closeResourceModal();});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!resourceModal.hidden)closeResourceModal();});}

/* Display the verified final-PDF page count at the primary purchase decision point. */
const digitalStudyPageCounts={1:18,2:16,3:16,4:16,5:14,6:14,7:14,8:13,9:13,10:24,11:14,12:14,13:16,14:14,15:14,16:16,17:16,18:17,19:17,20:17,21:15,22:14,23:13,24:15,25:16,26:16,27:15,28:17,29:19,30:17,31:18,32:19,33:18,34:19,35:21,36:19,37:19,38:21,39:21,40:22,41:20,42:16,43:16,44:18,45:18,46:22,47:19,48:20,49:21,50:19,51:19,52:19,53:18,54:19,55:19,56:19,57:19,58:19,59:19,60:15,61:13,62:18,63:16,64:16,65:15,66:16,67:16,68:15,69:16,70:16,71:16,72:15,73:16,74:16,75:16,76:16,77:16,78:16,79:15,80:15,81:16,82:16,83:16,84:16,85:16,86:16,87:16,88:15,89:21,90:15};
const digitalStudyMatch=window.location.pathname.match(/\/study-(\d+)-/i);
const digitalStudyFormat=document.querySelector('.detail-hero .detail-format');
if(digitalStudyMatch&&digitalStudyFormat){const studyNumber=Number(digitalStudyMatch[1]),pageCount=digitalStudyPageCounts[studyNumber];if(pageCount)digitalStudyFormat.textContent=`Digital PDF · ${pageCount} Pages`;}
if(digitalStudyMatch){document.querySelectorAll('.detail-button.pending').forEach(button=>{button.textContent='Checkout Coming Soon';button.setAttribute('aria-disabled','true');});}
/* Study-count wording on non-study pages follows the study list above, so adding a study needs no manual edit. Static text stays as the no-JS fallback. */
(()=>{const fill=()=>{const n=Math.max(...Object.keys(digitalStudyPageCounts).map(Number)),ones=['','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen'],tens=['','','twenty','thirty','forty','fifty','sixty','seventy','eighty','ninety'],words=n<20?ones[n]:tens[Math.floor(n/10)]+(n%10?'-'+ones[n%10]:''),cap=words.charAt(0).toUpperCase()+words.slice(1);document.querySelectorAll('[data-study-count]').forEach(el=>{const m=el.dataset.studyCount;el.textContent=m==='words'?words:m==='words-cap'?cap:String(n)})};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',fill);else fill()})();

/* Approved Digital Studies catalog: larger real covers, tighter cards, click-to-enlarge preview. */
if(document.body.classList.contains('digital-studies-page')){
  const studyCards=document.querySelectorAll('.individual-studies .study-card');
  const studyPreview=document.createElement('div'); studyPreview.className='study-cover-preview'; studyPreview.hidden=true; studyPreview.setAttribute('role','dialog'); studyPreview.setAttribute('aria-modal','true'); studyPreview.setAttribute('aria-label','Digital Study cover preview'); studyPreview.innerHTML='<button class="study-cover-preview-close" type="button" aria-label="Close cover preview">×</button><img src="" alt="">'; document.body.appendChild(studyPreview);
  const previewImg=studyPreview.querySelector('img'), previewCloseBtn=studyPreview.querySelector('.study-cover-preview-close'); let activeStudyCover=null;
  const closeStudyPreview=()=>{studyPreview.hidden=true;document.body.classList.remove('lightbox-open');activeStudyCover?.focus();};
  previewCloseBtn.addEventListener('click',closeStudyPreview); studyPreview.addEventListener('click',e=>{if(e.target===studyPreview)closeStudyPreview();}); document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!studyPreview.hidden)closeStudyPreview();});
  studyCards.forEach(card=>{const type=card.querySelector('.study-type'),match=type?.textContent.match(/Study\s+(\d+)/i);if(!match)return;const number=String(Number(match[1])).padStart(2,'0'),title=card.querySelector('h3')?.textContent.trim()||`Study ${Number(match[1])}`;const button=document.createElement('button');button.className='study-cover-button';button.type='button';button.setAttribute('aria-label',`Enlarge ${title} cover`);const image=document.createElement('img');image.className='study-cover-thumb';image.src=number==='01'?'assets/study-01-cover-final-v2.png':number==='13'?'assets/study-13-cover-v2.jpg':number==='35'?'assets/study-35-cover.webp':number==='36'?'assets/study-36-cover.webp':number==='37'?'assets/study-37-cover.webp':`assets/study-${number}-cover.jpg`;if(['06'].includes(number)){image.srcset=`assets/study-${number}-cover-240.jpg 240w, assets/study-${number}-cover-480.jpg 480w, assets/study-${number}-cover-720.jpg 720w, assets/study-${number}-cover.jpg 1024w`;image.sizes='(max-width:520px) 112px, (max-width:820px) 145px, (max-width:1100px) 155px, 185px';}image.alt=`${title} cover`;image.loading='lazy';image.decoding='async';if(number==='03')card.classList.add('study-card-03');button.appendChild(image);button.addEventListener('click',()=>{activeStudyCover=button;previewImg.src=image.src;previewImg.alt=image.alt;studyPreview.hidden=false;document.body.classList.add('lightbox-open');previewCloseBtn.focus();});const content=document.createElement('div');content.className='study-card-content';while(card.firstChild)content.appendChild(card.firstChild);card.appendChild(button);card.appendChild(content);});
  const style=document.createElement('style');style.textContent=`
    .digital-studies-page .study-card{display:grid;grid-template-columns:185px minmax(0,1fr);gap:20px;align-items:stretch;padding:16px;min-height:0}
    .digital-studies-page .study-cover-button{display:block;width:185px;padding:0;border:0;background:transparent;cursor:zoom-in;align-self:start}
    .digital-studies-page .study-cover-thumb{display:block;width:185px;height:auto;aspect-ratio:2/3;object-fit:cover;border:1px solid #d8d1bf;box-shadow:0 5px 14px rgba(20,40,25,.12)}
    .digital-studies-page .study-cover-button:focus-visible{outline:3px solid #1d6b43;outline-offset:4px}
    .digital-studies-page .study-card-content{display:flex;flex-direction:column;min-width:0;height:100%}
    .digital-studies-page .study-card-content .study-meta{margin-top:auto}
    .digital-studies-page .study-card-03 h3{font-weight:700;text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased}
    .digital-studies-page .study-card-03 h3 + p{font-weight:500;text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased}
    .study-cover-preview[hidden]{display:none}.study-cover-preview{position:fixed;inset:0;z-index:10000;background:rgba(7,20,12,.86);display:flex;align-items:center;justify-content:center;padding:36px}
    .study-cover-preview img{display:block;max-height:88vh;max-width:min(92vw,680px);width:auto;height:auto;box-shadow:0 18px 55px rgba(0,0,0,.45)}
    .study-cover-preview-close{position:fixed;top:20px;right:26px;width:48px;height:48px;border:1px solid rgba(255,255,255,.7);border-radius:50%;background:#fff;color:#123d28;font-size:32px;line-height:1;cursor:pointer}
    @media(max-width:1100px){.digital-studies-page .study-card{grid-template-columns:155px minmax(0,1fr);gap:17px}.digital-studies-page .study-cover-button,.digital-studies-page .study-cover-thumb{width:155px}}
    @media(max-width:820px){.digital-studies-page .study-card{grid-template-columns:145px minmax(0,1fr);gap:16px}.digital-studies-page .study-cover-button,.digital-studies-page .study-cover-thumb{width:145px}}
    @media(max-width:520px){.digital-studies-page .study-card{grid-template-columns:112px minmax(0,1fr);gap:13px;padding:14px}.digital-studies-page .study-cover-button,.digital-studies-page .study-cover-thumb{width:112px}.digital-studies-page .study-card h3{font-size:1.25rem}.digital-studies-page .study-card p{font-size:.94rem}.study-cover-preview{padding:20px}.study-cover-preview img{max-height:84vh;max-width:92vw}}
  `;document.head.appendChild(style);
}

/* Notify-me link under every "Checkout Coming Soon" button (no form or backend; opens the reader's email app) */
(function(){
  var btns=document.querySelectorAll('.detail-buyline .detail-button.pending,.final-offer .detail-button.pending');
  if(!btns.length)return;
  var st=document.createElement('style');
  st.textContent='.notify-link{display:block;margin-top:10px;font:700 .78rem Arial,sans-serif;letter-spacing:.03em;color:#176b3a;text-decoration:underline;text-underline-offset:3px}.final-buy .notify-link{color:#d9e8dd}.detail-buyline{flex-wrap:wrap}';
  document.head.appendChild(st);
  [].forEach.call(btns,function(b){
    var a=document.createElement('a');a.className='notify-link';
    a.href='mailto:info@zaymariepress.com?subject='+encodeURIComponent('Notify me when checkout opens')+'&body='+encodeURIComponent('Please let me know when checkout opens for: '+document.title.split('|')[0].trim());
    a.textContent='Notify me when checkout opens';
    b.parentNode.insertBefore(a,b.nextSibling);
  });
})();

/* Preview lightbox: "Fit to screen" / "Full size" toggle */
(function(){
  var lb=document.getElementById('preview-lightbox');
  if(!lb)return;
  var st=document.createElement('style');
  st.textContent='.preview-lightbox-fit{position:fixed;top:18px;right:82px;z-index:10001;height:46px;padding:0 18px;border:1px solid rgba(255,255,255,.65);border-radius:23px;background:rgba(0,0,0,.55);color:#fff;font:700 .78rem Arial,sans-serif;letter-spacing:.06em;text-transform:uppercase;cursor:pointer;display:none}.preview-lightbox.open .preview-lightbox-fit{display:block}.preview-lightbox-fit:hover,.preview-lightbox-fit:focus-visible{background:#fff;color:#143823}.preview-lightbox.fit{align-items:center;overflow:hidden}.preview-lightbox.fit img{width:auto;max-width:100%;height:auto;max-height:calc(100vh - 82px)}.preview-lightbox.open .preview-lightbox-fit.no-fit{display:none}@media(max-width:520px){.preview-lightbox-fit{right:76px;padding:0 14px;font-size:.7rem}}';
  document.head.appendChild(st);
  var b=document.createElement('button');
  b.type='button';b.className='preview-lightbox-fit';b.textContent='Fit to screen';
  b.setAttribute('aria-label','Fit the page to the screen');
  b.addEventListener('click',function(e){
    e.stopPropagation();
    var on=lb.classList.toggle('fit');
    b.textContent=on?'Full size':'Fit to screen';
    b.setAttribute('aria-label',on?'Show the page at full size':'Fit the page to the screen');
  });
  lb.appendChild(b);
  var im=document.getElementById('preview-lightbox-image');
  function sync(){
    /* hide the button when the page already fits the screen at full size */
    if(!lb.classList.contains('open')||lb.classList.contains('fit')||!im)return;
    var h=im.getBoundingClientRect().height;
    if(h>0)b.classList.toggle('no-fit',h<=window.innerHeight-82);
  }
  if(im){im.addEventListener('load',sync);}
  window.addEventListener('resize',sync);
  new MutationObserver(function(){
    if(!lb.classList.contains('open')&&lb.classList.contains('fit')){lb.classList.remove('fit');b.textContent='Fit to screen';}
    if(lb.classList.contains('open'))sync();
  }).observe(lb,{attributes:true,attributeFilter:['class']});
})();

;(function(){try{const col=[...document.querySelectorAll('.footer-column')].find(c=>{const h=c.querySelector('h3');return h&&h.textContent.trim()==='Explore';});if(!col||col.querySelector('a[href="questions.html"]'))return;const box=col.querySelector('.footer-links-stacked');if(!box)return;const res=box.querySelector('a[href="resources.html"]');if(!res)return;const br=document.createElement('br');const a=document.createElement('a');a.href='questions.html';a.textContent='Reader Questions';res.after(br,a);}catch(e){}})();

/* Floating "Back to top" arrow on long pages (publisher approval 2026-10-17). Skips pages that already carry one. */
(function(){try{
  var start=function(){
    if(window.__bttSite||document.querySelector('.btt-float,#totop,.totop'))return;
    window.__bttSite=true;
    if(!document.getElementById('btt-site-css')){var st=document.createElement('style');st.id='btt-site-css';st.textContent='.btt-float{position:fixed;right:18px;bottom:18px;z-index:40;width:48px;height:48px;border-radius:50%;border:0;background:#176536;color:#fff;font:700 1.2rem/1 Arial,sans-serif;box-shadow:0 4px 14px rgba(0,0,0,.25);cursor:pointer;opacity:0;visibility:hidden;transition:opacity .2s,visibility .2s}.btt-float.show{opacity:1;visibility:visible}.btt-float:hover{background:#0f4f29}.btt-float:focus-visible{outline:3px solid #b8871c;outline-offset:3px}@media(prefers-reduced-motion:reduce){.btt-float{transition:none}}@media(max-width:480px){.btt-float{width:38px;height:38px;right:8px;bottom:10px;font-size:1rem;box-shadow:0 2px 8px rgba(0,0,0,.22)}.btt-float.show{opacity:.82}.btt-float.show:hover,.btt-float.show:focus-visible{opacity:1}}@media print{.btt-float{display:none!important}}';document.head.appendChild(st);}
    var rm=function(){return window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;};
    var f=document.createElement('button');f.type='button';f.className='btt-float';f.setAttribute('aria-label','Back to top');f.innerHTML='↑';
    f.addEventListener('click',function(){var r=rm(),y0=window.pageYOffset;window.scrollTo({top:0,behavior:r?'auto':'smooth'});if(!r)setTimeout(function(){if(window.pageYOffset>=y0-2&&y0>2)window.scrollTo({top:0,behavior:'instant'});},900);var h=document.querySelector('header a, .logo a');if(h)setTimeout(function(){h.focus({preventScroll:true})},r?0:1000);});
    document.body.appendChild(f);
    var upd=function(){var y=window.pageYOffset,h=document.documentElement.scrollHeight,vh=window.innerHeight;f.classList.toggle('show',h>vh*3&&y>vh*1.5&&y+vh<h-500);};
    window.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',upd);upd();
  };
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
}catch(e){}})();
;(function(){try{const col=[...document.querySelectorAll('.footer-column')].find(c=>{const h=c.querySelector('h3');return h&&h.textContent.trim()==='Reader Support';});if(!col||col.querySelector('a[href="refund-policy-and-terms.html"]'))return;const box=col.querySelector('.footer-links-stacked');if(!box)return;const br=document.createElement('br');const a=document.createElement('a');a.href='refund-policy-and-terms.html';a.textContent='Refund Policy & Terms of Sale';box.append(br,a);}catch(e){}})();
;(function(){try{const col=[...document.querySelectorAll('.footer-column')].find(c=>{const h=c.querySelector('h3');return h&&h.textContent.trim()==='Reader Support';});if(!col||col.querySelector('a[href="privacy-policy.html"]'))return;const box=col.querySelector('.footer-links-stacked');if(!box)return;const br=document.createElement('br');const a=document.createElement('a');a.href='privacy-policy.html';a.textContent='Privacy Policy';box.append(br,a);}catch(e){}})();

/* Add to Cart buttons (Payhip cart on shop.zaymariepress.com). The cart lives on the
   same site (zaymariepress.com), so a credentialed no-cors request fills the buyer's cart.
   Bundles are excluded: Payhip's cart ignores a bundle's pricing plan and shows the wrong price.
   The cart cannot be read back across origins, so the header badge counts items added from
   this site during the current browsing session (sessionStorage) and is only a convenience. */
(function () {
  var SHOP = 'https://shop.zaymariepress.com';
  var COMMON = 'common%5Buser_id_encrypted%5D=9G8VrV0RzV&common%5Btheme_key%5D=echoes&common%5Benvironment_id_encrypted%5D=rKBPdvagBN&common%5Bshop_language%5D=english';
  var BUNDLES = /^(Sgz89|TQrs8|pP4zW|w9L4t|E530p|mq3FC|2ANy9|8CPrp|qOIeh|ay4uA|VqxJ5|aL2C1|q12Gz|tNvf8|JGrbs|uM3PC|r89PJ|EcW3u|WFnSE|hYuPk|a3BIm|xAVhU|XU4oF|xnKLs|IMeaG|KIODC|N0yPl|VJebN|c0fk2|hT2tj|6YH5S|u80ws|7ciJM|b8Tc4|nuSPv|VoZTD)$/;
  if (!document.getElementById('zmp-cart-css')) {
    var st = document.createElement('style');
    st.id = 'zmp-cart-css';
    st.textContent = '.zmp-cart-btn{display:inline-block;margin:10px 0 0 10px;background:#fff;color:#176b3a;border:2px solid #176b3a;padding:11px 18px;font-family:Arial,sans-serif;font-size:.8rem;font-weight:700;letter-spacing:.07em;text-transform:uppercase;text-decoration:none;cursor:pointer;line-height:1.2}.detail-buyline .zmp-cart-btn,.final-offer .zmp-cart-btn{margin-top:0;padding:11px 20px}.zmp-cart-btn:hover,.zmp-cart-btn:focus-visible{background:#e8f0e8}.zmp-cart-btn.is-added{background:#176b3a;color:#fff}.zmp-cart-btn[disabled]{opacity:.7;cursor:wait}.packet-hub-card .zmp-cart-btn{display:block;margin:8px 0 0;padding:7px 10px;font-size:.68rem;text-align:center;white-space:nowrap}.zmp-cart-link{position:relative;display:inline-flex;align-items:center;gap:6px}.zmp-cart-link svg{width:20px;height:20px;display:block}.zmp-cart-count{min-width:18px;height:18px;padding:0 5px;border-radius:9px;background:#176b3a;color:#fff;font:700 .68rem/18px Arial,sans-serif;text-align:center}.zmp-cart-count[hidden]{display:none}.zmp-cart-mobile{display:none}@media(max-width:820px){.zmp-cart-mobile{display:inline-flex;align-items:center;gap:5px;position:relative;margin:0 12px 0 auto;padding:8px;color:#1c2922;text-decoration:none}.zmp-cart-mobile svg{width:26px;height:26px;display:block}.zmp-cart-mobile .zmp-cart-count{position:absolute;top:0;right:-2px}.primary-nav .zmp-cart-link{display:none}}@media(max-width:900px){.zmp-cart-link::after{content:"CART";font:700 .8rem Arial,sans-serif;letter-spacing:.07em}}@media(max-width:520px){.zmp-cart-btn{margin-left:0;display:block;text-align:center;margin-top:10px}.detail-buyline .zmp-cart-btn{display:inline-block}.packet-hub-card .zmp-cart-btn{display:block}}';
    document.head.appendChild(st);
  }
  function getAdded() { try { return JSON.parse(sessionStorage.getItem('zmpCart') || '[]'); } catch (e) { return []; } }
  function saveAdded(a) { try { sessionStorage.setItem('zmpCart', JSON.stringify(a)); } catch (e) {} }
  /* Returning from the shop: its return links carry ?zmpcart=N (the real cart count), so the badge matches the cart. */
  (function () {
    try {
      var p = new URLSearchParams(location.search);
      if (!p.has('zmpcart')) return;
      try { sessionStorage.setItem('zmpSynced', '1'); } catch (e) {}
      var n = parseInt(p.get('zmpcart'), 10), a = [];
      if (!isNaN(n) && n >= 0 && n < 100) {
        /* keep the real product ids when the count still matches (so cards stay "Added"); otherwise the cart changed and we can't tell which, so show only the count */
        var old = getAdded().filter(function (x) { return x.charAt(0) !== '_'; });
        if (old.length === n) a = old; else for (var i = 0; i < n; i++) a.push('_c' + i);
        saveAdded(a);
      }
      p.delete('zmpcart');
      var q = p.toString();
      history.replaceState(null, '', location.pathname + (q ? '?' + q : '') + location.hash);
    } catch (e) {}
  })();
  /* After a visit to the shop's cart, the site cannot know what was removed there. If the visitor comes back without the
     shop's ?zmpcart=N link (for example through this site's own menu), the stored count may be stale, so the badge hides until the next add. */
  var stale = false;
  try {
    var hadSync = /[?&]zmpcart=/.test(location.search) || sessionStorage.getItem('zmpSynced') === '1';
    sessionStorage.removeItem('zmpSynced');
    if (sessionStorage.getItem('zmpAway') === '1') { sessionStorage.removeItem('zmpAway'); if (!hadSync) { stale = true; sessionStorage.setItem('zmpStale', '1'); } else sessionStorage.removeItem('zmpStale'); }
    else if (sessionStorage.getItem('zmpStale') === '1') stale = true;
  } catch (e) {}
  function markAway() { try { sessionStorage.setItem('zmpAway', '1'); } catch (e) {} }
  document.addEventListener('click', function (e) { var a = e.target && e.target.closest ? e.target.closest('a[href]') : null; if (a && (a.getAttribute('href') || '').indexOf(SHOP + '/cart') === 0) markAway(); }, true);
  /* Returning from the shop to "#c-<id>": scroll to that product's card, clear of the sticky header and search bars.
     Done in script because some pages build their card ids after load, and sticky bars would otherwise cover the card. */
  (function () {
    var m = location.hash.match(/^#c-(\w+)$/);
    if (!m) return;
    function go() {
      var el = document.querySelector('[data-cart="' + m[1] + '"]');
      if (!el) return;
      var off = 0, all = document.querySelectorAll('body *');
      for (var i = 0; i < all.length; i++) {
        var p = getComputedStyle(all[i]).position;
        if (p !== 'sticky' && p !== 'fixed') continue;
        var r = all[i].getBoundingClientRect();
        if (r.height > 0 && r.height < 400 && r.top >= -2 && r.top < 260 && r.width > innerWidth * 0.5) off = Math.max(off, r.bottom);
      }
      var y = el.getBoundingClientRect().top + window.pageYOffset - off - 14;
      window.scrollTo({ top: Math.max(0, y), behavior: 'instant' });
    }
    var stop = false;
    ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function (ev) { window.addEventListener(ev, function () { stop = true; }, { passive: true, once: true }); });
    function run() { go(); [300, 900, 1800].forEach(function (d) { setTimeout(function () { if (!stop) go(); }, d); }); }
    if (document.readyState === 'complete') run(); else window.addEventListener('load', run);
  })();
  var badge, badge2;
  function paint() { var n = stale ? 0 : getAdded().length; [badge, badge2].forEach(function (b) { if (!b) return; b.textContent = n; b.hidden = !n; }); }
  window.addEventListener('pageshow', function (e) { try { if (e.persisted && sessionStorage.getItem('zmpAway') === '1') { sessionStorage.removeItem('zmpAway'); stale = true; sessionStorage.setItem('zmpStale', '1'); paint(); } } catch (x) {} });
  /* Remember where the customer was, so the shop's "Continue shopping" and logo can bring them back to this exact page and card.
     The cookie is scoped to .zaymariepress.com so the shop (shop.zaymariepress.com) can read it. */
  function saveBack(card) {
    try {
      if (!/(^|\.)zaymariepress\.com$/.test(location.hostname)) return;
      var path = location.pathname.replace(/\/index\.html$/, '/');
      var cid = card && card.getAttribute ? card.getAttribute('data-cart') : '';
      var v = path + (cid && /^\w+$/.test(cid) ? '#c-' + cid : '');
      if (!card) { /* opening the cart from the header: keep the card already saved for this same page */
        var m = document.cookie.match(/(?:^|;\s*)zmp_back=([^;]*)/), old = m ? decodeURIComponent(m[1]) : '';
        if (old.split('#')[0] === path) v = old;
      }
      document.cookie = 'zmp_back=' + encodeURIComponent(v) + '; domain=.zaymariepress.com; path=/; max-age=604800; SameSite=Lax; Secure';
    } catch (e) {}
  }
  var addQueue = Promise.resolve(); /* adds run one at a time, so quick clicks on several studies are all kept */
  function addToCart(id, b, onAdded) {
    if (b.classList.contains('is-added') || b.hasAttribute('disabled')) return;
    saveBack(b.closest ? b.closest('.study-card, .packet-hub-card, .para-card, .bb-tile, [data-cart]') : null);
    b.setAttribute('disabled', '');
    b.textContent = 'Adding…';
    addQueue = addQueue.then(function () {
      return fetch(SHOP + '/cartv2/add?' + COMMON + '&link=' + id + '&session_enabled=1', { mode: 'no-cors', credentials: 'include' })
        .then(function () {
          b.removeAttribute('disabled');
          b.classList.add('is-added');
          b.textContent = 'Added — View Cart';
          if (stale) { stale = false; try { sessionStorage.removeItem('zmpStale'); } catch (x) {} saveAdded([]); }
          var a = getAdded(); if (a.indexOf(id) < 0) { a.push(id); saveAdded(a); } paint();
          if (onAdded) onAdded();
        })
        .catch(function () { window.location.href = SHOP + '/b/' + id; });
    });
  }
  function markAdded(b, id) {
    if (getAdded().indexOf(id) < 0) return false;
    b.classList.add('is-added'); b.textContent = 'Added — View Cart'; return true;
  }
  function idOf(a) { var m = (a.getAttribute('href') || '').match(/cart_links%5B%5D=(\w+)/); return m ? m[1] : null; }
  function wire(a) {
    if (a.dataset.zmpCart) return;
    var id = idOf(a);
    if (!id || !/shop\.zaymariepress\.com\/buy\?/.test(a.getAttribute('href')) || BUNDLES.test(id)) return;
    a.dataset.zmpCart = '1';
    var b = document.createElement('a');
    b.className = 'zmp-cart-btn';
    b.href = SHOP + '/b/' + id;
    b.setAttribute('role', 'button');
    b.textContent = 'Add to Cart';
    b.addEventListener('click', function (e) {
      if (b.classList.contains('is-added')) { b.href = SHOP + '/cart'; return; }
      e.preventDefault();
      addToCart(id, b, function () { b.href = SHOP + '/cart'; });
    });
    if (markAdded(b, id)) b.href = SHOP + '/cart';
    a.insertAdjacentElement('afterend', b);
  }
  function wireCard(card) {
    var id = card.getAttribute('data-cart');
    if (!id || (BUNDLES.test(id) && !card.hasAttribute('data-bundle-ok')) || card.querySelector('.zmp-cart-btn')) return;
    var b = document.createElement('span');
    b.className = 'zmp-cart-btn';
    b.setAttribute('role', 'button');
    b.setAttribute('tabindex', '0');
    b.textContent = 'Add to Cart';
    function go(e) {
      e.preventDefault();
      e.stopPropagation();
      if (b.classList.contains('is-added')) { markAway(); window.location.href = SHOP + '/cart'; return; }
      addToCart(id, b);
    }
    b.addEventListener('click', go);
    b.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') go(e); });
    markAdded(b, id);
    (card.querySelector('.packet-hub-price') || card.querySelector('.para-meta') || card).appendChild(b);
  }
  function headerCart() {
    var nav = document.querySelector('.primary-nav');
    if (!nav || nav.querySelector('.zmp-cart-link')) return;
    var a = document.createElement('a');
    a.className = 'zmp-cart-link';
    a.href = SHOP + '/cart';
    a.setAttribute('aria-label', 'Cart');
    a.addEventListener('click', function () { saveBack(null); });
    a.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 4h2l2.4 11.2a1 1 0 0 0 1 .8h8.8a1 1 0 0 0 1-.8L20 8H6.2"/><circle cx="9.5" cy="20" r="1.2"/><circle cx="17" cy="20" r="1.2"/></svg><span class="zmp-cart-count" hidden></span>';
    nav.appendChild(a);
    badge = a.querySelector('.zmp-cart-count');
    /* On phones the menu list is folded away, so the cart also sits in the header bar beside MENU. */
    var bar = document.querySelector('.site-header .nav'), tg = bar && bar.querySelector('.menu-toggle');
    if (tg && !bar.querySelector('.zmp-cart-mobile')) {
      var m = document.createElement('a');
      m.className = 'zmp-cart-mobile';
      m.href = SHOP + '/cart';
      m.setAttribute('aria-label', 'Cart');
      m.addEventListener('click', function () { saveBack(null); });
      m.innerHTML = a.innerHTML;
      bar.insertBefore(m, tg);
      badge2 = m.querySelector('.zmp-cart-count');
    }
    paint();
  }
  /* Commentary Collection bundles: an "Add ... to cart" button directly beneath each Buy button. */
  /* Payhip bundles cannot be carted at the right price, so each bundle's Add to cart uses a matching regular product (same contents, same price). */
  var CART_OF = {'2ANy9':'i4xu2','E530p':'MEidm','ay4uA':'auOr4','w9L4t':'WZ72d','mq3FC':'cd3DA','qOIeh':'g3RK0','VqxJ5':'SpY3W','8CPrp':'yEh1F','pP4zW':'2xFHD','TQrs8':'Fiq9w','Sgz89':'hmSTt',
    /* Digital Studies collections */ 'EcW3u':'Jvwly','WFnSE':'9Klue','hYuPk':'suvkm','a3BIm':'daQCY','xAVhU':'Cnyut','XU4oF':'7C1sh','xnKLs':'WgOGV','IMeaG':'tBLYE',
    /* Current Library Edition (all 88 studies) */ 'KIODC':'hMZO7'};
  function wireBundle(a) {
    if (a.dataset.zmpCart) return;
    var id = CART_OF[idOf(a)];
    if (!id) return;
    a.dataset.zmpCart = '1';
    /* mark the card around this bundle, so "Continue shopping" in the shop brings the visitor back to it (see saveBack) */
    var box = a.closest('.collection-card, .com-complete-feature, .library-feature, article');
    if (box && !box.hasAttribute('data-cart')) box.setAttribute('data-cart', id);
    var label = (a.textContent || '').replace(/^Buy the\s+/, '').replace(/\s+bundle$/, '').trim();
    if (a.closest('.collection-card')) label = 'Collection';
    if (a.classList.contains('library-action')) label = 'Library Edition';
    var b = document.createElement('a');
    b.className = 'zmp-cart-btn zmp-bundle-cart';
    b.href = SHOP + '/b/' + id;
    b.setAttribute('role', 'button');
    b.style.cssText = 'display:block;width:fit-content;max-width:100%;box-sizing:border-box;margin:10px 0 0;padding:11px 18px;border:0;box-shadow:inset 0 0 0 2px #176b3a;font-weight:700;line-height:1.2;letter-spacing:normal;text-transform:none;text-align:left;white-space:normal';
    var cs = window.getComputedStyle(a); b.style.fontFamily = cs.fontFamily; b.style.fontSize = cs.fontSize;
    if (a.closest('.collection-card')) { /* same size as the Buy button above it: full width, same line height */ b.style.width = '100%'; b.style.lineHeight = cs.lineHeight; b.style.minHeight = a.offsetHeight + 'px'; b.style.display = 'flex'; b.style.alignItems = 'center'; }
    if (a.classList.contains('library-action')) { /* dark navy panel: white outline, centered, uppercase like the Buy button */ b.style.boxShadow = 'inset 0 0 0 2px #fff'; b.style.color = '#fff'; b.style.background = 'transparent'; b.style.margin = '12px auto 0'; b.style.textAlign = 'center'; b.style.textTransform = 'uppercase'; b.style.letterSpacing = '.06em'; b.style.fontSize = '.8rem'; b.style.textDecoration = 'none'; }
    var base = a.classList.contains('library-action') ? 'Add to cart' : 'Add the ' + label + ' to cart';
    b.textContent = base;
    b.addEventListener('click', function (e) {
      if (b.classList.contains('is-added')) { b.href = SHOP + '/cart'; return; }
      e.preventDefault();
      addToCart(id, b, function () { b.href = SHOP + '/cart'; });
    });
    if (markAdded(b, id)) b.href = SHOP + '/cart';
    a.insertAdjacentElement('afterend', b);
  }
  function run() {
    [].forEach.call(document.querySelectorAll('a[href*="shop.zaymariepress.com/"]'), wire);
    [].forEach.call(document.querySelectorAll('.packet-hub-card[data-cart], .para-card[data-cart], .study-card[data-cart], .bb-tile[data-cart]'), wireCard);
    function tuck() {
      [].forEach.call(document.querySelectorAll('.study-card > .zmp-cart-btn'), function (btn) {
        var c = btn.parentNode.querySelector('.study-card-content');
        if (c) { btn.style.margin = '10px 0 0'; btn.style.alignSelf = 'flex-start'; c.appendChild(btn); }
      });
    }
    tuck(); [100, 500, 1500].forEach(function (d) { setTimeout(tuck, d); });
    [].forEach.call(document.querySelectorAll('a.com-bundle-link, a.library-action, .collection-card a[href*="cart_links"]'), wireBundle);
    headerCart();
  }
  function loadSH() { if (document.querySelector('.rq-tbl') && !document.querySelector('script[src^="scroll-hint.js"]')) { var sh = document.createElement('script'); sh.src = 'scroll-hint.js?v=20261213-sh1'; document.head.appendChild(sh); } }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', loadSH); else loadSH();
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
