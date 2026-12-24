// fx/cursor.js - v4.5.0 - 2026-12-18
// Glow cursor (spec 8.5 C). Fine pointers only; the native cursor stays visible; the loop stops when settled.
export function initCursor(tier) {
  if (tier === 'static' || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  const el = document.createElement('div');
  el.className = 'cursor';
  el.setAttribute('aria-hidden', 'true');
  el.innerHTML = '<span class="cursor__ring"></span><span class="cursor__glow"></span>';
  document.body.appendChild(el);
  el.style.opacity = '0';   // v4.1: hidden until the first mouse move
  const ring = el.querySelector('.cursor__ring');
  const glow = el.querySelector('.cursor__glow');
  let tx = -100; let ty = -100; let rx = tx; let ry = ty; let gx = tx; let gy = ty;
  let running = false; let last = 0;
  document.documentElement.classList.add('cursor-on');
  const step = (t) => {
    const dt = Math.min((t - last) / 1000 || 0, 0.05);
    last = t;
    rx += (tx - rx) * (1 - Math.exp(-dt * 18));
    ry += (ty - ry) * (1 - Math.exp(-dt * 18));
    gx += (tx - gx) * (1 - Math.exp(-dt * 6));
    gy += (ty - gy) * (1 - Math.exp(-dt * 6));
    ring.style.transform = `translate3d(${rx.toFixed(1)}px, ${ry.toFixed(1)}px, 0)`;
    glow.style.transform = `translate3d(${gx.toFixed(1)}px, ${gy.toFixed(1)}px, 0)`;
    if (Math.abs(tx - gx) > 0.2 || Math.abs(ty - gy) > 0.2 || Math.abs(tx - rx) > 0.2) requestAnimationFrame(step);
    else running = false;
  };
  const kick = () => { if (!running) { running = true; last = performance.now(); requestAnimationFrame(step); } };
  window.addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse') return;
    tx = e.clientX; ty = e.clientY;
    el.style.opacity = '1';
    kick();
  }, { passive: true });
  document.addEventListener('pointerout', (e) => { if (!e.relatedTarget) el.style.opacity = '0'; });
  document.addEventListener('pointerover', (e) => {
    const t = e.target.closest ? e.target : null;
    if (!t) return;
    const view = t.closest('[data-cursor="view"]');
    const link = t.closest('a, button, [data-cursor]');
    el.classList.toggle('is-view', !!view);
    el.classList.toggle('is-link', !view && !!link);
  });
  document.addEventListener('pointerdown', () => el.classList.add('is-down'));
  document.addEventListener('pointerup', () => el.classList.remove('is-down'));
}
