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

  // Tabs: arrow keys move between tabs; a URL hash opens the matching tab.
  var tabGroups = Array.prototype.slice.call(document.querySelectorAll('[data-tabs]'));
  function selectTab(tab, focus) {
    var list = tab.closest('[role="tablist"]');
    var group = tab.closest('[data-tabs]');
    Array.prototype.forEach.call(list.querySelectorAll('[role="tab"]'), function (t) {
      var on = t === tab;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      group.querySelector('#' + t.getAttribute('aria-controls')).hidden = !on;
    });
    if (focus) tab.focus();
  }
  function openFromHash() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    var target = document.getElementById(id);
    var panel = target && target.closest('[role="tabpanel"]');
    if (!panel) return;
    selectTab(document.getElementById('tab-' + panel.id), false);
    var group = panel.closest('[data-tabs]');
    group.scrollIntoView({ block: 'start' });
  }
  tabGroups.forEach(function (group) {
    var tabsInGroup = Array.prototype.slice.call(group.querySelectorAll('[role="tab"]'));
    selectTab(tabsInGroup[0], false);
    group.addEventListener('click', function (event) {
      var tab = event.target.closest('[role="tab"]');
      if (!tab) return;
      selectTab(tab, false);
      history.replaceState(null, '', '#' + tab.getAttribute('aria-controls'));
    });
    group.addEventListener('keydown', function (event) {
      var i = tabsInGroup.indexOf(event.target);
      if (i < 0) return;
      var next = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabsInGroup.length - 1 }[event.key];
      if (next === undefined) return;
      event.preventDefault();
      selectTab(tabsInGroup[(next + tabsInGroup.length) % tabsInGroup.length], true);
    });
  });
  if (tabGroups.length) {
    openFromHash();
    window.addEventListener('hashchange', openFromHash);
    window.addEventListener('load', openFromHash);
  }

  // Project search and topic filters.
  var finder = document.querySelector('[data-finder]');
  if (finder) {
    var input = finder.querySelector('[data-search]');
    var filterButtons = Array.prototype.slice.call(finder.querySelectorAll('[data-filter]'));
    var tiles = Array.prototype.slice.call(document.querySelectorAll('[data-tiles] .tile'));
    var count = finder.querySelector('[data-count]');
    var empty = document.querySelector('[data-empty]');
    var topic = 'all';
    var applyFilters = function () {
      var words = input.value.toLowerCase().replace(/[^a-z0-9+#.]+/g, ' ').trim().split(' ').filter(Boolean);
      var shown = 0;
      tiles.forEach(function (tile) {
        var text = tile.dataset.search;
        var match = (topic === 'all' || tile.dataset.section === topic) &&
          words.every(function (w) { return text.indexOf(' ' + w) !== -1; });
        tile.hidden = !match;
        if (match) shown++;
      });
      filterButtons.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.filter === topic ? 'true' : 'false'); });
      count.textContent = shown === tiles.length ? 'Showing all ' + shown + ' projects' : 'Showing ' + shown + ' of ' + tiles.length + ' projects';
      empty.hidden = shown !== 0;
    };
    var setTopic = function (value) {
      topic = filterButtons.some(function (b) { return b.dataset.filter === value; }) ? value : 'all';
      applyFilters();
    };
    filterButtons.forEach(function (b) {
      b.addEventListener('click', function () {
        setTopic(b.dataset.filter);
        history.replaceState(null, '', topic === 'all' ? location.pathname : '#' + topic);
      });
    });
    input.addEventListener('input', applyFilters);
    document.querySelector('[data-reset]').addEventListener('click', function () {
      input.value = '';
      setTopic('all');
      input.focus();
    });
    setTopic(location.hash.slice(1));
    window.addEventListener('hashchange', function () { setTopic(location.hash.slice(1)); });
  }

  // Konami code: toggles arcade mode for the rest of the visit.
  var KONAMI = ['ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a'];
  var konamiAt = 0;
  var toast = document.querySelector('.toast');
  var toastTimer;
  function setArcade(on) {
    document.documentElement.classList.toggle('arcade', on);
    try { sessionStorage.setItem('arcade', on ? '1' : ''); } catch (e) {}
  }
  try { if (sessionStorage.getItem('arcade')) setArcade(true); } catch (e) {}
  document.addEventListener('keydown', function (event) {
    var key = event.key.length === 1 ? event.key.toLowerCase() : event.key;
    konamiAt = key === KONAMI[konamiAt] ? konamiAt + 1 : (key === KONAMI[0] ? 1 : 0);
    if (konamiAt < KONAMI.length) return;
    konamiAt = 0;
    var on = !document.documentElement.classList.contains('arcade');
    setArcade(on);
    if (!toast) return;
    toast.hidden = !on;
    clearTimeout(toastTimer);
    if (on) toastTimer = setTimeout(function () { toast.hidden = true; }, 7000);
  });

  // Twinkling pixel stars behind the hero.
  var canvas = document.querySelector('[data-stars]');
  if (canvas && canvas.getContext) {
    var ctx = canvas.getContext('2d');
    var stars = [];
    var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var frame = 0;
    var sizeStars = function () {
      var ratio = window.devicePixelRatio || 1;
      canvas.width = canvas.offsetWidth * ratio;
      canvas.height = canvas.offsetHeight * ratio;
      ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
      stars = [];
      var count = Math.floor((canvas.offsetWidth * canvas.offsetHeight) / 9000);
      for (var i = 0; i < count; i++) {
        var r = Math.random();
        stars.push({
          x: Math.random() * canvas.offsetWidth,
          y: Math.random() * canvas.offsetHeight,
          s: r < 0.75 ? 1 : r < 0.93 ? 2 : 3,
          a: 0.25 + Math.random() * 0.6,
          speed: 0.004 + Math.random() * 0.016,
          phase: Math.random() * Math.PI * 2,
          color: r < 0.6 ? '#ffffff' : r < 0.85 ? '#ffadd8' : '#fbbf24'
        });
      }
    };
    var drawStars = function () {
      ctx.clearRect(0, 0, canvas.offsetWidth, canvas.offsetHeight);
      frame++;
      stars.forEach(function (s) {
        ctx.globalAlpha = still ? s.a : s.a * (0.55 + 0.45 * Math.sin(frame * s.speed + s.phase));
        ctx.fillStyle = s.color;
        ctx.fillRect(Math.round(s.x), Math.round(s.y), s.s, s.s);
      });
      if (!still) requestAnimationFrame(drawStars);
    };
    sizeStars();
    drawStars();
    window.addEventListener('resize', function () { sizeStars(); if (still) drawStars(); }, { passive: true });
  }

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
