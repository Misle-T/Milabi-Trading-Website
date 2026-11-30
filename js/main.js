/* Milabi Trading PLC — site behaviour (no libraries needed) */
(function () {
  'use strict';

  /* ---- Form settings ----------------------------------------------------
     Forms post to a form service so they work on any basic web host.
     1. Create a free form at https://formspree.io (or similar).
     2. Paste its endpoint below, e.g. 'https://formspree.io/f/abcdwxyz'.
     Until an endpoint is set, forms show a preview message instead of sending. */
  var FORM_ENDPOINT = '';

  /* Messages in the page's language (English, or Amharic on the am/ pages) */
  var AM = document.documentElement.lang === 'am';
  var MSG = AM ? {
    notConnected: 'ቅጹ ገና አልተገናኘም። እባክዎ በ+251 911 101 007 ይደውሉ ወይም ወደ info@milabitrading.com ኢሜይል ይላኩ።',
    sending: 'በመላክ ላይ…',
    thanks: 'እናመሰግናለን። በአንድ የሥራ ቀን ውስጥ እናገኝዎታለን።',
    failed: 'ይቅርታ፣ አልተላከም። እባክዎ እንደገና ይሞክሩ ወይም በ+251 911 101 007 ይደውሉ።',
    menu: 'ማውጫ', close: 'ዝጋ'
  } : {
    notConnected: 'This form is not connected yet. Please call +251 911 101 007 or email info@milabitrading.com.',
    sending: 'Sending…',
    thanks: 'Thank you. We will get back to you within one working day.',
    failed: 'Sorry, that did not send. Please try again, or call +251 911 101 007.',
    menu: 'Menu', close: 'Close'
  };

  /* Header shadow once the page scrolls */
  var hdrEl = document.querySelector('.site-header');
  if (hdrEl) {
    var onScroll = function () { hdrEl.classList.toggle('is-scrolled', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* Reveal on scroll: cards, steps and section heads rise in as they come into view */
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!still && 'IntersectionObserver' in window) {
    var targets = document.querySelectorAll('.sec-head, .hair, .card, .pill-card, .machine, .steps li, .tile, .values > div, .cta-box, .related, .method, .licence, .faq, .table-box, .facts > div, .lists > div, .rate-box, .quote-form, .info-box, .pull');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    targets.forEach(function (el) {
      if (el.parentElement && el.parentElement.classList.contains('hair')) return;   /* the grid rises as one */
      var r = el.getBoundingClientRect();
      if (r.top < window.innerHeight * 0.92) return;            /* already on screen: no animation */
      var sibs = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      el.style.setProperty('--d', Math.min(sibs, 5) * 0.08 + 's');
      el.classList.add('reveal');
      io.observe(el);
    });
  }

  /* Mobile menu */
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? MSG.close : MSG.menu;
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.textContent = MSG.menu;
        toggle.focus();
      }
    });
  }

  /* Machine filter (machines page) */
  var chips = document.querySelectorAll('[data-filter]');
  var machines = document.querySelectorAll('[data-kind]');
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      var f = chip.getAttribute('data-filter');
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'); });
      machines.forEach(function (m) { m.hidden = !(f === 'all' || m.getAttribute('data-kind') === f); });
    });
  });

  /* Rate tabs (machine detail pages)
     <div data-rates='{"wet":{"note":"...","rows":[["Per day","[RATE]"],...]}, "dry":{...}}'> */
  document.querySelectorAll('[data-rates]').forEach(function (box) {
    var data;
    try { data = JSON.parse(box.getAttribute('data-rates')); } catch (e) { return; }
    var tabs = box.querySelectorAll('[data-tab]');
    var note = box.querySelector('[data-rate-note]');
    var body = box.querySelector('[data-rate-rows]');
    function show(key) {
      var d = data[key];
      if (!d) return;
      tabs.forEach(function (t) { t.setAttribute('aria-pressed', t.getAttribute('data-tab') === key ? 'true' : 'false'); });
      if (note) note.textContent = d.note;
      if (body) {
        body.textContent = '';
        d.rows.forEach(function (r) {
          var tr = document.createElement('tr');
          var a = document.createElement('td'); a.textContent = r[0];
          var b = document.createElement('td'); b.textContent = r[1];
          tr.appendChild(a); tr.appendChild(b); body.appendChild(tr);
        });
      }
    }
    tabs.forEach(function (t) { t.addEventListener('click', function () { show(t.getAttribute('data-tab')); }); });
    show(tabs.length ? tabs[0].getAttribute('data-tab') : 'wet');
  });

  /* Pre-select the machine on the quote form, e.g. contact.html?machine=Excavator */
  var machineSelect = document.getElementById('q-machine');
  if (machineSelect && window.URLSearchParams) {
    var wanted = new URLSearchParams(window.location.search).get('machine');
    if (wanted) {
      Array.prototype.forEach.call(machineSelect.options, function (o) {
        if (o.value.toLowerCase() === wanted.toLowerCase()) machineSelect.value = o.value;
      });
    }
  }

  /* Forms */
  document.querySelectorAll('form[data-form]').forEach(function (form) {
    var msg = form.querySelector('.form-msg');
    function say(text, ok) {
      if (!msg) return;
      msg.hidden = false;
      msg.className = 'form-msg ' + (ok ? 'ok' : 'err');
      msg.textContent = text;
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      if (!FORM_ENDPOINT) {
        say(MSG.notConnected, false);
        return;
      }
      var btn = form.querySelector('[type="submit"]');
      if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = MSG.sending; }
      var fd = new FormData(form);
      fd.append('_subject', form.getAttribute('data-form') + ' — milabitrading.com');
      fetch(FORM_ENDPOINT, { method: 'POST', body: fd, headers: { Accept: 'application/json' } })
        .then(function (r) {
          if (!r.ok) throw new Error('bad status');
          form.reset();
          say(form.getAttribute('data-ok') || MSG.thanks, true);
        })
        .catch(function () {
          say(MSG.failed, false);
        })
        .then(function () {
          if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label; }
        });
    });
  });
})();
