/* Small reader enhancements; mdBook remains responsible for navigation/search. */
(function () {
  'use strict';

  if (document.getElementById('dwl-progress')) return;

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
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  window.addEventListener('scroll', requestUpdate, { passive: true });
  window.addEventListener('resize', requestUpdate, { passive: true });
  window.addEventListener('load', requestUpdate, { once: true });
  requestUpdate();
})();
