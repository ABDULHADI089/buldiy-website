// ui/header.js - v4.1.0 - 2026-12-17
// Header: scrolled state, Services dropdown (hover on fine pointers, click, keys), mobile menu with focus loop.
const $ = (s, c = document) => c.querySelector(s);
const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));

export function initHeader() {
  const root = document.documentElement;
  const hdr = $('.hdr');
  const nav = $('#site-nav');
  const toggle = $('#nav-toggle');
  const svcItem = $('.hdr__item--svc');
  const svcBtn = $('#svc-trigger');
  const desktopMq = matchMedia('(min-width: 1024px)');
  const hoverMq = matchMedia('(hover: hover) and (pointer: fine)');
  let hoverTimer = null;
  let openedByHover = false;
  let ticking = false;

  const onScroll = () => {
    if (!hdr || ticking) return;
    ticking = true;
    requestAnimationFrame(() => { ticking = false; hdr.classList.toggle('is-scrolled', (window.scrollY || 0) > 40); });
  };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  const lock = (on) => { const l = window.b4 && window.b4.lenis; if (l) (on ? l.stop() : l.start()); };
  const svcOpen = () => !!svcItem && svcItem.classList.contains('is-open');
  const setSvc = (open) => {
    if (!svcItem) return;
    svcItem.classList.toggle('is-open', open);
    if (svcBtn) svcBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (!open) openedByHover = false;
  };
  if (svcItem && svcBtn) {
    const hoverOk = (e) => e.pointerType === 'mouse' && desktopMq.matches && hoverMq.matches;
    svcBtn.addEventListener('click', () => {
      clearTimeout(hoverTimer);
      if (openedByHover) { openedByHover = false; setSvc(true); return; }
      setSvc(!svcOpen());
    });
    svcItem.addEventListener('pointerenter', (e) => { if (hoverOk(e)) { clearTimeout(hoverTimer); openedByHover = true; setSvc(true); } });
    svcItem.addEventListener('pointerleave', (e) => { if (hoverOk(e)) { clearTimeout(hoverTimer); hoverTimer = setTimeout(() => setSvc(false), 200); } });
    svcItem.addEventListener('focusout', (e) => { if (e.relatedTarget && !svcItem.contains(e.relatedTarget)) setSvc(false); });
  }

  const menuOpen = () => !!nav && nav.classList.contains('is-open');
  const setMenu = (open) => {
    if (!toggle || !nav) return;
    nav.classList.toggle('is-open', open);
    root.classList.toggle('menu-open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    lock(open);
    if (!open) setSvc(false);
  };
  const focusables = (ctx) => $$('a[href], button:not([disabled])', ctx).filter((el) => el.offsetParent !== null);
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = !menuOpen();
      setMenu(open);
      if (open) { const first = $('.hdr__trigger', nav) || $('a', nav); if (first) first.focus(); }
    });
    nav.addEventListener('click', (e) => { if (!desktopMq.matches && e.target.closest && e.target.closest('a')) setMenu(false); });
  }
  document.addEventListener('click', (e) => {
    if (hdr && !hdr.contains(e.target)) {
      setSvc(false);
      if (!desktopMq.matches) setMenu(false);
    }
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' || e.key === 'Esc') {
      if (svcOpen()) {
        const had = svcItem.contains(document.activeElement);
        setSvc(false);
        if (had && svcBtn) svcBtn.focus();
      } else if (menuOpen()) {
        setMenu(false);
        if (toggle) toggle.focus();
      }
      return;
    }
    if (e.key === 'Tab' && menuOpen() && toggle) {
      const items = [toggle].concat(focusables(nav));
      const n = items.length;
      const i = items.indexOf(document.activeElement);
      e.preventDefault();
      items[i === -1 ? 0 : (i + (e.shiftKey ? n - 1 : 1)) % n].focus();
    }
  });
  desktopMq.addEventListener('change', (e) => { if (e.matches) { setMenu(false); setSvc(false); } });
}
