/* site.js - v1.1.0 - 2026-12-17 */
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
})();
