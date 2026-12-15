/* How the Four Views Read Revelation: interactive chapter comparison for eschatology.html.
   Content: assets/rv/rv-NN.js (one script per chapter, built from Production Dataset v1.1 by
   build-tools/eschatology-revelation-views/build.py). No framework, no network calls other than the
   same-origin chapter script. Chapter is kept in the hash as #revelation-N. */
(function () {
  'use strict';
  var root = document.getElementById('rv-app');
  if (!root) return;
  var VER = root.getAttribute('data-v') || '1';
  var SCHOOLS = ['Preterist', 'Historicist', 'Futurist', 'Idealist'];
  var SCLASS = { Preterist: 'pre', Historicist: 'his', Futurist: 'fut', Idealist: 'ide' };
  var TOTAL = 22;
  var RES = root.getAttribute('data-mode') === 'resource';
  var ANCHOR = RES ? 'rv-workspace' : 'revelation-views';
  var TABS = [['contains', 'What the Chapter Contains'], ['compare', 'Compare the Views'], ['vbv', 'Verse-by-Verse Overview'], ['differ', 'Where They Differ'], ['conn', 'Chapter Connections'], ['sources', 'Sources & Scope']];
  var state = { ch: 1, view: 'all', depth: 'overview', tab: 'contains' };
  var token = 0;
  var cur = null;
  var els = {};

  function h(tag, attrs, kids) {
    var e = document.createElement(tag);
    if (attrs) for (var k in attrs) {
      if (attrs[k] === false || attrs[k] == null) continue;
      if (k === 'text') e.textContent = attrs[k];
      else if (k === 'cls') e.className = attrs[k];
      else e.setAttribute(k, attrs[k] === true ? '' : attrs[k]);
    }
    if (kids) (Array.isArray(kids) ? kids : [kids]).forEach(function (c) {
      if (c == null || c === false) return;
      e.appendChild(typeof c === 'string' ? document.createTextNode(c) : c);
    });
    return e;
  }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  var uid = 0;
  function id(p) { uid += 1; return 'rv-' + p + '-' + uid; }

  /* ---------- loading ---------- */
  /* Presentation transform (the ONLY text change made at display time): capitalise the first letter and make sure a
     line ends in terminal punctuation (a trailing ; or , becomes a full stop). No words are added, removed or changed. */
  function norm(t) {
    if (typeof t !== 'string' || !t) return t;
    t = t.charAt(0).toUpperCase() + t.slice(1);
    if (/[;,:]$/.test(t)) return t.slice(0, -1) + '.';
    return /[.?!"”’]$/.test(t) ? t : t + '.';
  }
  function prep(d) {
    if (d._p) return d;
    d._p = 1;
    d.states.forEach(function (x) { x.t = norm(x.t); });
    ['withholds', 'tdns', 'overlap', 'differ'].forEach(function (k) { d[k] = d[k].map(norm); });
    d.conn.textual = d.conn.textual.map(norm); d.conn.structural = d.conn.structural.map(norm);
    Object.keys(d.views).forEach(function (s) {
      var v = d.views[s];
      v.reading = v.reading.map(norm); v.variations = v.variations.map(norm); v.scope = v.scope.map(norm);
    });
    return d;
  }
  function load(n) {
    return new Promise(function (res, rej) {
      if (window.RV && window.RV[n]) return res(prep(window.RV[n]));
      var s = document.createElement('script');
      s.src = 'assets/rv/rv-' + (n < 10 ? '0' : '') + n + '.js?v=' + VER;
      s.onload = function () { window.RV && window.RV[n] ? res(prep(window.RV[n])) : rej(); };
      s.onerror = function () { rej(); };
      document.head.appendChild(s);
    });
  }

  /* ---------- shell ---------- */

  /* topic finder */
  var TOPICS = null, TOPICS_LOADING = false;
  function stemW(w) { return w.replace(/(ing|ed|es|s)$/, ''); }
  function toks(t) { return (t.toLowerCase().match(/[a-z0-9]+/g) || []).filter(function (w) { return w.length > 2 || /^\d+$/.test(w); }).map(stemW); }
  var STOPW = { the: 1, and: 1, how: 1, what: 1, who: 1, are: 1, was: 1, for: 1, did: 1, does: 1, with: 1, that: 1, this: 1, about: 1, read: 1, mean: 1, mea: 1 };
  function loadTopics(cb) {
    if (TOPICS) return cb();
    if (TOPICS_LOADING) { setTimeout(function () { loadTopics(cb); }, 120); return; }
    TOPICS_LOADING = true;
    var sc = document.createElement('script'); sc.src = 'assets/rv/topics.js?v=' + (root.getAttribute('data-v') || '');
    sc.onload = function () { TOPICS = window.RVTOPICS; TOPICS_LOADING = false; cb(); };
    sc.onerror = function () { TOPICS_LOADING = false; cb(); };
    document.head.appendChild(sc);
  }
  function findTopics(q) {
    if (!TOPICS) return [];
    var ql = q.toLowerCase(), extra = '';
    Object.keys(TOPICS.s).forEach(function (k) { if (ql.indexOf(k) >= 0) extra += ' ' + TOPICS.s[k]; });
    var qt = toks(q).filter(function (w) { return !STOPW[w]; }), et = toks(extra).filter(function (w) { return !STOPW[w]; });
    var num = /^\s*(?:rev(?:elation)?\s*)?(\d{1,2})\s*$/i.exec(q);
    if (!qt.length && !et.length && !num) return [];
    var res = [];
    TOPICS.t.forEach(function (e) {
      var title = toks(e[2]), text = toks(e[3]), sc = 0;
      qt.forEach(function (w) { if (title.indexOf(w) >= 0) sc += 3; else if (text.indexOf(w) >= 0) sc += 1; });
      et.forEach(function (w) { if (title.indexOf(w) >= 0) sc += 1.2; else if (text.indexOf(w) >= 0) sc += 0.5; });
      if (qt.length > 1) { var hit = qt.filter(function (w) { return title.indexOf(w) >= 0 || text.indexOf(w) >= 0; }).length; if (hit < qt.length) sc *= 0.5; }
      if (num && e[0] === +num[1] && e[1] === 'contains') sc += 2;
      if (e[1] === 'differ') sc *= 0.9;
      if (sc > 0) res.push({ e: e, sc: sc });
    });
    res.sort(function (a, b) { return b.sc - a.sc || a.e[0] - b.e[0]; });
    return res.slice(0, 6);
  }
  function buildFinder() {
    var wrap = h('div', { cls: 'rv-find', role: 'search' });
    var lab = h('label', { cls: 'rv-q', 'for': 'rv-find-in', text: 'Find a topic' });
    var inp = h('input', { type: 'search', id: 'rv-find-in', cls: 'rv-find-in', placeholder: 'e.g. 666, millennium, two witnesses, Babylon', autocomplete: 'off', 'aria-controls': 'rv-find-out' });
    var out = h('ul', { id: 'rv-find-out', cls: 'rv-find-out', 'aria-live': 'polite' });
    var note = h('p', { cls: 'rv-find-note', id: 'rv-find-note' });
    var chips = h('div', { cls: 'rv-chips', role: 'group', 'aria-label': 'Example topics' });
    ['666', 'Millennium', 'Two witnesses', 'Babylon', 'Lake of fire', 'Seven churches', 'Armageddon', 'New Jerusalem'].forEach(function (t) {
      var b = h('button', { type: 'button', cls: 'rv-chip', text: t });
      b.addEventListener('click', function () { inp.value = t; run(); inp.focus(); });
      chips.appendChild(b);
    });
    wrap.appendChild(lab); wrap.appendChild(inp); wrap.appendChild(chips); wrap.appendChild(note); wrap.appendChild(out);
    var timer;
    function run() {
      out.textContent = ''; note.textContent = '';
      var q = inp.value.trim(); if (q.length < 2) return;
      loadTopics(function () {
        var r = findTopics(q);
        if (!r.length) { note.textContent = 'No match. Try a chapter number, a symbol such as seals or trumpets, or a name such as Babylon.'; return; }
        note.textContent = r.length + (r.length === 1 ? ' place' : ' places') + ' to look:';
        r.forEach(function (x) {
          var e = x.e, a = h('a', { href: '#revelation-' + e[0] + (e[1] === 'differ' ? '&tab=differ' : ''), text: e[2] });
          a.addEventListener('click', function (ev) {
            ev.preventDefault();
            state.tab = e[1]; go(e[0], { src: a, scroll: true });
          });
          out.appendChild(h('li', {}, [a, h('span', { cls: 'rv-find-ch', text: ' Revelation ' + e[0] + (e[1] === 'differ' ? ' · where views differ' : ' · what it contains') })]));
        });
      });
    }
    inp.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(run, 180); });
    inp.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') { inp.value = ''; run(); } });
    return wrap;
  }
  var DIFFN = [1,1,2,5,1,5,4,4,3,3,4,5,4,4,2,4,5,4,4,6,6,6];
  function isHot(n) { return DIFFN[n - 1] >= 5; }

  function fixHeadings(scope, base) {
    var last = base;
    scope.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(function (e) {
      var lv = +e.tagName.charAt(1); if (e.hasAttribute('aria-level')) e.removeAttribute('aria-level');
      if (lv > last + 1) { e.setAttribute('aria-level', String(last + 1)); lv = last + 1; }
      last = lv;
    });
  }
  function buildShell() {
    root.textContent = '';
    var nav = h('nav', { cls: 'rv-nav', 'aria-label': 'Revelation chapters' });
    var prev = h('button', { type: 'button', cls: 'rv-pn', id: 'rv-prev', text: '← Previous Chapter' });
    var next = h('button', { type: 'button', cls: 'rv-pn', id: 'rv-next', text: 'Next Chapter →' });
    var list = h('div', { cls: 'rv-chs', role: 'group', 'aria-label': 'Choose a chapter of Revelation' });
    var sel = h('select', { id: 'rv-sel', cls: 'rv-sel', 'aria-labelledby': 'rv-q-ch' });
    for (var i = 1; i <= TOTAL; i++) {
      list.appendChild(h('button', { type: 'button', cls: 'rv-chb' + (isHot(i) ? ' rv-hot' : ''), 'data-ch': i, 'aria-label': 'Revelation ' + i + (isHot(i) ? ', five or more places where the views differ' : ''), text: String(i) }));
      sel.appendChild(h('option', { value: i, text: 'Revelation ' + i + (isHot(i) ? ' \u25CF' : '') }));
    }
    nav.appendChild(h('p', { cls: 'rv-q', id: 'rv-q-ch', text: 'Which chapter?' }));
    nav.appendChild(h('div', { cls: 'rv-navtop' }, [prev, sel, next]));
    nav.appendChild(list);
    nav.appendChild(h('p', { cls: 'rv-hotkey' }, [h('i', { 'aria-hidden': 'true' }), document.createTextNode('Chapters with five or more places where the four views differ.')]));
    nav.appendChild(buildFinder());
    var cont = buildContinue(!!parseHash()); if (cont) nav.appendChild(cont);
    var status = h('div', { cls: 'rv-sr', id: 'rv-status', role: 'status', 'aria-live': 'polite' });
    var body = h('div', { id: 'rv-body', cls: 'rv-body' });
    root.appendChild(nav); root.appendChild(status);
    if (RES) root.appendChild(h('div', { id: 'rv-workspace', cls: 'rv-anchor' }));
    root.appendChild(body);
    els = { prev: prev, next: next, sel: sel, list: list, status: status, body: body };
    nav.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b || b.disabled) return;
      if (b === prev) go(state.ch - 1, { src: b });
      else if (b === next) go(state.ch + 1, { src: b });
      else if (b.getAttribute('data-ch')) go(+b.getAttribute('data-ch'), { src: b });
    });
    sel.addEventListener('change', function () { go(+sel.value, { src: sel }); });
  }
  function syncNav() {
    if (window.rvStickyUpd) window.rvStickyUpd();
    els.prev.disabled = state.ch <= 1;
    els.next.disabled = state.ch >= TOTAL;
    els.prev.setAttribute('aria-label', state.ch > 1 ? 'Previous chapter, Revelation ' + (state.ch - 1) : 'Previous chapter (none: this is Revelation 1)');
    els.next.setAttribute('aria-label', state.ch < TOTAL ? 'Next chapter, Revelation ' + (state.ch + 1) : 'Next chapter (none: this is Revelation 22)');
    els.sel.value = state.ch;
    Array.prototype.forEach.call(els.list.children, function (b) {
      var on = +b.getAttribute('data-ch') === state.ch;
      if (on) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
    });
  }

  /* ---------- navigation ---------- */
  function go(n, o) {
    o = o || {};
    if (n < 1 || n > TOTAL || isNaN(n)) return;
    state.ch = n; syncNav();
    var t = ++token;
    els.body.setAttribute('aria-busy', 'true');
    if (!(window.RV && window.RV[n])) els.body.textContent = 'Loading Revelation ' + n + '…';
    load(n).then(function (d) {
      if (t !== token) return;
      cur = d; render(); fixHeadings(els.body, 2);
      els.body.removeAttribute('aria-busy');
      announce(d.label + ' loaded.');
      if (o.replace !== false) writeHash(); else { try { localStorage.setItem('rv-last', hashFor(state.ch)); } catch (e) {} }
      /* keep keyboard focus; if the control just became disabled, move to its partner */
      if (o.src && o.src.disabled) { (o.src === els.next ? els.prev : els.next).focus(); }
      if (o.focusHeading) { var hd = document.getElementById('rv-ch-h'); if (hd) { hd.focus({ preventScroll: true }); hd.scrollIntoView(); } }
      else if (o.scroll) { var a = document.getElementById(ANCHOR); if (a) a.scrollIntoView(); }
      else if (o.src) { var hh = document.getElementById('rv-ch-h'); if (hh && hh.getBoundingClientRect().top < 110) hh.scrollIntoView(); }
    }).catch(function () {
      if (t !== token) return;
      els.body.removeAttribute('aria-busy');
      els.body.textContent = '';
      els.body.appendChild(h('div', { cls: 'rv-err' }, [
        h('p', { text: 'This chapter could not be loaded. Check your connection and try again.' }),
        h('button', { type: 'button', cls: 'rv-btn', text: 'Try again', onclick: null })
      ]));
      els.body.querySelector('button').addEventListener('click', function () { go(n, o); });
    });
  }
  function announce(m) { els.status.textContent = ''; setTimeout(function () { els.status.textContent = m; }, 40); }
  function viewName() { return state.view === 'all' ? 'all four views' : cap(state.view) + ' view'; }

  /* ---------- helpers for content ---------- */
  function paras(arr, cls) { return arr.map(function (t) { return h('p', { cls: cls, text: t }); }); }
  function panel(title, kids, cls) {
    var hid = id('h');
    var s = h('section', { cls: 'rv-panel ' + (cls || ''), 'aria-labelledby': hid });
    s.appendChild(h('h4', { id: hid, text: title }));
    kids.forEach(function (k) { if (k) s.appendChild(k); });
    return s;
  }
  function spans(gids) {
    var out = [];
    (gids || []).forEach(function (g) {
      cur.groups.forEach(function (x) { if (x.id === g && out.indexOf(x.span) < 0) out.push(x.span); });
    });
    return out.join('; ');
  }

  /* ---------- render chapter ---------- */
  function render() {
    var d = cur, n = d.n, b = els.body;
    b.textContent = '';
    var out = { contains: [], insights: [], compare: [], differ: [], conn: [], sources: [] };
    function put(k, node) { if (RES) out[k].push(node); else b.appendChild(node); }
    var swp = h('div', { cls: 'rv-swipe' });
    swp.appendChild(h('h3', { id: 'rv-ch-h', cls: 'rv-chh', tabindex: '-1', text: d.label }));
    swp.appendChild(h('p', { cls: 'rv-swhint', text: '\u2190 Swipe here to change chapter \u2192' }));
    b.appendChild(swp);
    var sx = 0, sy = 0;
    swp.addEventListener('touchstart', function (e) { var t = e.touches[0]; sx = t.clientX; sy = t.clientY; }, { passive: true });
    swp.addEventListener('touchend', function (e) { var t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy; if (Math.abs(dx) > 70 && Math.abs(dy) < 40) go(state.ch + (dx < 0 ? 1 : -1), { focusHeading: true }); }, { passive: true });
    var cp = h('button', { type: 'button', cls: 'rv-copy', text: 'Copy link to this view' });
    cp.addEventListener('click', function () {
      var u = location.href.split('#')[0] + hashFor(state.ch), done = function () { cp.textContent = 'Link copied'; setTimeout(function () { cp.textContent = 'Copy link to this view'; }, 2200); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(u).then(done, function () { window.prompt('Copy this link:', u); });
      else window.prompt('Copy this link:', u);
    });
    swp.appendChild(h('p', { cls: 'rv-copyp' }, [cp]));

    /* B. contains */
    var gl = h('ol', { cls: 'rv-groups' });
    d.groups.forEach(function (g) {
      var drillId = id('drill');
      var li = h('li', { cls: 'rv-group', 'data-gid': g.id }, [
        h('div', { cls: 'rv-ghead' }, [h('h5', { text: g.title }), h('span', { cls: 'rv-span', text: 'Revelation ' + g.span })]),
        h('p', { text: g.summary }),
        h('div', { cls: 'rv-drill', id: drillId })
      ]);
      if (RES) {
        var dr = li.querySelector('.rv-drill'); dr.hidden = true;
        var tg = h('button', { type: 'button', cls: 'rv-tog', 'aria-expanded': 'false', 'aria-controls': drillId }, [h('span', { cls: 'rv-tc', 'aria-hidden': 'true', text: '▸' }), h('span', { cls: 'rv-tt', text: 'Show how the views address this passage' })]);
        tg.addEventListener('click', function () { setDrill(li, dr.hidden); });
        li.insertBefore(tg, dr);
      }
      gl.appendChild(li);
    });
    var allBtn = null;
    if (RES) {
      allBtn = h('button', { type: 'button', cls: 'rv-btn rv-allbtn', 'aria-pressed': 'false', text: 'Show all passages’ views' });
      allBtn.addEventListener('click', function () {
        var open = allBtn.getAttribute('aria-pressed') !== 'true';
        Array.prototype.forEach.call(root.querySelectorAll('.rv-group'), function (li) { setDrill(li, open); });
        allBtn.setAttribute('aria-pressed', open ? 'true' : 'false'); allBtn.textContent = open ? 'Hide all passages’ views' : 'Show all passages’ views';
      });
    }
    put('contains', panel('What ' + d.label + ' Contains', [h('p', { cls: 'rv-lead', text: 'The chapter’s content in the order it appears. This comes first, so that no person, figure or event is left out to simplify a viewpoint. Open a passage to see how each view addresses it.' }), allBtn, gl], 'rv-contains'));

    /* C. states */
    if (d.states.length) {
      var ul = h('ul', { cls: 'rv-list' });
      d.states.forEach(function (s) {
        var tag = (s.p !== 'CHAPTER_LEVEL' && s.g && s.g.length) ? spans(s.g) : '';
        var t = s.t;
        ul.appendChild(h('li', null, [t, tag ? h('span', { cls: 'rv-ref', text: ' Revelation ' + tag }) : null]));
      });
      put('insights', panel('What the Text Explicitly States', [h('p', { cls: 'rv-lead', text: 'What ' + d.label + ' itself says, names or identifies, before any interpreter’s reading.' }), ul], 'rv-states'));
    }

    /* D. withholds */
    if (d.withholds.length) {
      put('insights', panel('What the Text Explicitly Withholds', [h('p', { cls: 'rv-lead', text: 'Here the chapter itself says that something is concealed or is not to be written.' })].concat(paras(d.withholds)), 'rv-withholds'));
    }

    /* E. does not specify */
    if (d.tdns.length) {
      var tl = h('ul', { cls: 'rv-list' });
      d.tdns.forEach(function (t) { tl.appendChild(h('li', { text: t })); });
      var det = h('details', { cls: 'rv-disc' }, [h('summary', { text: 'Points the text does not settle (' + d.tdns.length + ')' }), tl]);
      if (d.tdns.length <= 4) det.setAttribute('open', '');
      put('insights', panel('What the Text Does Not Specify', [h('p', { cls: 'rv-lead', text: 'These are points the chapter leaves unsettled. Where an interpreter supplies an answer, it is an inference from the text and not a statement of it.' }), det], 'rv-tdns'));
    }

    /* F. compare */
    put('compare', buildCompare());

    /* G. overlap */
    if (d.overlap.length) put('compare', panel('Points of Overlap', paras(d.overlap), 'rv-overlap'));

    /* H. differ */
    if (d.differ.length) {
      var dl = h('div', { cls: 'rv-diffs' });
      d.differ.forEach(function (t, i) { dl.appendChild(diffCard(t, d.n + ':' + i)); });
      put('differ', panel('Where Interpreters Differ', [h('p', { cls: 'rv-lead', text: 'Each question below is one the sources answer differently. The answers are listed as the sources give them; none is marked as correct.' }), dl], 'rv-differ'));
    }

    /* I. connections */
    var ck = [];
    if (d.conn.textual.length) ck.push(h('h5', { text: 'Textual Connections' }), h('p', { cls: 'rv-lead', text: 'Links the text of the chapter itself makes to other passages.' })), ck.push.apply(ck, paras(d.conn.textual, 'rv-tpara'));
    if (d.conn.structural.length) ck.push(h('h5', { cls: 'rv-conn-i', text: 'Interpretive Structural Connections' }), h('p', { cls: 'rv-lead', text: 'How interpreters relate this chapter to the rest of the book. These are readings of the structure, not statements of the text.' })), ck.push.apply(ck, paras(d.conn.structural, 'rv-ipara'));
    if (ck.length) put('conn', panel('Chapter Connections', ck, 'rv-conn'));

    /* J. sources */
    put('sources', sourcesPanel());

    /* bottom nav */
    if (RES) buildWorkspace(out);
    var bn = h('div', { cls: 'rv-bottomnav' }, [
      h('button', { type: 'button', cls: 'rv-pn', disabled: n <= 1, text: n > 1 ? '← Previous Chapter (' + (n - 1) + ')' : '← Previous Chapter' }),
      h('button', { type: 'button', cls: 'rv-pn', disabled: n >= TOTAL, text: n < TOTAL ? 'Next Chapter (' + (n + 1) + ') →' : 'Next Chapter →' })
    ]);
    bn.children[0].addEventListener('click', function () { go(n - 1, { focusHeading: true }); });
    bn.children[1].addEventListener('click', function () { go(n + 1, { focusHeading: true }); });
    b.appendChild(bn);
    renderCards(); renderDrill();
  }

  var SCH_RE = /(Preterist|Historicist|Futurist|Idealist)/;
  /* verses each "Where Interpreters Differ" question concerns (chapter:index), used to fill missing views from the verse-by-verse overview */
  var DSPAN = {
    '2:0':'2:1 2:7','3:0':'3:10','3:1':'3:1','4:0':'4:4','4:1':'4:2-3','4:2':'4:5','4:3':'4:1','4:4':'4:6-8',
    '6:2':'6:9-11','6:4':'6:15-17','7:2':'7:14','7:3':'7:1-3','8:0':'8:1-2','8:2':'8:3-5','8:3':'8:10-11',
    '9:1':'9:1-3','9:2':'9:13-19','10:2':'10:5-7','11:0':'11:1-2','11:1':'11:2-3','11:3':'11:7-10',
    '12:0':'12:1-2','12:2':'12:6','12:3':'12:7-9','12:4':'12:13-17','13:1':'13:3-4','13:3':'13:18',
    '14:1':'14:1-5','14:2':'14:6-7','14:3':'14:14-20','15:0':'15:1','15:1':'15:1','16:1':'16:1-2','16:2':'16:12-16',
    '16:3':'16:17-21','17:2':'17:11','17:4':'17:15-18','18:1':'18:4-5','18:2':'18:11-19','18:3':'18:21-24',
    '19:1':'19:11-13','19:2':'19:19-21','19:3':'19:14-16','20:1':'20:1-3','20:2':'20:4-6','20:3':'20:4-6',
    '20:4':'20:7-10','20:5':'20:11-13','21:0':'21:1-2','21:2':'21:15-21','21:3':'21:12-14','21:4':'21:22-27',
    '21:5':'21:1-2','22:0':'22:1-2','22:1':'22:1-2','22:3':'22:12-15','22:4':'22:16-17','22:5':'22:8-9'
  };
  function fillDiff(box, key, have) {
    var sp = DSPAN[key]; if (!sp) return;
    var n = cur.n, missing = SCHOOLS.filter(function (s) { return have.indexOf(s) < 0; });
    if (!missing.length) return;
    function go() {
      if (!cur || cur.n !== n || !window.RVV || !window.RVV[n]) return;
      var rows = []; sp.split(' ').forEach(function (p) { ovRows(p).forEach(function (r) { if (rows.indexOf(r) < 0) rows.push(r); }); });
      if (!rows.length) return;
      var dl = h('dl', { cls: 'rv-dr rv-dr-ov' });
      missing.forEach(function (s) {
        var i = SCHOOLS.indexOf(s), dd = h('dd');
        rows.forEach(function (r) { if (r.v[i]) dd.appendChild(h('p', { cls: 'rv-dx' }, [rows.length > 1 ? h('b', { text: r.r + ' ' }) : null, r.v[i]])); });
        dl.appendChild(h('div', { cls: 'rv-drow rv-ovrow rv-s-' + SCLASS[s] }, [h('dt', null, [h('span', { cls: 'rv-dot', 'aria-hidden': 'true' }), s]), dd]));
      });
      box.appendChild(h('p', { cls: 'rv-vtm rv-ovn rv-dnote', text: 'Added from the verse-by-verse overview (' + rows.map(function (r) { return r.r; }).join(', ') + '). Not tied to a verified source for this question.' }));
      box.appendChild(dl);
    }
    if (window.RVV && window.RVV[n]) go();
    else loadAsset('RVV', n, 'assets/rv/vv-' + (n < 10 ? '0' : '') + n + '.js').then(go, function () {});
  }
  function diffCard(t, key) {
    var c = h('div', { cls: 'rv-diff' }), ci = t.indexOf(': ');
    var head = ci > 0 ? t.slice(0, ci) : '', body = ci > 0 ? t.slice(ci + 2).replace(/\.$/, '') : '';
    var hm = /^(.+?) (is|are) read in /.exec(head);
    if (hm) {
      var parts = body.split(/;\s+(?=(?:the|a|one|another)\b[^;]*?\b(?:Preterist|Historicist|Futurist|Idealist)\b)/), rows = [], ok = true;
      if (parts.length === 1 && !SCH_RE.test(parts[0])) { var hs = SCH_RE.exec(head); if (hs) parts[0] = 'the ' + hs[1] + ' readings: ' + parts[0]; }
      parts.forEach(function (p) {
        var sm = SCH_RE.exec(p); if (!sm) { ok = false; return; }
        rows.push([sm[1], p.charAt(0).toUpperCase() + p.slice(1)]);
      });
      if (ok && rows.length) {
        var subj = hm[1], q = /^The /.test(subj) ? 'How ' + hm[2] + ' the ' + subj.slice(4).replace(/^./, function (c) { return c; }) + ' read?' : subj + ' — how is it read?';
        c.appendChild(h('h6', { cls: 'rv-q', text: q }));
        var dl = h('dl', { cls: 'rv-dr' });
        rows = rows.map(function (r, i) { return [r, i]; }).sort(function (a, b) { return (SCHOOLS.indexOf(a[0][0]) - SCHOOLS.indexOf(b[0][0])) || (a[1] - b[1]); }).map(function (x) { return x[0]; });
        rows.forEach(function (r) { dl.appendChild(h('div', { cls: 'rv-drow rv-s-' + SCLASS[r[0]] }, [h('dt', null, [h('span', { cls: 'rv-dot', 'aria-hidden': 'true' }), r[0]]), h('dd', { text: r[1] })])); });
        c.appendChild(dl); fillDiff(c, key, rows.map(function (r) { return r[0]; })); return c;
      }
    }
    c.appendChild(h('p', { text: t }));
    fillDiff(c, key, SCHOOLS.filter(function (x) { return t.indexOf(x) >= 0; })); return c;
  }

  /* ---------- compare ---------- */
  function radio(name, val, label, checked, onchange) {
    var i = h('input', { type: 'radio', name: name, value: val, checked: checked ? true : false });
    i.addEventListener('change', function () { if (i.checked) onchange(val); });
    return h('label', { cls: 'rv-rad' }, [i, h('span', { text: label })]);
  }
  function buildCompare() {
    var hid = id('h');
    var s = h('section', { cls: 'rv-panel rv-compare', 'aria-labelledby': hid });
    s.appendChild(h('h4', { id: hid, text: 'Compare the Views' }));
    if (cur.n === 20) {
      s.appendChild(h('p', { cls: 'rv-r20' }, [
        'Revelation 20 overlaps strongly with the millennial positions compared earlier on this page. The four interpretive approaches shown here do not map one-to-one onto those millennial positions. ',
        h('a', { href: RES ? 'eschatology.html#millennium' : '#millennium', text: 'See the millennial views' }), '.'
      ]));
    }
    if (!RES) s.appendChild(controls());
    s.appendChild(h('div', { id: 'rv-cards', cls: 'rv-cards' }));
    return s;
  }
  function controls() {
    var f1 = h('fieldset', { cls: 'rv-fs' }, [h('legend', { text: RES ? 'Which interpretive view?' : 'Compare' })]);
    [['all', 'All Four'], ['Preterist', 'Preterist'], ['Historicist', 'Historicist'], ['Futurist', 'Futurist'], ['Idealist', 'Idealist']].forEach(function (x) {
      f1.appendChild(radio('rv-view', x[0] === 'all' ? 'all' : x[0].toLowerCase(), x[1], state.view === (x[0] === 'all' ? 'all' : x[0].toLowerCase()), function (v) { state.view = v; writeHash(); renderCards(); renderDrill(); announce('Showing ' + viewName() + ', ' + state.depth + '.'); }));
    });
    var f2 = h('fieldset', { cls: 'rv-fs' }, [h('legend', { text: 'Depth' })]);
    [['overview', 'Overview'], ['detailed', 'Detailed']].forEach(function (x) {
      f2.appendChild(radio('rv-depth', x[0], x[1], state.depth === x[0], function (v) { setDepth(v); announce('Showing ' + viewName() + ', ' + state.depth + '.'); }));
    });
    return h('div', { cls: 'rv-ctl' }, [f1, f2]);
  }
  function setDepth(v) {
    state.depth = v; writeHash();
    var r = root.querySelector('input[name="rv-depth"][value="' + v + '"]'); if (r) r.checked = true;
    renderCards(); renderDrill();
  }

  var STAT = window.__rvStat = { cut: 0, kept: 0 };
  function shorten(t, det) {
    if (det) return { t: t, cut: false };
    var p = t.split(/(?<=[.?!])\s+(?=[A-Z"“])/);
    if (p.length <= 2) return { t: t, cut: false };
    if (/\b(another|other|differ|divide|diverge)\b/i.test(t)) { STAT.kept++; return { t: t, cut: false }; }
    STAT.cut++; return { t: p.slice(0, 2).join(' '), cut: true };
  }
  function schoolCard(s) {
    var v = cur.views[s], det = state.depth === 'detailed';
    var hid = id('h'), c = SCLASS[s];
    var card = h('section', { cls: 'rv-card rv-s-' + c, 'aria-labelledby': hid });
    card.appendChild(h('h5', { id: hid }, [h('span', { cls: 'rv-dot', 'aria-hidden': 'true' }), s]));
    card.appendChild(h('p', { cls: 'rv-lab', text: 'Reading represented here' }));
    var lines = v.reading.slice(), moreN = 0;
    if (!det && lines.length > 3) { moreN = lines.length - 3; lines = lines.slice(0, 3); }
    var kp = h('ul', { cls: 'rv-kp' });
    lines.forEach(function (t) {
      var r = shorten(t, det), m = /^((?:\d+:)?\d+(?:[–-]\d+)?(?::\d+)?):\s+(.*)$/.exec(r.t);
      kp.appendChild(h('li', null, m ? [h('b', { cls: 'rv-vref', text: m[1] }), ' ' + m[2]] : [r.t]));
      if (r.cut) moreN += 0;
    });
    card.appendChild(kp);
    if (!det && moreN > 0) card.appendChild(h('p', { cls: 'rv-moredet', text: moreN + ' more passage ' + (moreN === 1 ? 'reading is' : 'readings are') + ' shown in Detailed, and every passage above shows this view.' }));
    if (v.variations.length) {
      if (det) {
        card.appendChild(h('p', { cls: 'rv-lab', text: 'Variations Within This View' }));
        var ul = h('ul', { cls: 'rv-list' });
        v.variations.forEach(function (t) { ul.appendChild(h('li', { text: t })); });
        card.appendChild(ul);
      } else {
        var btn = h('button', { type: 'button', cls: 'rv-link', text: 'Variations within this view are shown in Detailed (' + v.variations.length + ')' });
        btn.addEventListener('click', function () {
          setDepth('detailed'); announce('Showing ' + viewName() + ', detailed.');
          /* the button is replaced by the re-render: put focus on this card's variations label so focus is not lost */
          var cs = root.querySelector('.rv-s-' + SCLASS[s]);
          var lab = cs && Array.prototype.filter.call(cs.querySelectorAll('.rv-lab'), function (x) { return x.textContent === 'Variations Within This View'; })[0];
          if (lab) { lab.setAttribute('tabindex', '-1'); lab.focus(); }
        });
        card.appendChild(h('p', { cls: 'rv-varhint' }, [btn]));
      }
    }
    var d2 = h('details', { cls: 'rv-disc rv-scope' }, [h('summary', { text: 'Sources & Scope' })]);
    if (det) d2.setAttribute('open', '');
    d2.appendChild(sourceRecord(s, v));
    card.appendChild(d2);
    return card;
  }
  function renderCards() {
    var box = document.getElementById('rv-cards'); if (!box) return;
    box.textContent = '';
    var list = state.view === 'all' ? SCHOOLS : [cap(state.view)];
    box.className = 'rv-cards' + (state.view === 'all' ? ' rv-all' : ' rv-one');
    if (state.view !== 'all') box.appendChild(h('p', { cls: 'rv-viewnote', text: 'Showing the ' + cap(state.view) + ' view only. The chapter’s text is unchanged.' }));
    list.forEach(function (s) { box.appendChild(schoolCard(s)); });
  }
  /* passage-by-passage: every group shows all four views */
  var LVL = { EXACT: 'Direct treatment', MULTI: 'Direct treatment of these elements', GROUP: 'Broader treatment of this passage', CHAPTER_APPLIED: 'Reading applied from the chapter treatment', NO_SEPARATE_TREATMENT: 'Source coverage' };
  var LCODE = { EXACT: 'EXACT', MULTI: 'MULTI', GROUP: 'GROUP' };
  function vrng(s) {
    var m = /^(\d+):(\d+)(?:-(?:(\d+):)?(\d+))?$/.exec(String(s).replace(/\u2013/g, '-').trim());
    if (!m) return null;
    var c = +m[1], a = +m[2];
    return m[4] == null ? [c, a, c, a] : [c, a, m[3] ? +m[3] : c, +m[4]];
  }
  function ovRows(span) {
    var rows = window.RVV && window.RVV[cur.n], sp = vrng(span), out = [];
    if (!rows || !sp) return out;
    rows.forEach(function (r) {
      var q = vrng(r.r);
      if (q && (sp[0] < q[2] || (sp[0] === q[2] && sp[1] <= q[3])) && (q[0] < sp[2] || (q[0] === sp[2] && q[1] <= sp[3]))) out.push(r);
    });
    return out;
  }
  function renderDrill() {
    if (cur && !(window.RVV && window.RVV[cur.n])) {
      var nn = cur.n;
      loadAsset('RVV', nn, 'assets/rv/vv-' + (nn < 10 ? '0' : '') + nn + '.js').then(function () { if (cur && cur.n === nn) renderDrill(); }, function () {});
    }
    var det = state.depth === 'detailed';
    var list = state.view === 'all' ? SCHOOLS : [cap(state.view)];
    Array.prototype.forEach.call(root.querySelectorAll('.rv-group'), function (li) {
      var box = li.querySelector('.rv-drill'); box.textContent = '';
      var gid = li.getAttribute('data-gid'), g = null;
      cur.groups.forEach(function (x) { if (x.id === gid) g = x; });
      if (!g || !g.vt) return;
      var hid = id('vt');
      var wrap = h('div', { cls: 'rv-vt' + (list.length === 1 ? ' rv-vt1' : ''), role: 'group', 'aria-labelledby': hid });
      wrap.appendChild(h('h6', { id: hid, cls: 'rv-vth', text: list.length === 1 ? 'How the ' + list[0] + ' View Addresses This Passage' : 'How the Views Address This Passage' }));
      if (!(window.RVV && window.RVV[cur.n]) && list.length === 4 && SCHOOLS.every(function (s) { return g.vt[s].l === 'NO_SEPARATE_TREATMENT'; })) {
        /* all four slots lack separate treatment: one shared notice, the four statuses kept in a disclosure */
        var sh = h('div', { cls: 'rv-shared' });
        sh.appendChild(h('p', { cls: 'rv-sh-t', text: 'No separate treatment of this passage was verified in the selected sources for any of the four views.' }));
        var dd2 = h('details', { cls: 'rv-disc rv-sh-d' }, [h('summary', { text: 'View source-coverage details' })]);
        var ul2 = h('ul', { cls: 'rv-list rv-sh-l' });
        SCHOOLS.forEach(function (s2) { ul2.appendChild(h('li', null, [h('b', { text: s2 + ': ' }), g.vt[s2].t])); });
        dd2.appendChild(ul2);
        dd2.appendChild(h('p', { cls: 'rv-note', text: 'This describes the sources used for this comparison. It does not mean the interpretive tradition has no reading of the passage.' }));
        sh.appendChild(dd2);
        wrap.appendChild(sh); box.appendChild(wrap);
        return;
      }
      var dl = h('dl', { cls: 'rv-vtl' });
      list.forEach(function (s) {
        var t = g.vt[s], c = SCLASS[s], ns = t.l === 'NO_SEPARATE_TREATMENT';
        var item = h('div', { cls: 'rv-vti rv-s-' + c + (ns ? ' rv-ns' : '') });
        item.appendChild(h('dt', null, [h('span', { cls: 'rv-dot', 'aria-hidden': 'true' }), s]));
        var dd = h('dd');
        var orows = ns ? ovRows(g.span) : [];
        if (ns && orows.length) {
          item.className = 'rv-vti rv-s-' + c + ' rv-ov';
          orows.forEach(function (r) {
            var i = SCHOOLS.indexOf(s);
            dd.appendChild(h('p', { cls: 'rv-vtx' }, [orows.length > 1 ? h('b', { text: r.r + ' ' }) : null, r.v[i]]));
          });
          dd.appendChild(h('p', { cls: 'rv-vtm rv-ovn', text: 'Overview summary of this approach. Not tied to a verified source for this passage.' }));
        } else if (ns) {
          dd.appendChild(h('p', { cls: 'rv-vtx rv-vtns' }, [
            h('span', { cls: 'rv-nsl', text: t.t }),
            h('span', { cls: 'rv-nss', 'aria-hidden': 'true', text: 'No separate treatment verified in the sources used here.' })
          ]));
        } else {
          var sr = shorten(t.t, det);
          dd.appendChild(h('p', { cls: 'rv-vtx', text: sr.t }));
          if (sr.cut) dd.appendChild(h('p', { cls: 'rv-vtm', text: 'Fuller wording in Detailed.' }));
          if (t.n === 'BROAD') dd.appendChild(h('p', { cls: 'rv-vtm', text: 'Broader chapter reading applied here.' }));
          if (det && t.s.length) dd.appendChild(h('p', { cls: 'rv-vtm', text: 'Sources for this passage: ' + t.s.join(', ') }));
          if (det && t.n && t.n !== 'BROAD') dd.appendChild(h('p', { cls: 'rv-vtm', text: t.n }));
        }
        item.appendChild(dd); dl.appendChild(item);
      });
      wrap.appendChild(dl); box.appendChild(wrap);
    });
  }


  /* ---------- resource workspace (standalone page): five sections, one visible at a time ---------- */
  function setDrill(li, open) {
    var dr = li.querySelector('.rv-drill'), tg = li.querySelector('.rv-tog'); if (!dr || !tg) return;
    dr.hidden = !open; tg.setAttribute('aria-expanded', open ? 'true' : 'false');
    tg.querySelector('.rv-tc').textContent = open ? '▾' : '▸';
    tg.querySelector('.rv-tt').textContent = open ? 'Hide how the views address this passage' : 'Show how the views address this passage';
  }
  function insightsPanel(nodes) {
    if (!nodes.length) return null;
    var hid = id('h');
    var s = h('section', { cls: 'rv-panel rv-insights', 'aria-labelledby': hid });
    s.appendChild(h('h4', { id: hid, text: 'Text Insights' }));
    s.appendChild(h('p', { cls: 'rv-lead', text: 'What the chapter itself states, withholds and leaves unspecified, kept apart from any interpreter’s reading. Open each to read it.' }));
    var cls = { 'rv-states': 'What the Text Explicitly States', 'rv-withholds': 'What the Text Explicitly Withholds', 'rv-tdns': 'What the Text Does Not Specify' };
    nodes.forEach(function (n) {
      var title = n.querySelector('h4'); var t = title ? title.textContent : '';
      if (title) title.parentNode.removeChild(title);
      var det = h('details', { cls: 'rv-disc rv-ti' }, [h('summary', { text: t })]);
      n.className = 'rv-ti-in'; det.appendChild(n);
      s.appendChild(det);
    });
    return s;
  }
  var SRCINFO = {
    Russell: ['J. Stuart Russell', 'The Parousia'],
    Stuart: ['Moses Stuart', 'A Commentary on the Apocalypse'],
    Gentry: ['K. L. Gentry Jr.', 'Postmillennial Worldview articles on Revelation'],
    Barnes: ['Albert Barnes', 'Notes on the Bible (Revelation)'],
    Newton: ['Isaac Newton', 'Observations upon the Prophecies of Daniel, and the Apocalypse of St. John'],
    Ironside: ['H. A. Ironside', 'Lectures on the Book of Revelation'],
    Walvoord: ['John F. Walvoord', 'The Revelation of Jesus Christ'],
    Hoeksema: ['Herman Hoeksema', 'Behold, He Cometh!'],
    Hendriksen: ['William Hendriksen', 'More Than Conquerors']
  };
  function sourceRecord(sc, v) {
    var names = [], works = [];
    v.used.forEach(function (k) {
      var i = SRCINFO[k] || [k, null];
      names.push(i[0]); if (i[1] && works.indexOf(i[1]) < 0) works.push(i[1]);
    });
    var one = v.used.length === 1;
    var scope = 'This chapter\u2019s ' + sc + ' reading is based on ' + (one ? 'one directly verified source' : v.used.length + ' directly verified sources') + '. ';
    if (!one && v.variations.length) scope += 'Where they differ, the variation is preserved in the comparison. ';
    scope += 'Other ' + sc + ' interpretations may differ. Where a passage has no verified treatment, the card shows a summary from the verse-by-verse overview and labels it as such.';
    var box = h('dl', { cls: 'rv-srcrec' });
    [['Sources represented', names.join(', ')], [works.length === 1 ? 'Work' : 'Works', works.join('; ')], ['Scope', scope]].forEach(function (r) {
      if (!r[1]) return;
      box.appendChild(h('dt', { text: r[0] })); box.appendChild(h('dd', { text: r[1] }));
    });
    box.appendChild(h('dt', { text: 'Range within the view' }));
    var rg = h('dd', null, [sc + ' interpreters differ among themselves. See how: ']);
    [['writers', 'Classical and Modern Writers'], ['debates', 'Scholars and Debates']].forEach(function (x, i) {
      if (i) rg.appendChild(document.createTextNode(' \u00b7 '));
      rg.appendChild(h('a', { href: '#rv-lib-' + x[0], cls: 'rv-rangelink', 'data-school': sc, 'data-sec': x[0], text: x[1] }));
    });
    box.appendChild(rg);
    return box;
  }
  function openLib(sc, sec) {
    var d = document.getElementById('rv-lib-' + sec); if (!d) return;
    d.open = true;
    var tries = 0;
    (function wait() {
      var hits = [].filter.call(d.querySelectorAll('details.rv-ld'), function (x) { return x.querySelector('summary').textContent.indexOf(sc) >= 0; });
      if (!hits.length && tries++ < 40) return setTimeout(wait, 100);
      hits.forEach(function (x) { x.open = true; });
      (hits[0] || d).scrollIntoView({ behavior: 'smooth', block: 'start' });
    })();
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('.rv-rangelink'); if (!a) return;
    e.preventDefault(); openLib(a.getAttribute('data-school'), a.getAttribute('data-sec'));
  });
  function scopePanel() {
    var hid = id('h');
    var s = h('section', { cls: 'rv-panel rv-scopes', 'aria-labelledby': hid });
    s.appendChild(h('h4', { id: hid, text: 'Sources & Scope by View' }));
    s.appendChild(h('p', { cls: 'rv-lead', text: 'For each view: what the directly verified sources cover here, and where the coverage is limited. Interpreters are named only in these source disclosures.' }));
    SCHOOLS.forEach(function (sc) {
      var v = cur.views[sc];
      var det = h('details', { cls: 'rv-disc rv-scope rv-s-' + SCLASS[sc] }, [h('summary', null, [h('span', { cls: 'rv-dot', 'aria-hidden': 'true' }), ' ' + sc])]);
      det.appendChild(sourceRecord(sc, v));
      s.appendChild(det);
    });
    return s;
  }
  function buildWorkspace(out) {
    var b = els.body, d = cur;
    var n = d.groups.length;
    b.appendChild(h('p', { cls: 'rv-orient', text: d.label + ' has ' + n + ' passage group' + (n === 1 ? '' : 's') + ', in the order the chapter gives them. Start with what the chapter contains, then compare how the four views read it.' }));
    b.appendChild(controls());
    var bar = h('div', { cls: 'rv-tabs', role: 'tablist', 'aria-label': d.label + ' sections' });
    var tsWrap = h('div', { cls: 'rv-tsw' });
    var tsLab = h('label', { cls: 'rv-q rv-tsl', 'for': 'rv-tabsel', text: 'Explore This Chapter' });
    var tsel = h('select', { id: 'rv-tabsel', cls: 'rv-tabsel' });
    TABS.forEach(function (t) { tsel.appendChild(h('option', { value: t[0], text: t[1] })); });
    tsel.value = state.tab;
    tsWrap.appendChild(tsLab); tsWrap.appendChild(tsel);
    var panels = h('div', { cls: 'rv-tps' });
    var ins = insightsPanel(out.insights);
    var content = {
      contains: out.contains.concat(ins ? [ins] : []),
      compare: out.compare, vbv: vbvPanel(), differ: out.differ, conn: out.conn,
      sources: [scopePanel()].concat(out.sources)
    };
    var empty = { differ: 'No question on which the directly verified sources answer differently was recorded for this chapter.', conn: 'No connections were recorded for this chapter.' };
    TABS.forEach(function (t) {
      var on = state.tab === t[0];
      var tb = h('button', { type: 'button', cls: 'rv-tab', role: 'tab', id: 'rv-tab-' + t[0], 'aria-selected': on ? 'true' : 'false', 'aria-controls': 'rv-tp-' + t[0], tabindex: on ? '0' : '-1', 'data-tab': t[0], text: t[1] });
      bar.appendChild(tb);
      var pn = h('div', { cls: 'rv-tp', role: 'tabpanel', id: 'rv-tp-' + t[0], 'aria-labelledby': 'rv-tab-' + t[0] });
      if (!on) pn.hidden = true;
      var kids = content[t[0]];
      if (!kids.length && empty[t[0]]) pn.appendChild(h('p', { cls: 'rv-lead', text: empty[t[0]] }));
      kids.forEach(function (k) { pn.appendChild(k); });
      panels.appendChild(pn);
    });
    function pick(key, focus) {
      state.tab = key; writeHash();
      TABS.forEach(function (t) {
        var tb = bar.querySelector('[data-tab="' + t[0] + '"]'), on = t[0] === key;
        tb.setAttribute('aria-selected', on ? 'true' : 'false'); tb.tabIndex = on ? 0 : -1; tsel.value = key;
        panels.querySelector('#rv-tp-' + t[0]).hidden = !on;
        if (on && focus) tb.focus();
      });
    }
    tsel.addEventListener('change', function () { pick(tsel.value); announce(tsel.options[tsel.selectedIndex].text + ' shown.'); });
    bar.addEventListener('click', function (e) { var tb = e.target.closest('.rv-tab'); if (tb) { pick(tb.getAttribute('data-tab')); announce(tb.textContent + ' shown.'); } });
    bar.addEventListener('keydown', function (e) {
      var keys = TABS.map(function (t) { return t[0]; }), i = keys.indexOf(state.tab), j = -1;
      if (e.key === 'ArrowRight') j = (i + 1) % keys.length; else if (e.key === 'ArrowLeft') j = (i + keys.length - 1) % keys.length;
      else if (e.key === 'Home') j = 0; else if (e.key === 'End') j = keys.length - 1;
      if (j >= 0) { e.preventDefault(); pick(keys[j], true); }
    });
    b.appendChild(tsWrap); b.appendChild(bar); b.appendChild(panels);
  }


  /* ---------- verse-by-verse overview (separate from the source-checked readings) ---------- */
  function loadAsset(globalName, key, src) {
    return new Promise(function (res, rej) {
      var g = window[globalName];
      if (g && (key == null || g[key])) return res(key == null ? g : g[key]);
      var s = document.createElement('script');
      s.src = src + '?v=' + VER;
      s.onload = function () { var g2 = window[globalName]; (g2 && (key == null || g2[key])) ? res(key == null ? g2 : g2[key]) : rej(); };
      s.onerror = function () { rej(); };
      document.head.appendChild(s);
    });
  }
  function vbvPanel() {
    var n = state.ch, box = h('div', { cls: 'rv-vbv' }, [h('p', { cls: 'rv-lead', text: 'Loading the verse-by-verse overview…' })]);
    var note = h('div', { cls: 'rv-unsrc' }, [h('b', { cls: 'rv-unsrc-k', text: 'An overview, kept apart from the source-checked readings' }),
      h('p', { text: 'These verse-by-verse summaries describe how each approach is commonly presented, passage by passage. Unlike the Compare the Views tab, they are not tied to individually verified sources, and they do not name interpreters. Use them for orientation, and use Sources & Scope for the source-checked readings. Scripture references are given; read the verses in your own Bible alongside.' }),
      h('p', { cls: 'rv-dlp' }, [h('a', { cls: 'rv-dl', href: 'pdf-viewer.html?f=assets/revelation-four-views-verse-by-verse-overview.pdf', text: 'Download the whole book, all 22 chapters (PDF, 69 pages)' })])]);
    loadAsset('RVV', n, 'assets/rv/vv-' + (n < 10 ? '0' : '') + n + '.js').then(function (rows) {
      box.textContent = '';
      var secNow = null;
      rows.forEach(function (r) {
        if (r.s && r.s !== secNow) { secNow = r.s; box.appendChild(h('h5', { cls: 'rv-vsec', text: r.s })); }
        var dl = h('dl', { cls: 'rv-vdl' });
        SCHOOLS.forEach(function (s, i) {
          dl.appendChild(h('div', { cls: 'rv-vi rv-s-' + SCLASS[s] }, [h('dt', null, [h('span', { cls: 'rv-dot', 'aria-hidden': 'true' }), s]), h('dd', { text: r.v[i] })]));
        });
        box.appendChild(h('section', { cls: 'rv-vrow', 'aria-label': 'Revelation ' + r.r }, [h('h5', { cls: 'rv-vref', text: 'Revelation ' + r.r }), dl]));
      });
      fixHeadings(box, 3);
    }, function () { box.textContent = ''; box.appendChild(h('p', { cls: 'rv-lead', text: 'The verse-by-verse overview for this chapter could not be loaded. Please reload the page.' })); });
    return [note, box];
  }

  /* ---------- reference library (separate section below the workspace) ---------- */
  function tbl(cols, rows, o) {
    o = o || {};
    var thead = h('thead', null, [h('tr', null, cols.map(function (c) { return h('th', { scope: 'col', text: c }); }))]);
    var tb = h('tbody', null, rows.map(function (r) {
      return h('tr', null, r.map(function (c, i) { return h('td', { 'data-label': cols[i], cls: i === 0 ? 'rv-t0' : null, text: c }); }));
    }));
    return h('div', { cls: 'rv-twrap' }, [h('table', { cls: 'rv-t' + (cols.length > 5 ? ' rv-t6' : '') }, [h('caption', { cls: 'rv-sr', text: o.cap || '' }), thead, tb])]);
  }
  function blocksOut(bl) {
    var out = [], ul = null;
    bl.forEach(function (b) {
      if (b.k === 'b') { if (!ul) { ul = h('ul', { cls: 'rv-lblist' }); out.push(ul); } ul.appendChild(h('li', { text: b.t })); return; }
      ul = null;
      if (b.k === 'p') out.push(h('p', { cls: 'rv-lead', text: b.t }));
      else if (b.k === 'h') out.push(h('h5', { text: b.t }));
      else if (b.k === 't') out.push(tbl(b.cols, b.rows, { cap: b.cols.join(', ') }));
    });
    return out;
  }
  function sub(title, kids, open) {
    var d = h('details', { cls: 'rv-disc rv-ld' }, [h('summary', { text: title })].concat(kids));
    if (open) d.open = true;
    return d;
  }
  var LIBSEC = [
    ['overview', 'Master Overview of All 22 Chapters', 'One row per chapter: how each approach summarizes the chapter’s theme.', function (L) {
      var o = L.overview, k = [];
      var dl = h('dl', { cls: 'rv-vdl rv-lens' });
      SCHOOLS.forEach(function (s, i) { dl.appendChild(h('div', { cls: 'rv-vi rv-s-' + SCLASS[s] }, [h('dt', null, [h('span', { cls: 'rv-dot', 'aria-hidden': 'true' }), s]), h('dd', { text: o.lens[i] })])); });
      k.push(h('h5', { text: 'The four approaches in brief' })); k.push(dl);
      k.push(h('h5', { text: 'Chapter by chapter' }));
      k.push(tbl(['Chapter and theme'].concat(SCHOOLS), o.rows.map(function (r) { return ['Revelation ' + r.ch + ' (' + r.ref + '): ' + r.theme].concat(r.v); }), { cap: 'Master overview of all 22 chapters' }));
      return k;
    }],
    ['disputed', 'Disputed Passages: Nine Scholars Compared', 'Five of the most debated passages, each set out across nine modern interpreters with the work cited.', function (L) {
      return L.disputed.map(function (d) {
        var kids = [h('p', { cls: 'rv-lead', text: d.lead }), h('h5', { text: 'The questions' }), h('ul', { cls: 'rv-lblist' }, d.qs.map(function (q) { return h('li', { text: q }); })), tbl(d.cols, d.rows, { cap: d.title })];
        return sub(d.title, kids);
      });
    }],
    ['writers', 'Classical and Modern Writers by View', 'Historical and modern interpreters grouped by approach, with key works and emphasis.', function (L) {
      var k = [h('h5', { cls: 'rv-grp', text: 'Classical and historical writers' })];
      L.classical.forEach(function (g) { k.push(sub(g.title, [h('p', { cls: 'rv-lead', text: 'Core focus: ' + g.focus }), tbl(g.cols, g.rows, { cap: g.title })])); });
      k.push(h('h5', { cls: 'rv-grp', text: 'Modern writers' }));
      L.modern.forEach(function (g) { k.push(sub(g.title, [h('p', { cls: 'rv-lead', text: 'Core focus: ' + g.focus }), tbl(g.cols, g.rows, { cap: g.title })])); });
      return k;
    }],
    ['debates', 'Scholars and Debates Across the Four Views', 'For each approach: its core premise, key proponents, and where its own interpreters agree and disagree.', function (L) {
      var D = L.debates, k = [];
      D.views.forEach(function (v) {
        var kids = [h('p', { cls: 'rv-lead', text: 'Core premise: ' + v.premise }), h('h5', { text: 'Classical and historical proponents' }), h('ul', { cls: 'rv-lblist' }, v.proponents.map(function (x) { return h('li', { text: x }); })),
          h('div', { cls: 'rv-agdis' }, [
            h('div', { cls: 'rv-ag' }, [h('h5', { text: v.agreeH }), h('ul', { cls: 'rv-lblist' }, v.agree.map(function (x) { return h('li', { text: x }); }))]),
            h('div', { cls: 'rv-ag' }, [h('h5', { text: v.disH }), h('ul', { cls: 'rv-lblist' }, v.disagree.map(function (x) { return h('li', { text: x }); }))])])];
        k.push(sub(v.title, kids));
      });
      k.push(sub(D.summaryTitle, [h('ul', { cls: 'rv-lblist' }, D.summary.map(function (x) { return h('li', { text: x }); }))]));
      return k;
    }],
    ['symbols', 'Symbol Dictionary', 'Revelation’s major symbols, with how each approach reads them and the Right Division reading alongside.', function (L) {
      return [h('p', { cls: 'rv-lead', text: 'The last column belongs to a separate reading, Right Division / Acts Overlap, described in the section below. It is not one of the four approaches.' }),
        tbl(['Symbol and reference'].concat(SCHOOLS).concat(['Right Division']), L.symbols.map(function (s) { return [s.sym + (s.ref ? ' (' + s.ref + ')' : '')].concat(s.v).concat([s.rd]); }), { cap: 'Symbol dictionary' })];
    }],
    ['rd', 'A Separate Reading: Right Division and the Acts Overlap', 'How a distinct dispensational reading places Revelation. It is not one of the four approaches and is shown on its own.', function (L) {
      var R = L.rd;
      return [h('p', { cls: 'rv-lead', text: 'The four approaches above differ on timing and method. This section sets out a different kind of reading: one that places Revelation under Israel’s prophetic program, distinct from the program given through Paul. It is presented as its own reading and compared point by point with each of the four.' }),
        sub('Right Division compared with the four views', blocksOut(R.overlap)),
        sub('The seven churches (Revelation 2–3)', blocksOut(R.churches)),
        sub('Revelation 4–22', blocksOut(R.late))];
    }]
  ];
  function initLib() {
    var host = document.getElementById('rv-lib-app'); if (!host) return;
    var done = {}, libp = null;
    LIBSEC.forEach(function (S) {
      var body = h('div', { cls: 'rv-lbody' });
      var d = h('details', { cls: 'rv-disc rv-libsec', id: 'rv-lib-' + S[0] }, [h('summary', null, [document.createTextNode(S[1]), h('span', { cls: 'rv-libd', text: S[2] })]), body]);
      d.addEventListener('toggle', function () {
        if (!d.open || done[S[0]]) return;
        body.textContent = 'Loading…';
        loadAsset('RVLIB', null, 'assets/rv/lib.js').then(function (L) {
          body.textContent = ''; S[3](L).forEach(function (n) { body.appendChild(n); }); done[S[0]] = 1; fixHeadings(body, 2);
        }, function () { body.textContent = 'This section could not be loaded. Please reload the page.'; });
      });
      host.appendChild(d);
    });
  }
  initLib();

  /* ---------- sources ---------- */
  function sourcesPanel() {
    var hid = id('h');
    var det = h('details', { cls: 'rv-disc rv-srcs' }, [h('summary', { text: 'View Full Chapter Bibliography' })]);
    var order = SCHOOLS.concat(['text']);
    order.forEach(function (s) {
      var rows = cur.sources.filter(function (x) { return x.school === s; });
      if (!rows.length) return;
      det.appendChild(h('h5', { text: s === 'text' ? 'Biblical text' : s }));
      var ul = h('ul', { cls: 'rv-list' });
      rows.forEach(function (x) { ul.appendChild(h('li', null, [h('b', { text: x.short + '. ' }), x.cit])); });
      det.appendChild(ul);
    });
    var sec = h('section', { cls: 'rv-panel rv-sources', 'aria-labelledby': hid });
    sec.appendChild(h('h4', { id: hid, text: 'Full Chapter Bibliography' }));
    sec.appendChild(det);
    return sec;
  }

  /* ---------- init ---------- */
  var VIEWS = ['all', 'preterist', 'historicist', 'futurist', 'idealist'], DEPTHS = ['overview', 'detailed'];
  function parseHash() {
    var m = /^#revelation-(\d{1,2})((?:&(?:tab|view|depth)=[a-z]+)*)$/.exec(location.hash || '');
    if (!m || +m[1] < 1 || +m[1] > TOTAL) return null;
    var r = { n: +m[1] };
    (m[2] || '').split('&').forEach(function (kv) {
      if (!kv) return; var p = kv.split('='), v = p[1];
      if (p[0] === 'tab' && TABS.some(function (t) { return t[0] === v; })) r.tab = v;
      else if (p[0] === 'view' && VIEWS.indexOf(v) >= 0) r.view = v;
      else if (p[0] === 'depth' && DEPTHS.indexOf(v) >= 0) r.depth = v;
    });
    return r;
  }
  function fromHash() { var r = parseHash(); return r ? r.n : 0; }
  function hashFor(n) {
    return '#revelation-' + n + (state.tab !== 'contains' ? '&tab=' + state.tab : '') + (state.view !== 'all' ? '&view=' + state.view : '') + (state.depth !== 'overview' ? '&depth=' + state.depth : '');
  }
  function writeHash() { var hs = hashFor(state.ch); try { history.replaceState(null, '', hs); } catch (e) {} try { localStorage.setItem('rv-last', hs); } catch (e) {} }
  var TABNAME = { contains: 'what it contains', compare: 'compare the views', vbv: 'verse-by-verse', differ: 'where they differ', conn: 'chapter connections', sources: 'sources' };
  function buildContinue(hadHash) {
    var sv = null; try { sv = localStorage.getItem('rv-last'); } catch (e) {}
    var p = h('p', { cls: 'rv-cont' });
    var m = sv && /^#revelation-(\d{1,2})/.exec(sv);
    if (m && !hadHash) {
      var tb = /&tab=([a-z]+)/.exec(sv);
      p.appendChild(document.createTextNode('Welcome back. '));
      p.appendChild(h('a', { href: sv, text: 'Continue with Revelation ' + m[1] + (tb && TABNAME[tb[1]] ? ' (' + TABNAME[tb[1]] + ')' : '') }));
      p.appendChild(document.createTextNode('.'));
    } else if (!hadHash) {
      p.appendChild(document.createTextNode('New here? Try '));
      p.appendChild(h('a', { href: '#revelation-6&tab=differ', text: 'Revelation 6 (the seals)' }));
      p.appendChild(document.createTextNode(' or '));
      p.appendChild(h('a', { href: '#revelation-20&tab=differ', text: 'Revelation 20 (the thousand years)' }));
      p.appendChild(document.createTextNode(', where the four views differ most visibly.'));
    } else return null;
    return p;
  }
  function buildSticky() {
    var bar = h('div', { cls: 'rv-sticky', id: 'rv-sticky', role: 'region', 'aria-label': 'Chapter bar' });
    var prev = h('button', { type: 'button', text: '← Prev' }), next = h('button', { type: 'button', text: 'Next →' });
    var ttl = h('span', { cls: 't', id: 'rv-sticky-t' });
    var up = h('a', { href: '#pick', text: 'Chapters ↑' });
    bar.appendChild(h('div', { cls: 'in' }, [ttl, prev, next, up]));
    document.body.appendChild(bar);
    prev.addEventListener('click', function () { go(state.ch - 1, { focusHeading: true }); });
    next.addEventListener('click', function () { go(state.ch + 1, { focusHeading: true }); });
    var top = document.querySelector('header.top');
    function upd() {
      var nav = root.querySelector('.rv-nav'), body = els && els.body; if (!nav || !body) return;
      var hh = top ? top.offsetHeight : 62; bar.style.top = hh + 'px';
      var on = nav.getBoundingClientRect().bottom < hh && body.getBoundingClientRect().bottom > hh + 120;
      bar.classList.toggle('on', on);
      ttl.textContent = 'Revelation ' + state.ch; prev.disabled = state.ch <= 1; next.disabled = state.ch >= TOTAL;
    }
    window.addEventListener('scroll', upd, { passive: true }); window.addEventListener('resize', upd); window.rvStickyUpd = upd;
  }
  function applyHash(r) {
    if (r.tab) state.tab = r.tab; if (r.view) state.view = r.view; if (r.depth) state.depth = r.depth;
  }
  buildShell();
  buildSticky();
  var h0 = parseHash(), start = h0 ? h0.n : 0;
  if (h0) applyHash(h0);
  go(start || 1, { replace: false, scroll: false });
  if (start) setTimeout(function () { var a = document.getElementById(ANCHOR); if (a) a.scrollIntoView(); }, 60);
  window.addEventListener('hashchange', function () {
    var r = parseHash(); if (!r) return;
    var changed = r.n !== state.ch || (r.tab || 'contains') !== state.tab || (r.view || 'all') !== state.view || (r.depth || 'overview') !== state.depth;
    if (!changed) return;
    state.tab = r.tab || 'contains'; state.view = r.view || 'all'; state.depth = r.depth || 'overview';
    go(r.n, { replace: false, scroll: true });
  });
})();
