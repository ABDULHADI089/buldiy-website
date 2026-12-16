/* site.js - v1.2.0 - 2026-12-17 */
/* Progressive enhancement only. The site works without this file. */
(function () {
  'use strict';

  var root = document.documentElement;
  var reduceMq = window.matchMedia('(prefers-reduced-motion: reduce)');
  var desktopMq = window.matchMedia('(min-width: 961px)');
  var hoverMq = window.matchMedia('(hover: hover) and (pointer: fine)');

  root.classList.add('js');

  /* ---------- header shadow on scroll ---------- */
  var header = document.querySelector('.site-header');
  function onScroll() {
    if (header) {
      header.classList.toggle('is-scrolled', window.scrollY > 8);
    }
  }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* ---------- navigation ---------- */
  var toggle = document.getElementById('nav-toggle');
  var nav = document.getElementById('site-nav');
  var servicesItem = document.querySelector('.nav-item--services');
  var servicesBtn = document.getElementById('nav-services-btn');
  var hoverTimer = null;
  var openedByHover = false;

  function setServices(open) {
    if (!servicesItem || !servicesBtn) {
      return;
    }
    servicesItem.classList.toggle('is-open', open);
    servicesBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (!open) {
      openedByHover = false;
    }
  }

  function setMenu(open) {
    if (!toggle || !nav) {
      return;
    }
    nav.classList.toggle('is-open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    if (!open) {
      setServices(false);
    }
  }

  function isServicesOpen() {
    return !!servicesItem && servicesItem.classList.contains('is-open');
  }

  function isMenuOpen() {
    return !!nav && nav.classList.contains('is-open');
  }

  if (toggle && nav) {
    toggle.setAttribute('aria-expanded', 'false');
    toggle.addEventListener('click', function () {
      setMenu(!isMenuOpen());
    });
  }

  if (servicesItem && servicesBtn) {
    servicesBtn.setAttribute('aria-expanded', 'false');

    servicesBtn.addEventListener('click', function () {
      clearTimeout(hoverTimer);
      if (openedByHover) {
        // Opened by pointer hover: a click keeps it open instead of closing it.
        openedByHover = false;
        setServices(true);
        return;
      }
      setServices(!isServicesOpen());
    });

    servicesItem.addEventListener('pointerenter', function (event) {
      if (event.pointerType === 'mouse' && desktopMq.matches && hoverMq.matches) {
        clearTimeout(hoverTimer);
        openedByHover = true;
        setServices(true);
      }
    });

    servicesItem.addEventListener('pointerleave', function (event) {
      if (event.pointerType === 'mouse' && desktopMq.matches && hoverMq.matches) {
        clearTimeout(hoverTimer);
        hoverTimer = setTimeout(function () {
          setServices(false);
        }, 200);
      }
    });

    servicesItem.addEventListener('focusout', function (event) {
      if (event.relatedTarget && !servicesItem.contains(event.relatedTarget)) {
        setServices(false);
      }
    });
  }

  if (nav) {
    // Tapping a link in the mobile menu closes the menu.
    nav.addEventListener('click', function (event) {
      if (!desktopMq.matches && event.target.closest && event.target.closest('a')) {
        setMenu(false);
      }
    });

    // Focus leaving the mobile menu for something outside the header closes it.
    nav.addEventListener('focusout', function (event) {
      if (desktopMq.matches || !event.relatedTarget) {
        return;
      }
      if (header && !header.contains(event.relatedTarget)) {
        setMenu(false);
      }
    });
  }

  document.addEventListener('click', function (event) {
    if (header && !header.contains(event.target)) {
      setServices(false);
      if (!desktopMq.matches) {
        setMenu(false);
      }
    }
  });

  document.addEventListener('keydown', function (event) {
    if (event.key !== 'Escape' && event.key !== 'Esc') {
      return;
    }
    if (isServicesOpen()) {
      var hadFocus = servicesItem.contains(document.activeElement);
      setServices(false);
      if (hadFocus && servicesBtn) {
        servicesBtn.focus();
      }
      return;
    }
    if (isMenuOpen()) {
      setMenu(false);
      if (toggle) {
        toggle.focus();
      }
    }
  });

  desktopMq.addEventListener('change', function (event) {
    if (event.matches) {
      setMenu(false);
      setServices(false);
    }
  });

  /* ---------- pricing toggles (CRM page) ---------- */
  var pricing = document.getElementById('pricing');
  if (pricing) {
    var currency = 'eur';
    var billing = 'm';
    var currencyBtns = pricing.querySelectorAll('[data-currency]');
    var billingBtns = pricing.querySelectorAll('[data-billing]');
    var priceEls = pricing.querySelectorAll('[data-price]');
    var symbolEls = pricing.querySelectorAll('[data-symbol]');
    var periodEls = pricing.querySelectorAll('[data-period]');
    var plansEl = pricing.querySelector('.plans');
    var statusEl = document.getElementById('pricing-status');

    function setPressed(btns, attr, value) {
      Array.prototype.forEach.call(btns, function (btn) {
        btn.setAttribute('aria-pressed', btn.getAttribute(attr) === value ? 'true' : 'false');
      });
    }

    function renderPricing() {
      Array.prototype.forEach.call(priceEls, function (el) {
        var value = el.getAttribute('data-' + currency + '-' + billing);
        if (value !== null) {
          el.textContent = value;
        }
      });
      Array.prototype.forEach.call(symbolEls, function (el) {
        el.textContent = currency === 'eur' ? '€' : '$';
      });
      Array.prototype.forEach.call(periodEls, function (el) {
        el.textContent = billing === 'm' ? '/month' : '/year';
      });
      if (plansEl && !reduceMq.matches) {
        plansEl.classList.remove('is-swap');
        void plansEl.offsetWidth;
        plansEl.classList.add('is-swap');
      }
      if (statusEl) {
        var sym = currency === 'eur' ? '€' : '$';
        var parts = [];
        Array.prototype.forEach.call(pricing.querySelectorAll('.plan'), function (plan) {
          var nameEl = plan.querySelector('.plan__name');
          var amountEl = plan.querySelector('[data-price]');
          var periodEl = plan.querySelector('[data-period]');
          if (nameEl && amountEl && periodEl) {
            parts.push(nameEl.textContent + ' ' + sym + amountEl.textContent + periodEl.textContent);
          }
        });
        statusEl.textContent = parts.join('. ') + '.';
      }
    }

    Array.prototype.forEach.call(currencyBtns, function (btn) {
      btn.addEventListener('click', function () {
        currency = btn.getAttribute('data-currency');
        setPressed(currencyBtns, 'data-currency', currency);
        renderPricing();
      });
    });

    Array.prototype.forEach.call(billingBtns, function (btn) {
      btn.addEventListener('click', function () {
        billing = btn.getAttribute('data-billing');
        setPressed(billingBtns, 'data-billing', billing);
        renderPricing();
      });
    });
  }

  /* ---------- reveal on scroll (guarded) ---------- */
  if (!reduceMq.matches && 'IntersectionObserver' in window) {
    var items = document.querySelectorAll('[data-reveal]');
    if (items.length) {
      // Anything already in view is shown at once, before the hiding class is added.
      var pending = [];
      Array.prototype.forEach.call(items, function (el) {
        var rect = el.getBoundingClientRect();
        if (rect.top < window.innerHeight && rect.bottom > 0) {
          el.classList.add('is-visible');
        } else {
          pending.push(el);
        }
      });
      root.classList.add('js-reveal');
      var io = new IntersectionObserver(function (entries, observer) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      pending.forEach(function (el) {
        io.observe(el);
      });
    }
  }
  /* ---------- photo gallery lightbox (guarded, progressive) ---------- */
  var gallery = document.querySelector('[data-gallery]');
  var galleryLinks = gallery ? Array.prototype.slice.call(gallery.querySelectorAll('a[href]')) : [];

  if (galleryLinks.length && typeof HTMLDialogElement === 'function') {
    var total = galleryLinks.length;
    var current = 0;
    var opener = null;
    var icon = {
      close: '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
      prev: '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
      next: '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    };

    var dialog = document.createElement('dialog');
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
    document.body.appendChild(dialog);

    var countEl = dialog.querySelector('.lightbox__count');
    var imgEl = dialog.querySelector('.lightbox__img');
    var figureEl = dialog.querySelector('.lightbox__figure');
    var stageEl = dialog.querySelector('.lightbox__stage');
    var closeBtn = dialog.querySelector('.lightbox__close');
    var prevBtn = dialog.querySelector('.lightbox__prev');
    var nextBtn = dialog.querySelector('.lightbox__next');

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
      preload(current + 1);
      preload(current - 1);
    }

    function openPhoto(index) {
      opener = galleryLinks[index];
      showPhoto(index);
      root.classList.add('lb-open');
      if (!dialog.open) {
        dialog.showModal();
      }
      closeBtn.focus();
    }

    function closePhoto() {
      if (dialog.open) {
        dialog.close();
      }
    }

    galleryLinks.forEach(function (link, index) {
      link.addEventListener('click', function (event) {
        // Modified clicks (new tab, new window) keep the normal link behaviour.
        if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) {
          return;
        }
        event.preventDefault();
        openPhoto(index);
      });
    });

    closeBtn.addEventListener('click', closePhoto);
    prevBtn.addEventListener('click', function () { showPhoto(current - 1); });
    nextBtn.addEventListener('click', function () { showPhoto(current + 1); });

    // A click on the dark area around the photo closes the viewer.
    dialog.addEventListener('click', function (event) {
      if (event.target === dialog || event.target === stageEl || event.target === figureEl) {
        closePhoto();
      }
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
        if (event.shiftKey && document.activeElement === closeBtn) {
          event.preventDefault();
          nextBtn.focus();
        } else if (!event.shiftKey && document.activeElement === nextBtn) {
          event.preventDefault();
          closeBtn.focus();
        }
      }
    });

    // Escape closes natively; closing always returns focus to the thumbnail that opened it.
    dialog.addEventListener('close', function () {
      root.classList.remove('lb-open');
      if (opener) {
        opener.focus();
      }
    });

    // Optional swipe left or right on the photo. Buttons and keys work without it.
    var swipeX = null;
    var swipeY = null;
    stageEl.addEventListener('touchstart', function (event) {
      if (event.touches.length !== 1) {
        swipeX = null;
        return;
      }
      swipeX = event.touches[0].clientX;
      swipeY = event.touches[0].clientY;
    }, { passive: true });
    stageEl.addEventListener('touchend', function (event) {
      if (swipeX === null || !event.changedTouches.length) {
        return;
      }
      var dx = event.changedTouches[0].clientX - swipeX;
      var dy = event.changedTouches[0].clientY - swipeY;
      swipeX = null;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) {
        showPhoto(current + (dx < 0 ? 1 : -1));
      }
    }, { passive: true });
  }

})();
