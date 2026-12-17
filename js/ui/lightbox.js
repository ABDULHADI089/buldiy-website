// ui/lightbox.js - v4.3.0 - 2026-12-18
// Photo viewer (ported from v3, now with several galleries per page: Home reel 8, Photo & Video 15).
// Each [data-gallery] container lists its photo links (a.lb). Native <dialog>: Esc closes, focus returns.
const $ = (s, c = document) => c.querySelector(s);
const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));

export function initLightbox() {
  const dialog = $('dialog.lightbox');
  if (!dialog || typeof dialog.showModal !== 'function') return;
  const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  const countEl = $('.lightbox__count', dialog);
  const imgEl = $('.lightbox__img', dialog);
  const figureEl = $('.lightbox__figure', dialog);
  const stageEl = $('.lightbox__stage', dialog);
  const closeBtn = $('.lightbox__close', dialog);
  const prevBtn = $('.lightbox__prev', dialog);
  const nextBtn = $('.lightbox__next', dialog);
  let links = [];
  let index = 0;
  let opener = null;

  function preload(i) { links[(i + links.length) % links.length] && (new Image().src = links[(i + links.length) % links.length].getAttribute('href')); }
  function showPhoto(i) {
    index = (i + links.length) % links.length;
    const link = links[index];
    const thumb = link.querySelector('img');
    imgEl.setAttribute('src', link.getAttribute('href'));
    imgEl.alt = thumb ? thumb.getAttribute('alt') || '' : '';
    countEl.textContent = (index + 1) + ' / ' + links.length;
    imgEl.classList.remove('is-swap');
    if (!reduce()) { void imgEl.offsetWidth; imgEl.classList.add('is-swap'); }
    preload(index + 1);
    preload(index - 1);
  }
  function openPhoto(list, i) {
    links = list;
    opener = list[i];
    showPhoto(i);
    if (!dialog.open) dialog.showModal();
    closeBtn.focus();
  }
  const closePhoto = () => { if (dialog.open) dialog.close(); };

  $$('[data-gallery]').forEach((gallery) => {
    const list = $$('a.lb[href]', gallery);
    list.forEach((link, i) => link.addEventListener('click', (event) => {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      openPhoto(list, i);
    }));
  });
  closeBtn.addEventListener('click', closePhoto);
  prevBtn.addEventListener('click', () => showPhoto(index - 1));
  nextBtn.addEventListener('click', () => showPhoto(index + 1));
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog || event.target === stageEl || event.target === figureEl) closePhoto();
  });
  dialog.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowLeft') { event.preventDefault(); showPhoto(index - 1); }
    else if (event.key === 'ArrowRight') { event.preventDefault(); showPhoto(index + 1); }
    else if (event.key === 'Tab') {
      if (event.shiftKey && document.activeElement === closeBtn) { event.preventDefault(); nextBtn.focus(); }
      else if (!event.shiftKey && document.activeElement === nextBtn) { event.preventDefault(); closeBtn.focus(); }
    }
  });
  dialog.addEventListener('close', () => {
    document.documentElement.classList.remove('lb-open');
    const lenis = window.b4 && window.b4.lenis;
    if (lenis) lenis.start();
    if (opener) opener.focus();
  });
  dialog.addEventListener('show', () => {});
  const origShow = dialog.showModal.bind(dialog);
  dialog.showModal = () => {
    document.documentElement.classList.add('lb-open');
    const lenis = window.b4 && window.b4.lenis;
    if (lenis) lenis.stop();
    origShow();
  };
  let swipeX = null;
  let swipeY = null;
  stageEl.addEventListener('touchstart', (event) => {
    swipeX = event.touches.length === 1 ? event.touches[0].clientX : null;
    swipeY = event.touches.length === 1 ? event.touches[0].clientY : null;
  }, { passive: true });
  stageEl.addEventListener('touchend', (event) => {
    if (swipeX === null || !event.changedTouches.length) return;
    const dx = event.changedTouches[0].clientX - swipeX;
    const dy = event.changedTouches[0].clientY - swipeY;
    swipeX = null;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) showPhoto(index + (dx < 0 ? 1 : -1));
  }, { passive: true });
}
