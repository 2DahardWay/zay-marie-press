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
  var state = { ch: 1, view: 'all', depth: 'overview' };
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
      v.precise.forEach(function (x) { x.t = norm(x.t); });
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
  function buildShell() {
    root.textContent = '';
    var nav = h('nav', { cls: 'rv-nav', 'aria-label': 'Revelation chapters' });
    var prev = h('button', { type: 'button', cls: 'rv-pn', id: 'rv-prev', text: '← Previous Chapter' });
    var next = h('button', { type: 'button', cls: 'rv-pn', id: 'rv-next', text: 'Next Chapter →' });
    var list = h('div', { cls: 'rv-chs', role: 'group', 'aria-label': 'Choose a chapter of Revelation' });
    var sel = h('select', { id: 'rv-sel', cls: 'rv-sel', 'aria-label': 'Choose a chapter of Revelation' });
    for (var i = 1; i <= TOTAL; i++) {
      list.appendChild(h('button', { type: 'button', cls: 'rv-chb', 'data-ch': i, 'aria-label': 'Revelation ' + i, text: String(i) }));
      sel.appendChild(h('option', { value: i, text: 'Revelation ' + i }));
    }
    nav.appendChild(h('div', { cls: 'rv-navtop' }, [prev, sel, next]));
    nav.appendChild(list);
    var status = h('div', { cls: 'rv-sr', id: 'rv-status', role: 'status', 'aria-live': 'polite' });
    var body = h('div', { id: 'rv-body', cls: 'rv-body' });
    root.appendChild(nav); root.appendChild(status); root.appendChild(body);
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
      cur = d; render();
      els.body.removeAttribute('aria-busy');
      announce(d.label + ' loaded.');
      if (o.replace !== false) try { history.replaceState(null, '', '#revelation-' + n); } catch (e) {}
      /* keep keyboard focus; if the control just became disabled, move to its partner */
      if (o.src && o.src.disabled) { (o.src === els.next ? els.prev : els.next).focus(); }
      if (o.focusHeading) { var hd = document.getElementById('rv-ch-h'); if (hd) { hd.focus({ preventScroll: true }); hd.scrollIntoView(); } }
      else if (o.scroll) { var a = document.getElementById('revelation-views'); if (a) a.scrollIntoView(); }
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
    b.appendChild(h('h3', { id: 'rv-ch-h', cls: 'rv-chh', tabindex: '-1', text: d.label }));

    /* B. contains */
    var gl = h('ol', { cls: 'rv-groups' });
    d.groups.forEach(function (g) {
      var li = h('li', { cls: 'rv-group', 'data-gid': g.id }, [
        h('div', { cls: 'rv-ghead' }, [h('h5', { text: g.title }), h('span', { cls: 'rv-span', text: 'Revelation ' + g.span })]),
        h('p', { text: g.summary }),
        h('div', { cls: 'rv-drill' })
      ]);
      gl.appendChild(li);
    });
    b.appendChild(panel('What ' + d.label + ' Contains', [h('p', { cls: 'rv-lead', text: 'The chapter’s content in the order it appears. This comes first, so that no person, figure or event is left out to simplify a viewpoint.' }), gl], 'rv-contains'));

    /* C. states */
    if (d.states.length) {
      var ul = h('ul', { cls: 'rv-list' });
      d.states.forEach(function (s) {
        var tag = (s.p !== 'CHAPTER_LEVEL' && s.g && s.g.length) ? spans(s.g) : '';
        var t = s.t;
        ul.appendChild(h('li', null, [t, tag ? h('span', { cls: 'rv-ref', text: ' Revelation ' + tag }) : null]));
      });
      b.appendChild(panel('What the Text Explicitly States', [h('p', { cls: 'rv-lead', text: 'What ' + d.label + ' itself says, names or identifies, before any interpreter’s reading.' }), ul], 'rv-states'));
    }

    /* D. withholds */
    if (d.withholds.length) {
      b.appendChild(panel('What the Text Explicitly Withholds', [h('p', { cls: 'rv-lead', text: 'Here the chapter itself says that something is concealed or is not to be written.' })].concat(paras(d.withholds)), 'rv-withholds'));
    }

    /* E. does not specify */
    if (d.tdns.length) {
      var tl = h('ul', { cls: 'rv-list' });
      d.tdns.forEach(function (t) { tl.appendChild(h('li', { text: t })); });
      var det = h('details', { cls: 'rv-disc' }, [h('summary', { text: 'Points the text does not settle (' + d.tdns.length + ')' }), tl]);
      if (d.tdns.length <= 4) det.setAttribute('open', '');
      b.appendChild(panel('What the Text Does Not Specify', [h('p', { cls: 'rv-lead', text: 'These are points the chapter leaves unsettled. Where an interpreter supplies an answer, it is an inference from the text and not a statement of it.' }), det], 'rv-tdns'));
    }

    /* F. compare */
    b.appendChild(buildCompare());

    /* G. overlap */
    if (d.overlap.length) b.appendChild(panel('Points of Overlap', paras(d.overlap), 'rv-overlap'));

    /* H. differ */
    if (d.differ.length) {
      var dl = h('div', { cls: 'rv-diffs' });
      d.differ.forEach(function (t) { dl.appendChild(diffCard(t)); });
      b.appendChild(panel('Where Interpreters Differ', [h('p', { cls: 'rv-lead', text: 'Each question below is one the sources answer differently. The answers are listed as the sources give them; none is marked as correct.' }), dl], 'rv-differ'));
    }

    /* I. connections */
    var ck = [];
    if (d.conn.textual.length) ck.push(h('h5', { text: 'Textual Connections' }), h('p', { cls: 'rv-lead', text: 'Links the text of the chapter itself makes to other passages.' })), ck.push.apply(ck, paras(d.conn.textual));
    if (d.conn.structural.length) ck.push(h('h5', { text: 'Interpretive Structural Connections' }), h('p', { cls: 'rv-lead', text: 'How interpreters relate this chapter to the rest of the book. These are readings of the structure, not statements of the text.' })), ck.push.apply(ck, paras(d.conn.structural));
    if (ck.length) b.appendChild(panel('Chapter Connections', ck, 'rv-conn'));

    /* J. sources */
    b.appendChild(sourcesPanel());

    /* bottom nav */
    var bn = h('div', { cls: 'rv-bottomnav' }, [
      h('button', { type: 'button', cls: 'rv-pn', disabled: n <= 1, text: n > 1 ? '← Previous Chapter (' + (n - 1) + ')' : '← Previous Chapter' }),
      h('button', { type: 'button', cls: 'rv-pn', disabled: n >= TOTAL, text: n < TOTAL ? 'Next Chapter (' + (n + 1) + ') →' : 'Next Chapter →' })
    ]);
    bn.children[0].addEventListener('click', function () { go(n - 1, { focusHeading: true }); });
    bn.children[1].addEventListener('click', function () { go(n + 1, { focusHeading: true }); });
    b.appendChild(bn);
    renderCards(); renderDrill();
  }

  function diffCard(t) {
    var q = null, alts = null;
    if (t.indexOf(' / ') > -1) {
      var m = t.match(/^(.+?[?.]["”]?)\s+(?=[A-Z"“])/);
      if (m) { q = m[1]; alts = t.slice(m[0].length).split(' / '); }
    }
    var c = h('div', { cls: 'rv-diff' });
    if (alts && alts.length > 1) {
      c.appendChild(h('p', { cls: 'rv-q', text: q }));
      var ul = h('ul', { cls: 'rv-alts' });
      alts.forEach(function (a) { ul.appendChild(h('li', { text: a })); });
      c.appendChild(ul);
    } else c.appendChild(h('p', { text: t }));
    return c;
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
        h('a', { href: '#millennium', text: 'See the millennial views' }), '.'
      ]));
    }
    var f1 = h('fieldset', { cls: 'rv-fs' }, [h('legend', { text: 'Compare' })]);
    [['all', 'All Four'], ['Preterist', 'Preterist'], ['Historicist', 'Historicist'], ['Futurist', 'Futurist'], ['Idealist', 'Idealist']].forEach(function (x) {
      f1.appendChild(radio('rv-view', x[0] === 'all' ? 'all' : x[0].toLowerCase(), x[1], state.view === (x[0] === 'all' ? 'all' : x[0].toLowerCase()), function (v) { state.view = v; renderCards(); renderDrill(); announce('Showing ' + viewName() + ', ' + state.depth + '.'); }));
    });
    var f2 = h('fieldset', { cls: 'rv-fs' }, [h('legend', { text: 'Depth' })]);
    [['overview', 'Overview'], ['detailed', 'Detailed']].forEach(function (x) {
      f2.appendChild(radio('rv-depth', x[0], x[1], state.depth === x[0], function (v) { setDepth(v); announce('Showing ' + viewName() + ', ' + state.depth + '.'); }));
    });
    s.appendChild(h('div', { cls: 'rv-ctl' }, [f1, f2]));
    s.appendChild(h('div', { id: 'rv-cards', cls: 'rv-cards' }));
    return s;
  }
  function setDepth(v) {
    state.depth = v;
    var r = root.querySelector('input[name="rv-depth"][value="' + v + '"]'); if (r) r.checked = true;
    renderCards(); renderDrill();
  }

  function schoolCard(s) {
    var v = cur.views[s], det = state.depth === 'detailed';
    var hid = id('h'), c = SCLASS[s];
    var card = h('section', { cls: 'rv-card rv-s-' + c, 'aria-labelledby': hid });
    card.appendChild(h('h5', { id: hid }, [h('span', { cls: 'rv-dot', 'aria-hidden': 'true' }), s]));
    card.appendChild(h('p', { cls: 'rv-lab', text: 'Reading represented here' }));
    paras(v.reading).forEach(function (p) { card.appendChild(p); });
    if (v.single) card.appendChild(h('p', { cls: 'rv-single', text: 'This chapter’s reading represented here is based on one directly verified interpreter.' }));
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
    d2.appendChild(h('p', { cls: 'rv-note', text: v.note }));
    if (v.scope.length) { var u2 = h('ul', { cls: 'rv-list' }); v.scope.forEach(function (t) { u2.appendChild(h('li', { text: t })); }); d2.appendChild(u2); }
    card.appendChild(d2);
    return card;
  }
  function renderCards() {
    var box = document.getElementById('rv-cards'); if (!box) return;
    box.textContent = '';
    var list = state.view === 'all' ? SCHOOLS : [cap(state.view)];
    box.className = 'rv-cards' + (state.view === 'all' ? ' rv-all' : ' rv-one');
    list.forEach(function (s) { box.appendChild(schoolCard(s)); });
  }
  /* element-level drilldown: only claims mapped to a group (exact, multi or group level) */
  function renderDrill() {
    var det = state.depth === 'detailed';
    var by = {};
    if (det) {
      var list = state.view === 'all' ? SCHOOLS : [cap(state.view)];
      list.forEach(function (s) {
        cur.views[s].precise.forEach(function (c) {
          c.g.forEach(function (g) { (by[g] = by[g] || []).push({ s: s, c: c }); });
        });
      });
    }
    Array.prototype.forEach.call(root.querySelectorAll('.rv-group'), function (li) {
      var box = li.querySelector('.rv-drill'); box.textContent = '';
      var items = by[li.getAttribute('data-gid')];
      if (!items) return;
      var ul = h('ul', { cls: 'rv-dl' });
      items.forEach(function (x) {
        var scope = (x.c.p === 'GROUP_LEVEL') ? 'Addresses this section as a whole' : 'Addresses specific verses in this section';
        ul.appendChild(h('li', { cls: 'rv-s-' + SCLASS[x.s] }, [h('b', { text: x.s + '. ' }), x.c.t, h('span', { cls: 'rv-ref', text: ' (' + scope + ')' })]));
      });
      box.appendChild(h('div', { cls: 'rv-dwrap' }, [h('p', { cls: 'rv-lab', text: 'How the views address this passage' }), ul]));
    });
  }

  /* ---------- sources ---------- */
  function sourcesPanel() {
    var hid = id('h');
    var det = h('details', { cls: 'rv-disc rv-srcs' }, [h('summary', { text: 'Sources for This Chapter' })]);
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
    sec.appendChild(h('h4', { id: hid, text: 'Sources' }));
    sec.appendChild(det);
    return sec;
  }

  /* ---------- init ---------- */
  function fromHash() {
    var m = /^#revelation-(\d{1,2})$/.exec(location.hash || '');
    return m && +m[1] >= 1 && +m[1] <= TOTAL ? +m[1] : 0;
  }
  buildShell();
  var start = fromHash();
  go(start || 1, { replace: false, scroll: false });
  if (start) setTimeout(function () { var a = document.getElementById('revelation-views'); if (a) a.scrollIntoView(); }, 60);
  window.addEventListener('hashchange', function () {
    var n = fromHash(); if (n && n !== state.ch) go(n, { replace: false, scroll: true });
  });
})();
