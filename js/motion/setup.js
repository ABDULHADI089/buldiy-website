// motion/setup.js - v4.5.0 - 2026-12-24
// Loads GSAP + ScrollTrigger (every non-static tier), then the page module (spec 8.2). v4.4: no smooth-scroll library
// (Lenis is gone): the page scrolls natively. If the page module fails, its hidden start states are reverted and every item shows.
// v4.5.0 final round 2: with the OS reduced-motion setting, every tween keeps its opacity but loses its movement
// (position, scale, rotation, skew) and runs at most 0.5 s, so content fades in without large movement.
const ROOT = new URL('../../', import.meta.url);
const MOVE = ['x', 'y', 'z', 'xPercent', 'yPercent', 'scale', 'scaleX', 'scaleY', 'rotation', 'rotate', 'rotationX', 'rotationY', 'skew', 'skewX', 'skewY'];
const TWEEN_METHODS = ['to', 'from', 'fromTo', 'set'];

function loadScript(href) {
  return new Promise((resolve, reject) => {
    const s = document.createElement('script');
    s.src = new URL(href, ROOT).href;
    s.onload = resolve;
    s.onerror = () => reject(new Error('failed to load ' + href));
    document.head.appendChild(s);
  });
}

// Plain objects are tween or set vars (the first argument is the target, so it is never touched).
const isVars = (a) => a !== null && typeof a === 'object' && Object.getPrototypeOf(a) === Object.prototype;

function softVars(vars) {
  const out = { ...vars };
  MOVE.forEach((k) => { delete out[k]; });
  if (typeof out.duration === 'number') out.duration = Math.min(out.duration, 0.5);
  return out;
}

function softArgs(args) {
  return args.map((a, i) => (i > 0 && isVars(a) ? softVars(a) : a));
}

// Reduced motion: wrap gsap.to/from/fromTo/set and the timelines' own methods so movement is removed.
function softenForReduce(gsap) {
  TWEEN_METHODS.forEach((m) => {
    const orig = gsap[m].bind(gsap);
    gsap[m] = (...args) => orig(...softArgs(args));
  });
  const origTimeline = gsap.timeline.bind(gsap);
  gsap.timeline = (...args) => {
    const tl = origTimeline(...args);
    TWEEN_METHODS.forEach((m) => {
      const orig = tl[m].bind(tl);
      tl[m] = (...targs) => orig(...softArgs(targs));
    });
    return tl;
  };
}

export async function startMotion(tier, page) {
  await loadScript('vendor/gsap/gsap.min.js');
  await loadScript('vendor/gsap/ScrollTrigger.min.js');
  const gsap = window.gsap;
  const ScrollTrigger = window.ScrollTrigger;
  gsap.registerPlugin(ScrollTrigger);
  ScrollTrigger.config({ ignoreMobileResize: true });
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) softenForReduce(gsap);
  const ctx = gsap.context(() => {});
  document.documentElement.classList.add('motion-on');   // hidden start states in CSS only apply when this is set
  try {
    if (document.fonts) document.fonts.ready.then(() => ScrollTrigger.refresh());
    if (document.readyState === 'complete') ScrollTrigger.refresh();
    else window.addEventListener('load', () => ScrollTrigger.refresh(), { once: true });
    const mod = page === 'index' ? await import('./home.js') : await import('./inner.js');
    mod.init({ gsap, ScrollTrigger, ctx, tier, page });
  } catch (err) {
    ctx.revert();                                          // undo whatever the page module already set
    document.documentElement.classList.remove('motion-on');
    throw err;
  }
  return { gsap, ScrollTrigger, ctx };
}
