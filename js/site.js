/* site.js - v2.0.0 - 2026-12-17 */
/* Progressive enhancement only. Every page works without this file (spec section 11). Vanilla ES2017. */
(function () {
  'use strict';

  var root = document.documentElement;
  var doc = document;
  var reduceMq = window.matchMedia('(prefers-reduced-motion: reduce)');
  var desktopMq = window.matchMedia('(min-width: 1024px)');
  var hoverMq = window.matchMedia('(hover: hover) and (pointer: fine)');

  function reduce() { return reduceMq.matches; }
  function $(sel, ctx) { return (ctx || doc).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); }
  function hasIO() { return 'IntersectionObserver' in window; }

  root.classList.add('js');

  /* ---------- header: scrolled state, theme from the section under it, hide on scroll ---------- */
  var hdr = $('.hdr');
  var toggle = $('#nav-toggle');
  var nav = $('#site-nav');
  var svcItem = $('.hdr__item--mega');
  var svcBtn = $('#svc-trigger');
  var hoverTimer = null;
  var openedByHover = false;
  var lastY = window.scrollY || 0;
  var hdrH = 64;
  var ticking = false;

  function menuOpen() { return !!nav && nav.classList.contains('is-open'); }
  function svcOpen() { return !!svcItem && svcItem.classList.contains('is-open'); }

  function setSvc(open) {
    if (!svcItem) { return; }
    svcItem.classList.toggle('is-open', open);
    if (svcBtn) { svcBtn.setAttribute('aria-expanded', open ? 'true' : 'false'); }
    if (!open) { openedByHover = false; }
  }

  function setMenu(open) {
    if (!toggle || !nav) { return; }
    nav.classList.toggle('is-open', open);
    root.classList.toggle('menu-open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    if (!open) { setSvc(false); }
  }

  function measure() { hdrH = hdr ? hdr.offsetHeight || 64 : 64; }

  function theme() {
    if (!hdr || !doc.elementsFromPoint) { return; }
    var els = doc.elementsFromPoint(window.innerWidth / 2, hdrH / 2 + hdrH);
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (el.closest && el.closest('.hdr')) { continue; }
      var host = el.closest ? el.closest('[data-theme]') : null;
      if (host) {
        var t = host.getAttribute('data-theme');
        if (t && hdr.getAttribute('data-theme') !== t) { hdr.setAttribute('data-theme', t); }
        return;
      }
    }
  }

  function hideCheck(y) {
    if (!hdr) { return; }
    var dy = y - lastY;
    if (reduce() || menuOpen() || svcOpen() || hdr.contains(doc.activeElement)) {
      hdr.classList.remove('is-hidden');
    } else if (y > 480 && dy > 6) {
      hdr.classList.add('is-hidden');
    } else if (dy < -6) {
      hdr.classList.remove('is-hidden');
    }
    if (Math.abs(dy) > 6) { lastY = y; }
  }

  function onScroll() {
    if (ticking) { return; }
    ticking = true;
    window.requestAnimationFrame(function () {
      ticking = false;
      var y = window.scrollY || 0;
      if (hdr) { hdr.classList.toggle('is-scrolled', y > 8); }
      hideCheck(y);
      theme();
    });
  }

  function onResize() { measure(); onScroll(); }

  measure();
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onResize, { passive: true });
  window.addEventListener('load', onResize);

  /* ---------- services mega panel (desktop hover intent, click, Esc, outside click, focus out) ---------- */
  if (svcItem && svcBtn) {
    svcBtn.addEventListener('click', function () {
      clearTimeout(hoverTimer);
      if (openedByHover) { openedByHover = false; setSvc(true); return; }
      setSvc(!svcOpen());
    });
    svcItem.addEventListener('pointerenter', function (e) {
      if (e.pointerType === 'mouse' && desktopMq.matches && hoverMq.matches) {
        clearTimeout(hoverTimer);
        openedByHover = true;
        setSvc(true);
      }
    });
    svcItem.addEventListener('pointerleave', function (e) {
      if (e.pointerType === 'mouse' && desktopMq.matches && hoverMq.matches) {
        clearTimeout(hoverTimer);
        hoverTimer = setTimeout(function () { setSvc(false); }, 200);
      }
    });
    svcItem.addEventListener('focusout', function (e) {
      if (e.relatedTarget && !svcItem.contains(e.relatedTarget)) { setSvc(false); }
    });
  }

  /* ---------- mobile menu ---------- */
  function focusables(ctx) {
    return $$('a[href], button:not([disabled])', ctx).filter(function (el) { return el.offsetParent !== null; });
  }

  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = !menuOpen();
      setMenu(open);
      if (open) {
        var first = $('.hdr__trigger', nav) || $('a', nav);
        if (first) { first.focus(); }
      }
    });
    nav.addEventListener('click', function (e) {
      if (!desktopMq.matches && e.target.closest && e.target.closest('a')) { setMenu(false); }
    });
  }

  doc.addEventListener('click', function (e) {
    if (hdr && !hdr.contains(e.target)) {
      setSvc(false);
      if (!desktopMq.matches) { setMenu(false); }
    }
  });

  doc.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' || e.key === 'Esc') {
      if (svcOpen()) {
        var had = svcItem.contains(doc.activeElement);
        setSvc(false);
        if (had && svcBtn) { svcBtn.focus(); }
        return;
      }
      if (menuOpen()) {
        setMenu(false);
        if (toggle) { toggle.focus(); }
      }
      return;
    }
    if (e.key === 'Tab' && menuOpen() && toggle) {
      var items = [toggle].concat(focusables(nav));
      var n = items.length;
      var i = items.indexOf(doc.activeElement);
      if (i === -1) {
        e.preventDefault();
        items[0].focus();
      } else {
        e.preventDefault();
        items[(i + (e.shiftKey ? n - 1 : 1)) % n].focus();
      }
    }
  });

  desktopMq.addEventListener('change', function (e) {
    if (e.matches) { setMenu(false); setSvc(false); }
  });

  /* ---------- pricing toggles (CRM page, v1 data attributes) ---------- */
  var pricing = doc.getElementById('pricing');
  if (pricing) {
    var currency = 'eur';
    var billing = 'm';
    var currencyBtns = $$('[data-currency]', pricing);
    var billingBtns = $$('[data-billing]', pricing);
    var priceEls = $$('[data-price]', pricing);
    var symbolEls = $$('[data-symbol]', pricing);
    var periodEls = $$('[data-period]', pricing);
    var plansEl = $('.plans', pricing);
    var statusEl = doc.getElementById('pricing-status');

    function setPressed(btns, attr, value) {
      btns.forEach(function (btn) {
        btn.setAttribute('aria-pressed', btn.getAttribute(attr) === value ? 'true' : 'false');
      });
    }

    function renderPricing() {
      priceEls.forEach(function (el) {
        var value = el.getAttribute('data-' + currency + '-' + billing);
        if (value !== null) { el.textContent = value; }
      });
      symbolEls.forEach(function (el) { el.textContent = currency === 'eur' ? '€' : '$'; });
      periodEls.forEach(function (el) { el.textContent = billing === 'm' ? '/month' : '/year'; });
      if (plansEl && !reduce()) {
        plansEl.classList.remove('is-swap');
        void plansEl.offsetWidth;
        plansEl.classList.add('is-swap');
      }
      if (statusEl) {
        var sym = currency === 'eur' ? '€' : '$';
        var parts = [];
        $$('.plan', pricing).forEach(function (plan) {
          var nameEl = $('.plan__name', plan);
          var amountEl = $('[data-price]', plan);
          var periodEl = $('[data-period]', plan);
          if (nameEl && amountEl && periodEl) {
            parts.push(nameEl.textContent + ' ' + sym + amountEl.textContent + periodEl.textContent);
          }
        });
        statusEl.textContent = parts.join('. ') + '.';
      }
    }

    currencyBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        currency = btn.getAttribute('data-currency');
        setPressed(currencyBtns, 'data-currency', currency);
        renderPricing();
      });
    });
    billingBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        billing = btn.getAttribute('data-billing');
        setPressed(billingBtns, 'data-billing', billing);
        renderPricing();
      });
    });
  }

  /* ---------- reveal on scroll (items already in view show at once) ---------- */
  var revealEls = $$('[data-reveal]');
  if (revealEls.length && !reduce() && hasIO()) {
    var pending = [];
    revealEls.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < window.innerHeight && r.bottom > 0) { el.classList.add('is-visible'); } else { pending.push(el); }
    });
    root.classList.add('js-reveal');
    var rio = new IntersectionObserver(function (entries, ob) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('is-visible');
          ob.unobserve(en.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -10% 0px' });
    pending.forEach(function (el) { rio.observe(el); });
  }

  /* ---------- counters: 0 to the final value once, 1600 ms easeOutExpo ---------- */
  var counters = $$('[data-count]');
  if (counters.length && !reduce() && hasIO()) {
    var cio = new IntersectionObserver(function (entries, ob) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) { return; }
        ob.unobserve(en.target);
        countUp(en.target, parseInt(en.target.getAttribute('data-count'), 10));
      });
    }, { threshold: 0.5 });
    counters.forEach(function (el) { cio.observe(el); });
  }

  function countUp(el, target) {
    var start = null;
    var dur = 1600;
    el.textContent = '0';
    function frame(ts) {
      if (start === null) { start = ts; }
      var t = Math.min(1, (ts - start) / dur);
      var k = t === 1 ? 1 : 1 - Math.pow(2, -10 * t);
      el.textContent = String(Math.round(target * k));
      if (t < 1) { window.requestAnimationFrame(frame); }
    }
    window.requestAnimationFrame(frame);
  }

  /* ---------- scroll story: the step in the middle of the viewport is active ---------- */
  $$('[data-story]').forEach(function (story) {
    var steps = $$('.story__step', story);
    var figs = $$('.story__fig', story);
    var list = $('.story__steps', story);
    if (!steps.length || !list) { return; }
    list.style.setProperty('--p', String(1 / steps.length));
    if (reduce() || !hasIO()) { return; }
    function activate(i) {
      steps.forEach(function (s, j) { s.classList.toggle('is-active', j === i); });
      figs.forEach(function (f, j) { f.classList.toggle('is-active', j === i); });
      list.style.setProperty('--p', String((i + 1) / steps.length));
    }
    var sio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { activate(steps.indexOf(en.target)); }
      });
    }, { rootMargin: '-45% 0px -45% 0px', threshold: 0 });
    steps.forEach(function (s) { sio.observe(s); });
  });

  /* ---------- marquee pause ---------- */
  $$('[data-marquee]').forEach(function (m) {
    var btn = $('.marquee__pause', m);
    if (!btn) { return; }
    btn.addEventListener('click', function () {
      var paused = btn.getAttribute('aria-pressed') !== 'true';
      btn.setAttribute('aria-pressed', paused ? 'true' : 'false');
      btn.setAttribute('aria-label', paused ? 'Play animation' : 'Pause animation');
      m.classList.toggle('is-paused', paused);
    });
  });

  /* ---------- AI prompt typing (once, when visible; full text stays for reduced motion) ---------- */
  var typers = $$('.typing');
  if (typers.length && !reduce() && hasIO()) {
    typers.forEach(function (el) {
      var full = el.textContent;
      var started = false;
      var tio = new IntersectionObserver(function (entries, ob) {
        entries.forEach(function (en) {
          if (!en.isIntersecting || started) { return; }
          started = true;
          ob.disconnect();
          el.textContent = '';
          var i = 0;
          function type() {
            el.textContent = full.slice(0, i);
            if (i < full.length) { i += 1; window.setTimeout(type, 28); }
          }
          window.setTimeout(type, 300);
        });
      }, { threshold: 0.5 });
      tio.observe(el);
    });
  }

  /* ---------- bento spotlight (pointer devices only) ---------- */
  if (hoverMq.matches) {
    $$('.bento').forEach(function (bento) {
      var raf = 0;
      var last = null;
      bento.addEventListener('pointermove', function (e) {
        last = e;
        if (raf) { return; }
        raf = window.requestAnimationFrame(function () {
          raf = 0;
          var target = last.target;
          var cell = target && target.closest ? target.closest('.cell--dark') : null;
          if (!cell) { return; }
          var r = cell.getBoundingClientRect();
          cell.style.setProperty('--mx', (last.clientX - r.left) + 'px');
          cell.style.setProperty('--my', (last.clientY - r.top) + 'px');
        });
      }, { passive: true });
    });
  }

  /* ---------- photo gallery lightbox (v1 behaviour: native dialog, keys, focus loop, swipe) ---------- */
  var gallery = $('[data-gallery]');
  var galleryLinks = gallery ? $$('a[href]', gallery) : [];

  if (galleryLinks.length && typeof HTMLDialogElement === 'function') {
    var total = galleryLinks.length;
    var current = 0;
    var opener = null;
    var icon = {
      close: '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
      prev: '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
      next: '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    };

    var dialog = doc.createElement('dialog');
    dialog.className = 'lightbox';
    dialog.setAttribute('aria-label', 'Photo viewer');
    dialog.innerHTML =
      '<div class="lightbox__bar">' +
        '<p class="lightbox__count" aria-live="polite"></p>' +
        '<button type="button" class="lightbox__btn lightbox__close" aria-label="Close photo viewer">' + icon.close + '</button>' +
      '</div>' +
      '<div class="lightbox__stage">' +
        '<button type="button" class="lightbox__btn lightbox__prev" aria-label="Previous photo">' + icon.prev + '</button>' +
        '<figure class="lightbox__figure"><img class="lightbox__img" alt=""></figure>' +
        '<button type="button" class="lightbox__btn lightbox__next" aria-label="Next photo">' + icon.next + '</button>' +
      '</div>';
    doc.body.appendChild(dialog);

    var countEl = $('.lightbox__count', dialog);
    var imgEl = $('.lightbox__img', dialog);
    var figureEl = $('.lightbox__figure', dialog);
    var stageEl = $('.lightbox__stage', dialog);
    var closeBtn = $('.lightbox__close', dialog);
    var prevBtn = $('.lightbox__prev', dialog);
    var nextBtn = $('.lightbox__next', dialog);

    function preload(index) {
      var pre = new Image();
      pre.src = galleryLinks[(index + total) % total].getAttribute('href');
    }

    function showPhoto(index) {
      current = (index + total) % total;
      var link = galleryLinks[current];
      var thumb = link.querySelector('img');
      imgEl.setAttribute('src', link.getAttribute('href'));
      imgEl.alt = thumb ? thumb.getAttribute('alt') || '' : '';
      countEl.textContent = (current + 1) + ' / ' + total;
      imgEl.classList.remove('is-swap');
      void imgEl.offsetWidth;
      imgEl.classList.add('is-swap');
      preload(current + 1);
      preload(current - 1);
    }

    function openPhoto(index) {
      opener = galleryLinks[index];
      showPhoto(index);
      root.classList.add('lb-open');
      if (!dialog.open) { dialog.showModal(); }
      closeBtn.focus();
    }

    function closePhoto() {
      if (dialog.open) { dialog.close(); }
    }

    galleryLinks.forEach(function (link, index) {
      link.addEventListener('click', function (event) {
        // Modified clicks (new tab, new window) keep the normal link behaviour.
        if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) { return; }
        event.preventDefault();
        openPhoto(index);
      });
    });

    closeBtn.addEventListener('click', closePhoto);
    prevBtn.addEventListener('click', function () { showPhoto(current - 1); });
    nextBtn.addEventListener('click', function () { showPhoto(current + 1); });

    // A click on the dark area around the photo closes the viewer.
    dialog.addEventListener('click', function (event) {
      if (event.target === dialog || event.target === stageEl || event.target === figureEl) { closePhoto(); }
    });

    dialog.addEventListener('keydown', function (event) {
      if (event.key === 'ArrowLeft') {
        event.preventDefault();
        showPhoto(current - 1);
      } else if (event.key === 'ArrowRight') {
        event.preventDefault();
        showPhoto(current + 1);
      } else if (event.key === 'Tab') {
        // Focus stays inside the viewer while it is open.
        if (event.shiftKey && doc.activeElement === closeBtn) {
          event.preventDefault();
          nextBtn.focus();
        } else if (!event.shiftKey && doc.activeElement === nextBtn) {
          event.preventDefault();
          closeBtn.focus();
        }
      }
    });

    // Escape closes natively; closing always returns focus to the thumbnail that opened it.
    dialog.addEventListener('close', function () {
      root.classList.remove('lb-open');
      if (opener) { opener.focus(); }
    });

    // Optional swipe left or right on the photo. Buttons and keys work without it.
    var swipeX = null;
    var swipeY = null;
    stageEl.addEventListener('touchstart', function (event) {
      if (event.touches.length !== 1) { swipeX = null; return; }
      swipeX = event.touches[0].clientX;
      swipeY = event.touches[0].clientY;
    }, { passive: true });
    stageEl.addEventListener('touchend', function (event) {
      if (swipeX === null || !event.changedTouches.length) { return; }
      var dx = event.changedTouches[0].clientX - swipeX;
      var dy = event.changedTouches[0].clientY - swipeY;
      swipeX = null;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) {
        showPhoto(current + (dx < 0 ? 1 : -1));
      }
    }, { passive: true });
  }

})();
