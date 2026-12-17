// motion/setup.js - v4.1.0 - 2026-12-17
// Loads GSAP + ScrollTrigger (every non-static tier) and Lenis (full tier), then the page module (spec 8.2).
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
  document.documentElement.classList.add('motion-on');   // hidden start states in CSS only apply when this is set
  let lenis = null;
  if (tier === 'full') {
    const css = document.createElement('link');
    css.rel = 'stylesheet';
    css.href = new URL('vendor/lenis/lenis.css', ROOT).href;
    document.head.appendChild(css);
    await loadScript('vendor/lenis/lenis.min.js');
    lenis = new window.Lenis({ lerp: 0.1, smoothWheel: true, syncTouch: false, anchors: true });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add((t) => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
    window.b4.lenis = lenis;
  }
  const ctx = gsap.context(() => {});
  if (document.fonts) document.fonts.ready.then(() => ScrollTrigger.refresh());
  if (document.readyState === 'complete') ScrollTrigger.refresh();
  else window.addEventListener('load', () => ScrollTrigger.refresh(), { once: true });
  const mod = page === 'index' ? await import('./home.js') : await import('./inner.js');
  mod.init({ gsap, ScrollTrigger, ctx, tier, page });
  return { gsap, ScrollTrigger, ctx, lenis };
}
