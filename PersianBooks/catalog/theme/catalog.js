(function () {
  'use strict';
  var grid = document.querySelector('[data-book-grid]');
  if (!grid) return;

  var search = document.querySelector('[data-catalog-search]');
  var count = document.querySelector('[data-catalog-count]');
  var empty = document.querySelector('[data-catalog-empty]');
  var toggles = Array.prototype.slice.call(document.querySelectorAll('[data-view-mode]'));
  var cards = Array.prototype.slice.call(grid.querySelectorAll('[data-book-card]'));

  function filter() {
    var query = (search && search.value || '').trim().toLocaleLowerCase('fa');
    var visible = 0;
    cards.forEach(function (card) {
      var match = !query || card.textContent.toLocaleLowerCase('fa').indexOf(query) !== -1;
      card.hidden = !match;
      if (match) visible++;
    });
    if (count) count.textContent = visible + ' کتاب';
    if (empty) empty.hidden = visible !== 0;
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
