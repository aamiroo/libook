/* Small reader enhancements; mdBook remains responsible for navigation/search. */
(function () {
  'use strict';

  if (document.getElementById('dwl-progress')) return;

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
