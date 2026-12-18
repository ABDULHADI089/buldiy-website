// fx/tilt.js - v4.4.0 - 2026-12-18
// Tilt cards (spec 8.5 T): perspective tilt up to 8 degrees and a glare that follows the pointer. Fine pointers only.
// Services cards (.svc__card) carry their own 3D on full, so they do not tilt. No tilt while a deal is focused or dragged.
export function initTilt(tier) {
  if (tier === 'static' || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  document.querySelectorAll('[data-tilt]').forEach((el) => {
    const glare = el.querySelector('.tilt__glare');
    el.style.transformStyle = 'preserve-3d';
    el.addEventListener('pointermove', (e) => {
      if (el.querySelector('.deal:focus, .deal.is-dragging')) { el.style.transform = ''; return; }   // v4.1: no tilt while a deal is focused or dragged
      const r = el.getBoundingClientRect();
      const px = (e.clientX - r.left) / r.width;
      const py = (e.clientY - r.top) / r.height;
      const rx = (0.5 - py) * 16;
      const ry = (px - 0.5) * 16;
      el.style.transition = 'transform 120ms linear';
      el.style.transform = `perspective(900px) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg)`;
      if (glare) {
        glare.style.background = `radial-gradient(circle at ${(px * 100).toFixed(1)}% ${(py * 100).toFixed(1)}%, rgba(255,255,255,.18), transparent 50%)`;
        glare.style.opacity = '1';
      }
    });
    el.addEventListener('pointerleave', () => {
      el.style.transition = 'transform 500ms cubic-bezier(0.16, 1, 0.3, 1)';
      el.style.transform = '';
      if (glare) glare.style.opacity = '0';
    });
  });
}
