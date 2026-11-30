/* Milabi Trading PLC — scroll-driven home page hero.

   The first screen is a normal hero: the headline and the excavator. Scrolling through the stage:
     0.02 → 0.35  the headline and excavator fade out;
     0.15 → 0.7   the construction scene (or the client's photos) fades in, settling from a slight zoom;
     0.75 → 1     a caption fades in over the full-screen scene.
   Once the visitor starts scrolling into it, the rest plays through on its own (like the Abat
   Abebe Law Office site), and scrolling back up plays it back to the start.
   With reduced motion, no JS, or on phones, the stage stays "static" (a normal hero). */
(function () {
  'use strict';

  var stage = document.getElementById('zoomStage');
  var sticky = document.getElementById('zoomSticky');
  var photos = document.getElementById('slides');
  var caption = document.getElementById('zoomCaption');
  var art = stage && stage.querySelector('.hero-side');
  if (!stage || !sticky || !photos || !art) return;
  var fades = Array.prototype.slice.call(stage.querySelectorAll('.zoom-fade'));
  var header = document.querySelector('.site-header');

  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var phone = window.matchMedia('(max-width: 700px)');

  function clamp(v, lo, hi) { lo = lo === undefined ? 0 : lo; hi = hi === undefined ? 1 : hi; return Math.min(hi, Math.max(lo, v)); }
  function smooth(t) { return t * t * (3 - 2 * t); }
  function span(p, a, b) { return clamp((p - a) / (b - a)); }

  var start = null, boxW = 0, stick = 0, rMax = 1;
  var vis = { top: 0, bottom: 0 }, target = { x: 0, y: 0 }, lastInert = null;

  function reset() {
    photos.style.clipPath = ''; photos.style.opacity = ''; photos.style.transform = '';
    if (caption) caption.style.opacity = '';
    fades.forEach(function (el) { el.style.opacity = ''; el.inert = false; });
  }

  function measure() {
    reset();
    var hdr = header ? header.offsetHeight : 0;
    stage.style.setProperty('--hdr', hdr + 'px');
    var vh = window.innerHeight;
    stick = Math.min(hdr, vh - sticky.offsetHeight);   /* pin under the header, or at the hero's bottom if it is taller */
    stage.style.setProperty('--stick', stick + 'px');
    var box = sticky.getBoundingClientRect();
    var a = art.getBoundingClientRect();
    if (!a.width || !a.height) return false;
    boxW = box.width;
    /* The circle starts in the middle of the excavator, about the size of its cab */
    start = { x: a.left - box.left + a.width / 2, y: a.top - box.top + a.height / 2, r: Math.min(a.width, a.height) * 0.42 };
    vis = { top: Math.max(0, hdr - stick), bottom: vh - stick };
    target = { x: boxW / 2, y: (vis.top + vis.bottom) / 2 };
    rMax = Math.hypot(boxW / 2, (vis.bottom - vis.top) / 2) * 1.05;   /* reaches every corner */
    return true;
  }

  function progress() {
    var rect = stage.getBoundingClientRect();
    var travel = rect.height - sticky.offsetHeight;
    return travel > 0 ? clamp((stick - rect.top) / travel) : 0;
  }

  function render() {
    if (!start || stage.classList.contains('static')) return;
    var p = progress();
    /* The headline and excavator fade out while the scene fades in, settling from a slight zoom */
    var textOut = 1 - span(p, 0.02, 0.35);
    fades.forEach(function (el) { el.style.opacity = String(textOut); });
    var sceneIn = smooth(span(p, 0.15, 0.7));
    photos.style.clipPath = 'none';
    photos.style.opacity = sceneIn >= 1 ? '' : sceneIn.toFixed(3);
    var zoom = 1.12 - 0.12 * smooth(span(p, 0.15, 1));
    photos.style.transform = zoom > 1.0005 ? 'scale(' + zoom.toFixed(4) + ')' : '';
    if (caption) caption.style.opacity = String(span(p, 0.75, 1));
    var inert = textOut < 0.5;
    if (inert !== lastInert) { fades.forEach(function (el) { el.inert = inert; }); lastInert = inert; }
  }

  function enable() {
    if (reduceMotion || phone.matches) { disable(); return; }
    stage.classList.remove('static');
    if (!measure()) { disable(); return; }
    lastInert = null;
    render();
  }
  function disable() { stage.classList.add('static'); reset(); start = null; }

  /* ----- Auto-play: once the visitor scrolls into the stage it plays to the end on its own;
     scrolling back up from below plays it back to the start. */
  var GATE = 0.03, DURATION = 2600, playing = false, lastY = window.scrollY, navigatingUntil = 0;
  function easeInOut(t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  function range() {
    if (stage.classList.contains('static')) return null;
    var s0 = stage.getBoundingClientRect().top + window.scrollY - stick;
    var travel = stage.offsetHeight - sticky.offsetHeight;
    return travel > 0 ? { start: s0, end: s0 + travel } : null;
  }
  function block(e) { if (playing) e.preventDefault(); }
  window.addEventListener('wheel', block, { passive: false });
  window.addEventListener('touchmove', block, { passive: false });
  var KEYS = ['ArrowDown', 'ArrowUp', 'PageDown', 'PageUp', 'Home', 'End', ' '];
  window.addEventListener('keydown', function (e) { if (playing && KEYS.indexOf(e.key) > -1) e.preventDefault(); });
  function play(from, to) {
    playing = true;
    var root = document.documentElement;
    root.classList.add('hero-playing');
    var r = range(), full = r ? r.end - r.start : Math.abs(to - from);
    var ms = Math.max(900, DURATION * (full > 0 ? Math.abs(to - from) / full : 1));
    var t0 = performance.now(), smoothWas = root.style.scrollBehavior;
    root.style.scrollBehavior = 'auto';
    function step(now) {
      var t = Math.min(1, (now - t0) / ms);
      window.scrollTo(0, from + (to - from) * easeInOut(t));
      render();
      if (t < 1) { requestAnimationFrame(step); return; }
      root.style.scrollBehavior = smoothWas;
      root.classList.remove('hero-playing');
      lastY = window.scrollY;
      playing = false;
    }
    requestAnimationFrame(step);
  }
  window.addEventListener('scroll', function () {
    var y = window.scrollY, down = y > lastY;
    lastY = y;
    render();
    if (playing || performance.now() < navigatingUntil) return;
    var r = range();
    if (!r || y >= r.end - 1) return;
    var gate = r.start + (r.end - r.start) * GATE;
    if (down && y > gate) play(y, r.end);
    else if (!down && y > r.start + 1) play(y, r.start);
  }, { passive: true });
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('a[href^="#"]')) navigatingUntil = performance.now() + 1500;
  });

  /* ----- Photos: when the client's photos are listed, they cross-fade every 5 seconds */
  var slides = photos.querySelectorAll('.slide');
  if (slides.length > 1 && !reduceMotion) {
    var cur = 0;
    setInterval(function () {
      slides[cur].classList.remove('on');
      cur = (cur + 1) % slides.length;
      slides[cur].classList.add('on');
    }, 5000);
  }

  var lastW = window.innerWidth, resizeTimer;
  window.addEventListener('resize', function () {
    if (window.innerWidth === lastW && start) { render(); return; }   /* phone address bar */
    lastW = window.innerWidth;
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(enable, 150);
  });
  if (document.readyState === 'complete') enable();
  else window.addEventListener('load', enable);
})();
