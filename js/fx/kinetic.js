// fx/kinetic.js - v4.4.0 - 2026-12-18
// Hero characters lean and grow toward the pointer (spec 8.5 K). Full tier, and flat tier with a fine pointer.
// Transforms only; the load animation is CSS (fill-mode backwards so the hover transform can take over).
export function initKinetic(tier) {
  const h1 = document.querySelector('.hero__title, .page-title');
  if (!h1) return;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (!(tier === 'full' || (tier === 'flat' && fine))) return;
  const hero = h1.closest('.hero') || h1;
  const chars = Array.from(h1.querySelectorAll('.kc__c'));
  if (!chars.length) return;
  let rel = [];
  const measure = () => {
    const r = h1.getBoundingClientRect();
    rel = chars.map((c) => { const b = c.getBoundingClientRect(); return [b.left - r.left + b.width / 2, b.top - r.top + b.height / 2]; });
  };
  measure();
  if (document.fonts) document.fonts.ready.then(measure);
  window.addEventListener('resize', measure, { passive: true });
  let px = 0; let py = 0; let pending = false; let on = false;
  const frame = () => {
    pending = false;
    const r = h1.getBoundingClientRect();
    chars.forEach((c, i) => {
      const dx = r.left + rel[i][0] - px;
      const dy = r.top + rel[i][1] - py;
      const s = Math.max(0, 1 - Math.hypot(dx, dy) / 180);
      c.style.setProperty('--k', s.toFixed(3));
    });
  };
  hero.addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse' && e.pointerType !== 'pen') return;
    px = e.clientX; py = e.clientY; on = true;
    if (!pending) { pending = true; requestAnimationFrame(frame); }
  }, { passive: true });
  hero.addEventListener('pointerleave', () => {
    if (!on) return;
    on = false;
    chars.forEach((c) => c.style.setProperty('--k', '0'));
  });
}
