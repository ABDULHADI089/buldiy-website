// fx/magnetic.js - v4.1.0 - 2026-12-17
// Magnetic buttons (spec 8.5 M): fine pointers only, not in static. Keyboard focus never moves the element.
export function initMagnetic(tier) {
  if (tier === 'static' || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
  document.querySelectorAll('[data-magnetic]').forEach((el) => {
    const label = el.querySelector('.btn__label');
    el.style.transition = 'transform 500ms cubic-bezier(0.34, 1.56, 0.64, 1)';
    el.addEventListener('pointermove', (e) => {
      const r = el.getBoundingClientRect();
      const cx = r.left + r.width / 2;
      const cy = r.top + r.height / 2;
      const dx = e.clientX - cx;
      const dy = e.clientY - cy;
      if (Math.abs(dx) > r.width / 2 + 40 || Math.abs(dy) > r.height / 2 + 40) return;
      const tx = clamp(dx * 0.25, -12, 12);
      const ty = clamp(dy * 0.35, -12, 12);
      el.style.transition = 'transform 120ms linear';
      el.style.transform = `translate3d(${tx.toFixed(2)}px, ${ty.toFixed(2)}px, 0)`;
      if (label) label.style.transform = `translate3d(${(dx * 0.1).toFixed(2)}px, ${(dy * 0.1).toFixed(2)}px, 0)`;
    });
    el.addEventListener('pointerleave', () => {
      el.style.transition = 'transform 500ms cubic-bezier(0.34, 1.56, 0.64, 1)';
      el.style.transform = '';
      if (label) label.style.transform = '';
    });
  });
}
