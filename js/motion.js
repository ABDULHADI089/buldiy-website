// motion.js - v5.0.0 - 2026-12-24
// v5 motion (spec section 5): scroll reveals once (IntersectionObserver), loops that run only while their block is on
// screen, the self-restarting Buldiy AI window, the slogan cycle on Home, and the story ribbon (scroll-linked).
// No GSAP, no WebGL, no per-frame work off screen. Sets window.b5 once the observers are attached (the head script
// lifts the hidden states after 4 s if this module never runs). Calm (the visitor's own setting) keeps reveals as 400 ms fades.
const calm = () => document.documentElement.classList.contains('calm');
const LOOP_SEL = '[data-loop], .hero, .cta, .story__row, .ai-home, .wave';

function stagger(root) {
  root.querySelectorAll('[data-r="words"]').forEach((el) => {
    el.querySelectorAll('.w').forEach((w, i) => w.style.setProperty('--i', String(i)));
  });
  root.querySelectorAll('[data-r]').forEach((el) => {
    const siblings = el.parentElement ? Array.from(el.parentElement.children).filter((c) => c.hasAttribute('data-r')) : [];
    el.style.setProperty('--s', String(Math.min(siblings.indexOf(el), 6)));
  });
}

// Every reveal target is observed directly: an element hidden by its own clip-path (data-r="photo") still reports
// intersecting. A timed fallback shows anything already in the first view after 1.8 s, so the hero cannot stay hidden
// if the observers stall (a hidden or throttled tab).
function reveals() {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      e.target.classList.add('is-in');
      io.unobserve(e.target);
    });
  }, { rootMargin: '0px 0px -12% 0px' });
  document.querySelectorAll('[data-r], .wave, .finder').forEach((el) => io.observe(el));
  setTimeout(() => {
    document.querySelectorAll('[data-r]').forEach((el) => {
      if (!el.classList.contains('is-in') && el.getBoundingClientRect().top < innerHeight) el.classList.add('is-in');
    });
  }, 1800);
}

function loops() {
  if (calm()) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { e.target.classList.toggle('is-live', e.isIntersecting); });
  }, { threshold: 0 });
  document.querySelectorAll(LOOP_SEL).forEach((el) => io.observe(el));
}

// Buldiy AI window: restarts its 11 s loop while on screen (the class toggle restarts the CSS animations).
function aiWindows() {
  if (calm()) return;
  document.querySelectorAll('.aiwin[data-restart]').forEach((win) => {
    const period = Number(win.dataset.restart) || 11000;
    let timer = 0;
    const play = () => { win.classList.remove('is-play'); void win.offsetWidth; win.classList.add('is-play'); };
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting && !timer) { play(); timer = setInterval(() => { if (!document.hidden) play(); }, period); }
        if (!e.isIntersecting && timer) { clearInterval(timer); timer = 0; win.classList.remove('is-play'); }
      });
    }, { threshold: 0.3 });
    io.observe(win);
  });
}

// Home slogans: one line at a time, every 2.8 s, only while on screen.
function slogans() {
  if (calm()) return;
  document.querySelectorAll('[data-slogans]').forEach((box) => {
    const items = Array.from(box.querySelectorAll('.slogan'));
    if (items.length < 2) return;
    let i = 0, timer = 0;
    const show = (n) => items.forEach((el, k) => el.classList.toggle('is-on', k === n));
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting && !timer) timer = setInterval(() => { if (!document.hidden) { i = (i + 1) % items.length; show(i); } }, 2800);
        if (!e.isIntersecting && timer) { clearInterval(timer); timer = 0; }
      });
    }, { threshold: 0.3 });
    io.observe(box);
  });
}

// Story ribbon (desktop): --p goes from 0 to 1 while the story rows pass the line at 70 % of the viewport.
function ribbon() {
  const rows = document.querySelector('.story__rows');
  if (!rows || calm()) return;
  let queued = false;
  const update = () => {
    queued = false;
    const r = rows.getBoundingClientRect();
    const line = innerHeight * 0.7;
    const p = Math.min(1, Math.max(0, (line - r.top) / Math.max(1, r.height)));
    rows.style.setProperty('--p', p.toFixed(3));
  };
  const onScroll = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  update();
}

export function initMotion() {
  stagger(document);
  reveals();
  loops();
  aiWindows();
  slogans();
  ribbon();
  window.b5 = true;
}
