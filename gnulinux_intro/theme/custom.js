// Dance with Linux — small UX helpers (progress bar + back-to-top)
(function () {
    var bar = document.createElement('div');
    bar.id = 'dwl-progress';
    document.body.appendChild(bar);

    var topBtn = document.createElement('button');
    topBtn.id = 'dwl-top-btn';
    topBtn.setAttribute('aria-label', 'برو بالا');
    topBtn.innerHTML = '&#8593;';
    document.body.appendChild(topBtn);

    var main = document.querySelector('.content main') || document.querySelector('main') || document.body;

    function update() {
        var scrollTop = window.scrollY || document.documentElement.scrollTop;
        var docHeight = document.documentElement.scrollHeight - window.innerHeight;
        var pct = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
        bar.style.width = pct + '%';
        topBtn.style.display = scrollTop > 400 ? 'flex' : 'none';
    }

    topBtn.addEventListener('click', function () {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
})();
