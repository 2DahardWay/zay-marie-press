/* Phone-only note above wide tables that scroll sideways. Hidden once the table is scrolled. */
(function () {
  'use strict';
  var SEL = '.rq-tbl, .tw, table.chart, table.hint-scroll';
  function add() {
    if (!window.matchMedia || !window.matchMedia('(max-width:600px)').matches) return;
    [].forEach.call(document.querySelectorAll(SEL), function (el) {
      if (el.getAttribute('data-sh') || el.scrollWidth <= el.clientWidth + 8) return;
      el.setAttribute('data-sh', '1');
      var p = document.createElement('p');
      p.setAttribute('aria-hidden', 'true');
      p.className = 'table-swipe';
      p.style.cssText = 'margin:8px 0 4px;font:800 .68rem Montserrat,Arial,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:#176536;text-align:center';
      if (document.body && getComputedStyle(document.body).backgroundColor.match(/\((\d+), (\d+), (\d+)/) && RegExp.$1 < 90 && RegExp.$2 < 90) p.style.color = '#e6c36a';
      p.innerHTML = '&larr; Scroll sideways to see the whole table &rarr;';
      el.parentNode.insertBefore(p, el);
      el.addEventListener('scroll', function () { p.style.display = 'none'; }, { passive: true, once: true });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', add); else add();
  window.addEventListener('load', add);
})();
