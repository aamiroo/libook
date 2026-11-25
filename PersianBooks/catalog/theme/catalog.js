(function () {
  'use strict';
  var grid = document.querySelector('[data-book-grid]');
  if (!grid) return;

  var search = document.querySelector('[data-catalog-search]');
  var count = document.querySelector('[data-catalog-count]');
  var empty = document.querySelector('[data-catalog-empty]');
  var toggles = Array.prototype.slice.call(document.querySelectorAll('[data-view-mode]'));
  var cards = Array.prototype.slice.call(grid.querySelectorAll('[data-book-card]'));

  function normalize(value) {
    return String(value || '')
      .replace(/[\u0640\u200b\u200c\u200d\ufeff]/g, '')
      .replace(/ي/g, 'ی').replace(/ك/g, 'ک')
      .toLocaleLowerCase('fa');
  }

  function filter() {
    var terms = normalize(search && search.value).trim().split(/\s+/).filter(Boolean);
    var visible = 0;
    cards.forEach(function (card) {
      var hay = normalize(card.textContent);
      var match = terms.every(function (term) { return hay.indexOf(term) !== -1; });
      card.hidden = !match;
      if (match) visible++;
    });
    if (count) count.textContent = visible + ' کتاب';
    if (empty) {
      empty.textContent = visible === 0 ? 'کتابی با این عبارت پیدا نشد.' : '';
      empty.hidden = visible !== 0;
    }
  }

  toggles.forEach(function (button) {
    button.addEventListener('click', function () {
      var mode = button.getAttribute('data-view-mode');
      grid.classList.toggle('is-list', mode === 'list');
      toggles.forEach(function (item) {
        item.setAttribute('aria-pressed', item === button ? 'true' : 'false');
      });
    });
  });

  if (search) search.addEventListener('input', filter);
  filter();
})();
