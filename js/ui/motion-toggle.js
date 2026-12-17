// ui/motion-toggle.js - v4.3.0 - 2026-12-18
// Pause motion / Play motion (spec 8.6). The label says what the button does now; the icon follows data-paused.
// No aria-pressed: a changing label is the state. Pausing stores the choice and reloads at the same scroll
// fraction as a static page; Play removes the choice and reloads.
export function initMotionToggle(tier) {
  const btn = document.getElementById('motion-toggle');
  if (!btn) return;
  let paused = false;
  try { paused = localStorage.getItem('b4-motion') === 'off'; } catch (e) { paused = false; }
  btn.dataset.paused = paused ? 'true' : 'false';
  btn.setAttribute('aria-label', paused ? 'Play motion' : 'Pause motion');
  const restore = sessionStorage.getItem('b4-scroll');
  if (restore !== null) {
    sessionStorage.removeItem('b4-scroll');
    const frac = parseFloat(restore) || 0;
    requestAnimationFrame(() => window.scrollTo(0, frac * (document.documentElement.scrollHeight - innerHeight)));
  }
  btn.addEventListener('click', () => {
    const fraction = window.scrollY / Math.max(1, document.documentElement.scrollHeight - innerHeight);
    sessionStorage.setItem('b4-scroll', String(fraction));
    try {
      if (paused) localStorage.removeItem('b4-motion');
      else localStorage.setItem('b4-motion', 'off');
    } catch (e) { /* storage blocked: reload only */ }
    location.reload();
  });
  void tier;
}
