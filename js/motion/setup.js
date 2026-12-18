// motion/setup.js - v4.4.0 - 2026-12-18
// Loads GSAP + ScrollTrigger (every non-static tier), then the page module (spec 8.2). v4.4: no smooth-scroll library
// (Lenis is gone): the page scrolls natively. If the page module fails, its hidden start states are reverted and every item shows.
const ROOT = new URL('../../', import.meta.url);

function loadScript(href) {
  return new Promise((resolve, reject) => {
    const s = document.createElement('script');
    s.src = new URL(href, ROOT).href;
    s.onload = resolve;
    s.onerror = () => reject(new Error('failed to load ' + href));
    document.head.appendChild(s);
  });
}

export async function startMotion(tier, page) {
  await loadScript('vendor/gsap/gsap.min.js');
  await loadScript('vendor/gsap/ScrollTrigger.min.js');
  const gsap = window.gsap;
  const ScrollTrigger = window.ScrollTrigger;
  gsap.registerPlugin(ScrollTrigger);
  ScrollTrigger.config({ ignoreMobileResize: true });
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
