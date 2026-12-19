(function () {
  'use strict';

  // Click-to-play video posters: the YouTube iframe only loads on request.
  document.addEventListener('click', function (event) {
    var button = event.target.closest('.video__play');
    if (!button) return;
    var frame = document.createElement('iframe');
    frame.className = 'video__frame';
    frame.src = button.dataset.embed;
    frame.title = button.dataset.title || 'Video';
    frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
    frame.referrerPolicy = 'strict-origin-when-cross-origin';
    frame.allowFullscreen = true;
    button.replaceWith(frame);
  });

  var hero = document.querySelector('[data-cine]');
  if (!hero) return;

  var header = document.querySelector('.site-header');
  var root = document.documentElement;
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)');
  var scrollQueued = false;
  var pointerQueued = false;
  var px = 0;
  var py = 0;

  function measureHeader() {
    if (header) root.style.setProperty('--header-h', header.offsetHeight + 'px');
  }

  function applyScroll() {
    scrollQueued = false;
    var rect = hero.getBoundingClientRect();
    var progress = Math.min(1, Math.max(0, -rect.top / (hero.offsetHeight || 1)));
    if (!reduceMotion.matches) hero.style.setProperty('--scroll', progress.toFixed(4));
    if (header) header.classList.toggle('site-header--ghost', progress < 0.82);
  }

  function onScroll() {
    if (scrollQueued) return;
    scrollQueued = true;
    requestAnimationFrame(applyScroll);
  }

  function applyPointer() {
    pointerQueued = false;
    hero.style.setProperty('--mx', px.toFixed(3));
    hero.style.setProperty('--my', py.toFixed(3));
  }

  function onPointerMove(event) {
    px = (event.clientX / window.innerWidth) * 2 - 1;
    py = (event.clientY / window.innerHeight) * 2 - 1;
    if (pointerQueued) return;
    pointerQueued = true;
    requestAnimationFrame(applyPointer);
  }

  function syncPointer() {
    if (finePointer.matches && !reduceMotion.matches) {
      window.addEventListener('pointermove', onPointerMove, { passive: true });
    } else {
      window.removeEventListener('pointermove', onPointerMove);
      px = 0;
      py = 0;
      applyPointer();
    }
  }

  function listen(query, handler) {
    if (query.addEventListener) query.addEventListener('change', handler);
    else if (query.addListener) query.addListener(handler);
  }

  measureHeader();
  applyScroll();
  syncPointer();
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', function () { measureHeader(); applyScroll(); }, { passive: true });
  listen(reduceMotion, function () { applyScroll(); syncPointer(); });
  listen(finePointer, syncPointer);
})();
