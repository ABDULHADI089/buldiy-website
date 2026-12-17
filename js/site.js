/* site.js - v3.1.0 - 2026-12-17 */
/* Progressive enhancement only: every page works without this file (spec 11). Vanilla ES2017. */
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
  var CHEV = '<svg class="deal__go" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" ' +
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>';

  root.classList.add('js');

  // header
  var hdr = $('.hdr');
  var nav = $('#site-nav');
  var toggle = $('#nav-toggle');
  var svcItem = $('.hdr__item--svc');
  var svcBtn = $('#svc-trigger');
  var hoverTimer = null;
  var openedByHover = false;
  var ticking = false;

  function onScroll() {
    if (!hdr || ticking) { return; }
    ticking = true;
    window.requestAnimationFrame(function () {
      ticking = false;
      hdr.classList.toggle('is-scrolled', (window.scrollY || 0) > 4);
    });
  }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  function svcOpen() { return !!svcItem && svcItem.classList.contains('is-open'); }
  function setSvc(open) {
    if (!svcItem) { return; }
    svcItem.classList.toggle('is-open', open);
    if (svcBtn) { svcBtn.setAttribute('aria-expanded', open ? 'true' : 'false'); }
    if (!open) { openedByHover = false; }
  }
  if (svcItem && svcBtn) {
    var hoverOk = function (e) { return e.pointerType === 'mouse' && desktopMq.matches && hoverMq.matches; };
    svcBtn.addEventListener('click', function () {
      clearTimeout(hoverTimer);
      if (openedByHover) { openedByHover = false; setSvc(true); return; }
      setSvc(!svcOpen());
    });
    svcItem.addEventListener('pointerenter', function (e) {
      if (hoverOk(e)) { clearTimeout(hoverTimer); openedByHover = true; setSvc(true); }
    });
    svcItem.addEventListener('pointerleave', function (e) {
      if (hoverOk(e)) { clearTimeout(hoverTimer); hoverTimer = setTimeout(function () { setSvc(false); }, 200); }
    });
    svcItem.addEventListener('focusout', function (e) {
      if (e.relatedTarget && !svcItem.contains(e.relatedTarget)) { setSvc(false); }
    });
  }

  function menuOpen() { return !!nav && nav.classList.contains('is-open'); }
  function setMenu(open) {
    if (!toggle || !nav) { return; }
    nav.classList.toggle('is-open', open);
    root.classList.toggle('menu-open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    if (!open) { setSvc(false); }
  }
  function focusables(ctx) {
    return $$('a[href], button:not([disabled])', ctx).filter(function (el) { return el.offsetParent !== null; });
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = !menuOpen();
      setMenu(open);
      if (open) { var first = $('.hdr__trigger', nav) || $('a', nav); if (first) { first.focus(); } }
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
      } else if (menuOpen()) {
        setMenu(false);
        if (toggle) { toggle.focus(); }
      }
      return;
    }
    if (e.key === 'Tab' && menuOpen() && toggle) {
      // Focus stays inside the open mobile menu.
      var items = [toggle].concat(focusables(nav));
      var n = items.length;
      var i = items.indexOf(doc.activeElement);
      e.preventDefault();
      items[i === -1 ? 0 : (i + (e.shiftKey ? n - 1 : 1)) % n].focus();
    }
  });
  desktopMq.addEventListener('change', function (e) {
    if (e.matches) { setMenu(false); setSvc(false); }
  });

  // pricing toggles
  var pricing = doc.getElementById('pricing');
  if (pricing) {
    var currency = 'eur';
    var billing = 'm';
    var currencyBtns = $$('[data-currency]', pricing);
    var billingBtns = $$('[data-billing]', pricing);
    var priceEls = $$('[data-price]', pricing);
    var statusEl = doc.getElementById('pricing-status');

    function setPressed(btns, attr, value) {
      btns.forEach(function (btn) {
        btn.setAttribute('aria-pressed', btn.getAttribute(attr) === value ? 'true' : 'false');
      });
    }
    function renderPricing() {
      var sym = currency === 'eur' ? '€' : '$';
      var period = billing === 'm' ? '/month' : '/year';
      priceEls.forEach(function (el) {
        var value = el.getAttribute('data-' + currency + '-' + billing);
        if (value !== null) { el.textContent = value; }
        if (!reduce()) { el.classList.remove('is-swap'); void el.offsetWidth; el.classList.add('is-swap'); }
      });
      $$('[data-symbol]', pricing).forEach(function (el) { el.textContent = sym; });
      $$('[data-period]', pricing).forEach(function (el) { el.textContent = period; });
      if (statusEl) {
        statusEl.textContent = $$('.plan', pricing).map(function (plan) {
          return $('.plan__name', plan).textContent + ' ' + sym + $('[data-price]', plan).textContent + period;
        }).join('. ') + '.';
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

  // live deal board
  function initBoards() {
    $$('[data-board]').forEach(function (board) {
      if (board.hasAttribute('data-board-ready')) { return; }
      board.setAttribute('data-board-ready', '');
      var status = $('[data-board-status]', board);
      var cols = $$('.board__col', board);

      // Each static card becomes a button with the same id and children.
      $$('.deal', board).forEach(function (div) {
        var btn = doc.createElement('button');
        btn.type = 'button';
        btn.className = 'deal';
        btn.id = div.id;
        while (div.firstChild) { btn.appendChild(div.firstChild); }
        btn.insertAdjacentHTML('beforeend', CHEV);
        div.parentNode.replaceChild(btn, div);
      });

      function colOf(deal) { return deal.closest('.board__col'); }
      function headOf(col) { return $('.board__head', col); }
      function describe(deal) { deal.setAttribute('aria-describedby', headOf(colOf(deal)).id); }

      function relocate(deal, col, done) {
        var item = deal.parentNode;
        var list = $('.board__list', col);
        function doMove() {
          list.appendChild(item);
          describe(deal);
          if (done) { done(); }
        }
        if (doc.startViewTransition && !reduce()) {
          deal.style.viewTransitionName = 'b3-' + deal.id;
          var vt = doc.startViewTransition(doMove);
          vt.finished.then(function () { deal.style.viewTransitionName = ''; });
        } else {
          doMove();
        }
      }
      function move(deal, col) {
        relocate(deal, col, function () { deal.focus({ preventScroll: true }); });
        if (status) { status.textContent = $('.deal__name', deal).textContent + ': ' + headOf(col).textContent; }
      }

      var deals = $$('.deal', board);
      deals.forEach(function (deal) {
        describe(deal);
        deal.addEventListener('click', function () {
          move(deal, cols[(cols.indexOf(colOf(deal)) + 1) % cols.length]);
        });
      });
      if (board.hasAttribute('data-board-demo') && !reduce()) {
        var demoOn = true;
        var cancelDemo = function () { demoOn = false; };
        ['pointerdown', 'keydown', 'wheel', 'touchstart'].forEach(function (type) {
          doc.addEventListener(type, cancelDemo, { passive: true, once: true });
        });
        board.addEventListener('focusin', cancelDemo, { once: true });
        $('#deal-3', board).addEventListener('animationend', function () {
          setTimeout(function () {
            var deal = $('#deal-1', board);
            if (!demoOn || colOf(deal) !== cols[0]) { return; }
            demoOn = false;
            relocate(deal, cols[1]);
          }, 1400);
        }, { once: true });
      }

      if (hoverMq.matches) {
        var dragging = null;
        deals.forEach(function (deal) {
          deal.setAttribute('draggable', 'true');
          deal.addEventListener('dragstart', function (e) {
            dragging = deal;
            deal.classList.add('is-dragging');
            if (e.dataTransfer) { e.dataTransfer.effectAllowed = 'move'; e.dataTransfer.setData('text/plain', deal.id); }
          });
          deal.addEventListener('dragend', function () { deal.classList.remove('is-dragging'); dragging = null; });
        });
        cols.forEach(function (col) {
          var list = $('.board__list', col);
          list.addEventListener('dragover', function (e) {
            if (!dragging) { return; }
            e.preventDefault();
            list.classList.add('is-over');
          });
          list.addEventListener('dragleave', function (e) {
            if (!e.relatedTarget || !list.contains(e.relatedTarget)) { list.classList.remove('is-over'); }
          });
          list.addEventListener('drop', function (e) {
            e.preventDefault();
            list.classList.remove('is-over');
            if (dragging) { move(dragging, col); }
          });
        });
      }
    });
  }

  // CRM module tabs
  function initTabs() {
    $$('[data-tabs]').forEach(function (mod) {
      var list = $('.modules__tabs', mod);
      var tabs = $$('.modules__tab', mod);
      if (!list || !tabs.length) { return; }
      var sec = mod.closest('section');
      var heading = sec ? $('h2', sec) : null;
      var bar = doc.createElement('span');
      bar.className = 'modules__bar';
      bar.setAttribute('aria-hidden', 'true');
      list.appendChild(bar);
      list.setAttribute('role', 'tablist');
      if (heading && heading.id) { list.setAttribute('aria-labelledby', heading.id); }

      var panels = tabs.map(function (tab) {
        var key = tab.getAttribute('data-key');
        var panel = doc.getElementById('panel-' + key);
        tab.id = 'tab-' + key;
        tab.setAttribute('role', 'tab');
        tab.setAttribute('aria-controls', 'panel-' + key);
        tab.setAttribute('aria-selected', 'false');
        tab.tabIndex = -1;
        panel.setAttribute('role', 'tabpanel');
        panel.setAttribute('aria-labelledby', tab.id);
        panel.tabIndex = 0;
        return panel;
      });
      var current = 0;

      function moveBar(i, instant) {
        if (instant) { bar.style.transition = 'none'; }
        bar.style.transform = 'translateX(' + tabs[i].offsetLeft + 'px) scaleX(' + tabs[i].offsetWidth + ')';
        if (instant) { void bar.offsetWidth; bar.style.transition = ''; }
      }
      // Workflow nodes light one after another (M11); reduced motion lights them all at once.
      function lightWorkflow(panel, instant) {
        $$('.flow__node', panel).forEach(function (node, j) {
          node.classList.remove('is-lit');
          if (reduce() || instant) { node.classList.add('is-lit'); } else { setTimeout(function () { node.classList.add('is-lit'); }, 90 * j); }
        });
      }
      function select(i, focus, first) {
        current = i;
        tabs.forEach(function (t, j) {
          t.setAttribute('aria-selected', j === i ? 'true' : 'false');
          t.tabIndex = j === i ? 0 : -1;
        });
        panels.forEach(function (p, j) { p.hidden = j !== i; });
        moveBar(i, first);
        var panel = panels[i];
        if (!reduce() && !first) { panel.classList.remove('is-entering'); void panel.offsetWidth; panel.classList.add('is-entering'); }
        if ($('.flow__node', panel)) { lightWorkflow(panel, first); }
        if (focus) { tabs[i].focus(); tabs[i].scrollIntoView({ block: 'nearest', inline: 'nearest' }); }
      }

      tabs.forEach(function (tab, i) { tab.addEventListener('click', function () { select(i, false); }); });
      list.addEventListener('keydown', function (e) {
        var i = tabs.indexOf(doc.activeElement);
        var n = tabs.length;
        var j = -1;
        if (i < 0) { return; }
        if (e.key === 'ArrowRight') { j = (i + 1) % n; }
        else if (e.key === 'ArrowLeft') { j = (i - 1 + n) % n; }
        else if (e.key === 'Home') { j = 0; }
        else if (e.key === 'End') { j = n - 1; }
        if (j >= 0) { e.preventDefault(); select(j, true); }
      });
      function hint() { list.classList.toggle('has-more', list.scrollWidth - list.clientWidth - list.scrollLeft > 4); }
      list.addEventListener('scroll', hint, { passive: true });
      window.addEventListener('resize', function () { moveBar(current); hint(); }, { passive: true });
      if (doc.fonts) { doc.fonts.ready.then(function () { moveBar(current, true); hint(); }); }
      select(0, false, true);
      hint();
    });
  }

  initBoards();
  initTabs();

  // proof sheet lightbox
  var galleryLinks = $$('[data-gallery] a[href]');
  var dialog = $('dialog.lightbox');
  if (galleryLinks.length && dialog && typeof dialog.showModal === 'function') {
    var total = galleryLinks.length;
    var index = 0;
    var opener = null;
    var countEl = $('.lightbox__count', dialog);
    var imgEl = $('.lightbox__img', dialog);
    var figureEl = $('.lightbox__figure', dialog);
    var stageEl = $('.lightbox__stage', dialog);
    var closeBtn = $('.lightbox__close', dialog);
    var prevBtn = $('.lightbox__prev', dialog);
    var nextBtn = $('.lightbox__next', dialog);

    function preload(i) { new Image().src = galleryLinks[(i + total) % total].getAttribute('href'); }

    function showPhoto(i) {
      index = (i + total) % total;
      var link = galleryLinks[index];
      var thumb = link.querySelector('img');
      imgEl.setAttribute('src', link.getAttribute('href'));
      imgEl.alt = thumb ? thumb.getAttribute('alt') || '' : '';
      countEl.textContent = (index + 1) + ' / ' + total;
      imgEl.classList.remove('is-swap');
      if (!reduce()) { void imgEl.offsetWidth; imgEl.classList.add('is-swap'); }
      preload(index + 1);
      preload(index - 1);
    }
    function openPhoto(i) {
      opener = galleryLinks[i];
      showPhoto(i);
      root.classList.add('lb-open');
      if (!dialog.open) { dialog.showModal(); }
      closeBtn.focus();
    }
    function closePhoto() { if (dialog.open) { dialog.close(); } }

    galleryLinks.forEach(function (link, i) {
      link.addEventListener('click', function (event) {
        // Modified clicks (new tab, new window) keep the normal link behaviour.
        if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) { return; }
        event.preventDefault();
        openPhoto(i);
      });
    });
    closeBtn.addEventListener('click', closePhoto);
    prevBtn.addEventListener('click', function () { showPhoto(index - 1); });
    nextBtn.addEventListener('click', function () { showPhoto(index + 1); });
    dialog.addEventListener('click', function (event) {
      if (event.target === dialog || event.target === stageEl || event.target === figureEl) { closePhoto(); }
    });
    dialog.addEventListener('keydown', function (event) {
      if (event.key === 'ArrowLeft') { event.preventDefault(); showPhoto(index - 1); }
      else if (event.key === 'ArrowRight') { event.preventDefault(); showPhoto(index + 1); }
      else if (event.key === 'Tab') {
        // Focus stays inside the viewer while it is open.
        if (event.shiftKey && doc.activeElement === closeBtn) { event.preventDefault(); nextBtn.focus(); }
        else if (!event.shiftKey && doc.activeElement === nextBtn) { event.preventDefault(); closeBtn.focus(); }
      }
    });
    // Escape closes natively; closing returns focus to the thumbnail that opened it.
    dialog.addEventListener('close', function () {
      root.classList.remove('lb-open');
      if (opener) { opener.focus(); }
    });
    // Optional swipe on the photo. Buttons and keys work without it.
    var swipeX = null;
    var swipeY = null;
    stageEl.addEventListener('touchstart', function (event) {
      swipeX = event.touches.length === 1 ? event.touches[0].clientX : null;
      swipeY = event.touches.length === 1 ? event.touches[0].clientY : null;
    }, { passive: true });
    stageEl.addEventListener('touchend', function (event) {
      if (swipeX === null || !event.changedTouches.length) { return; }
      var dx = event.changedTouches[0].clientX - swipeX;
      var dy = event.changedTouches[0].clientY - swipeY;
      swipeX = null;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) { showPhoto(index + (dx < 0 ? 1 : -1)); }
    }, { passive: true });
  }

})();
