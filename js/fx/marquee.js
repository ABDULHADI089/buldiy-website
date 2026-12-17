// fx/marquee.js - v4.3.0 - 2026-12-18
// Two marquee rows (spec 8.5 Q). Full: speed and skew follow scroll velocity. Lite/flat: constant speed.
// Static: one row, no movement. The frame loop stops when the marquee is off screen or the tab is hidden,
// and starts again when either comes back.
export function initMarquee(tier) {
  const rows = Array.from(document.querySelectorAll('.marquee__row'));
  if (!rows.length || tier === 'static') return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const base = tier === 'full' ? 60 : 40;
  const state = rows.map((row) => ({ row, x: 0, dir: Number(row.dataset.marquee) || 1, half: 1 }));
  const measure = () => state.forEach((s) => { s.half = Math.max(1, s.row.scrollWidth / 2); });
  measure();
  window.addEventListener('resize', measure, { passive: true });
  if (document.fonts) document.fonts.ready.then(measure);
  let visible = true;
  let raf = 0;
  let lastT = 0;
  let lastY = window.scrollY;
  let vel = 0;
  let skew = 0;
  const live = () => visible && document.visibilityState === 'visible';
  const frame = (t) => {
    raf = 0;
    if (!live()) return;
    const dt = Math.max(0, Math.min((t - lastT) / 1000, 0.05));
    lastT = t;
    const dy = window.scrollY - lastY;
    lastY = window.scrollY;
    const v = dt > 0 ? dy / dt : 0;
    vel += (v - vel) * 0.1;
    const boost = tier === 'full' ? 1 + Math.min(Math.abs(vel) / 1000, 3) : 1;
    const targetSkew = tier === 'full' ? Math.max(-8, Math.min(8, vel / 300)) : 0;
    skew += (targetSkew - skew) * 0.1;
    state.forEach((s) => {
      s.x = (s.x - s.dir * base * boost * dt) % s.half;
      s.row.style.transform = `translate3d(${s.x.toFixed(2)}px, 0, 0) skewX(${skew.toFixed(2)}deg)`;
    });
    raf = requestAnimationFrame(frame);
  };
  const kick = () => {
    if (raf || !live()) return;
    lastT = performance.now();
    lastY = window.scrollY;
    raf = requestAnimationFrame(frame);
  };
  const io = new IntersectionObserver((es) => { visible = es[0].isIntersecting; if (visible) kick(); });
  io.observe(rows[0].parentNode);
  document.addEventListener('visibilitychange', kick);
  kick();
}
