/* Small reader enhancements; mdBook remains responsible for navigation/search. */
(function () {
  'use strict';

  if (document.getElementById('dwl-progress')) return;

  /* mdBook 0.5.4 indexes English-only tokens and drops Persian. Restore
     full-text results from mdBook's own index store and result elements. */
  function patchNonAsciiSearch() {
    var bar = document.getElementById('mdbook-searchbar');
    if (!bar) return;
    var attempts = 0;
    var norm = function (value) {
      return String(value || '')
        .replace(/[\u0640\u200b\u200c\u200d\ufeff]/g, '')
        .replace(/ي/g, 'ی').replace(/ك/g, 'ک')
        .toLocaleLowerCase('fa');
    };
    var render = function (query, finalPass) {
      var search = window.search || {};
      var docs = search.index && search.index.documentStore && search.index.documentStore.docs;
      if (!docs) {
        if (attempts++ < 40) window.setTimeout(function () { render(query, finalPass); }, 100);
        return;
      }
      var terms = norm(query).trim().split(/\s+/).filter(Boolean);
      var matched = Object.keys(docs).filter(function (id) {
        var doc = docs[id];
        var hay = norm([doc.title, doc.breadcrumbs, doc.body].join(' '));
        return terms.every(function (term) { return hay.indexOf(term) !== -1; });
      }).slice(0, (search.results_options && search.results_options.limit_results) || 30);

      var list = document.getElementById('mdbook-searchresults');
      var outer = document.getElementById('mdbook-searchresults-outer');
      var header = document.getElementById('mdbook-searchresults-header');
      if (!list || !outer || !header) return;
      list.textContent = '';
      matched.forEach(function (id, index) {
        var doc = docs[id];
        var url = (search.doc_urls[id] || '').split('#');
        var li = document.createElement('li');
        var link = document.createElement('a');
        link.href = (window.path_to_root || '') + url[0]
          + '?highlight=' + encodeURIComponent(query).replace(/'/g, '%27')
          + (url[1] ? '#' + url[1] : '');
        link.textContent = doc.breadcrumbs || doc.title || url[0];
        link.setAttribute('aria-details', 'fallback-teaser_' + index);
        var teaser = document.createElement('span');
        teaser.className = 'teaser';
        teaser.id = 'fallback-teaser_' + index;
        teaser.setAttribute('aria-label', 'Search Result Teaser');
        teaser.textContent = String(doc.body || '').replace(/\s+/g, ' ').slice(0, 220);
        li.appendChild(link);
        li.appendChild(teaser);
        list.appendChild(li);
      });
      var noun = matched.length === 1 ? ' search result for ' : ' search results for ';
      header.textContent = matched.length
        ? matched.length + noun + "'" + query + "':"
        : "No search results for '" + query + "'.";
      outer.classList.toggle('hidden', matched.length === 0);
      if (!finalPass) window.setTimeout(function () { render(query, true); }, 350);
    };
    bar.addEventListener('keyup', function () {
      var query = bar.value.trim();
      if (query && /[^\x00-\x7F]/.test(query)) render(query);
    });
    var initial = new URLSearchParams(window.location.search).get('search');
    if (initial && /[^\x00-\x7F]/.test(initial)) {
      bar.value = initial;
      render(initial);
    }
  }
  patchNonAsciiSearch();

  /* Transcribed PDF examples are plain <p> elements containing real newlines.
     Mark only line-shaped, code-like paragraphs so CSS can frame them. */
  function normalizeCodeParagraphs() {
    if (document.documentElement.dir !== 'ltr') return;
    var codeLine = /^(>>>|#|def\s|class\s|if\s|for\s|while\s|try:|except|else:|elif\s|return\s|import\s|from\s|global\s|yield\s|[A-Za-z_$][\w$.]*\s*(=|\+=|-=|\*=)|\(|\[|\{|\d+\s|\.\w+\(|print\b|[A-Za-z_$][\w$.]*\(|[A-Za-z_$][\w$.]*$)/;
    var codeSignal = /(=|\(|\)|:|>>>|^\s*#|\b(def|class|for|if|while|try|except|else|return|import|from|global|yield|print)\b)/;
    document.querySelectorAll('.content main > p').forEach(function (p) {
      if (p.querySelector('code') || p.textContent.indexOf('\n') < 0) return;
      var lines = p.textContent.split('\n').map(function (s) { return s.trim(); }).filter(Boolean);
      if (lines.length < 3 || lines.some(function (s) { return s.length > 78; })) return;
      if (lines.some(function (s) { return /\.$/.test(s) && !codeSignal.test(s); })) return;
      if (!lines.some(function (s) { return codeSignal.test(s); })) return;
      if (!codeLine.test(lines[0]) || !lines.every(function (s) { return codeLine.test(s); })) return;
      p.classList.add('reader-code-paragraph');
    });
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', normalizeCodeParagraphs);
  } else {
    normalizeCodeParagraphs();
  }

  var progress = document.createElement('div');
  progress.id = 'dwl-progress';
  progress.setAttribute('aria-hidden', 'true');
  document.body.appendChild(progress);

  var topButton = document.createElement('button');
  var english = document.documentElement.dir === 'ltr' || /^en\b/i.test(document.documentElement.lang);
  topButton.id = 'dwl-top-btn';
  topButton.type = 'button';
  topButton.setAttribute('aria-label', english ? 'Back to top' : 'بازگشت به ابتدای صفحه');
  topButton.title = english ? 'Back to top' : 'بازگشت به بالا';
  topButton.textContent = '↑';
  document.body.appendChild(topButton);

  var scheduled = false;

  function update() {
    var root = document.documentElement;
    var scrollTop = window.scrollY || root.scrollTop || 0;
    var scrollable = Math.max(0, root.scrollHeight - window.innerHeight);
    var percent = scrollable ? Math.min(100, (scrollTop / scrollable) * 100) : 0;

    progress.style.width = percent.toFixed(2) + '%';
    topButton.style.display = scrollTop > 480 ? 'flex' : 'none';
    scheduled = false;
  }

  function requestUpdate() {
    if (scheduled) return;
    scheduled = true;
    window.requestAnimationFrame(update);
  }

  topButton.addEventListener('click', function () {
    var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
  });

  window.addEventListener('scroll', requestUpdate, { passive: true });
  window.addEventListener('resize', requestUpdate, { passive: true });
  window.addEventListener('load', requestUpdate, { once: true });
  requestUpdate();
})();
