// wall.js - v5.0.0 - 2026-12-24
// The photo wave on photo-video.html (spec section 8). Two rows of whole photos drift in opposite directions at about
// 30 px a second (Web Animations API: compositor only, no WebGL, no per-frame script). Hover slows a row to 30 %, a drag
// or swipe moves it (a drag starts after 6 px, so a plain click still opens the viewer), keyboard focus (focus-visible
// only) moves the row so the focused photo sits in the middle, and a row pauses off screen, in a hidden tab and while
// the viewer is open. Each row is copied once: the copy is aria-hidden, has no lightbox class and no tab stops.
// Calm (and no JS) keep the same rows as ordinary sideways-scrolling strips.
const PX_PER_S = 30;
const DRAG_PX = 6;

function keyframes(reversed) {
  return reversed
    ? [{ transform: 'translateX(-50%)' }, { transform: 'translateX(0)' }]
    : [{ transform: 'translateX(0)' }, { transform: 'translateX(-50%)' }];
}

function makeAnim(st) {
  return st.track.animate(keyframes(st.reversed), { duration: st.D, iterations: Infinity });
}

function rowState(row, k) {
  const track = row.querySelector('.wave__track');
  const set = row.querySelector('.wave__set');
  const originals = Array.from(set.querySelectorAll('a'));
  const copy = set.cloneNode(true);
  copy.setAttribute('aria-hidden', 'true');
  copy.querySelectorAll('a').forEach((a) => { a.setAttribute('tabindex', '-1'); a.classList.remove('lb'); a.removeAttribute('href'); });
  track.appendChild(copy);
  const copies = Array.from(copy.querySelectorAll('a'));
  copies.forEach((a, i) => a.addEventListener('click', (e) => { e.preventDefault(); originals[i].click(); }));
  row.style.touchAction = 'pan-y';
  const reversed = k === 1;
  const st = { row, track, set, originals, reversed, anim: null, S: 0, D: 1, visible: true, hover: false, drag: false, focus: false, moved: 0, x: null };
  st.S = set.getBoundingClientRect().width || 1;
  st.D = (st.S / PX_PER_S) * 1000;
  st.anim = makeAnim(st);
  return st;
}

function sync(st) {
  if (!st.anim) return;
  const viewerOpen = document.documentElement.classList.contains('lb-open');
  const run = st.visible && !document.hidden && !viewerOpen && !st.drag && !st.focus;
  st.anim.updatePlaybackRate(st.hover ? 0.3 : 1);
  if (run) { if (st.anim.playState !== 'running') st.anim.play(); } else if (st.anim.playState === 'running') st.anim.pause();
}

function resize(st) {
  const S = st.set.getBoundingClientRect().width || st.S;
  const old = st.D;
  const D = (S / PX_PER_S) * 1000;
  if (st.focus) { st.S = S; st.D = D; return; }   // the focus position is recomputed on blur
  const t = st.anim.currentTime || 0;
  st.anim.effect.updateTiming({ duration: D });
  st.anim.currentTime = old ? (t / old) * D : 0;
  st.S = S; st.D = D;
}

// Track position (px, negative = moved left) that puts the given original in the middle of the row.
function centreX(st, i) {
  const item = st.set.children[i];
  const rowW = st.row.getBoundingClientRect().width;
  const itemLeft = item.getBoundingClientRect().left - st.set.getBoundingClientRect().left;
  const w = item.getBoundingClientRect().width;
  let x = itemLeft + w / 2 - rowW / 2;   // track x of the left edge of the visible part
  if (x < 0) x += st.S;                  // the copy set holds the same photo one set further on
  return x;
}

// Animation time that puts the track at the given x (the same position the drift would reach).
function timeForX(st, x) {
  const frac = st.reversed ? (st.S - x) / st.S : x / st.S;
  return wrap(frac * st.D, st.D);
}

function wrap(t, D) { return ((t % D) + D) % D; }

function focusOn(st, i) {
  const x = centreX(st, i);
  st.focus = true;
  st.x = x;
  st.anim.cancel();
  st.track.style.transform = `translateX(${-x}px)`;
}

function focusOff(st) {
  if (!st.focus) return;
  st.focus = false;
  const t = st.x === null ? 0 : timeForX(st, st.x);
  st.track.style.transform = '';
  st.anim = makeAnim(st);
  st.anim.currentTime = t;
  st.x = null;
  sync(st);
}

function bindRow(st) {
  const { row } = st;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (fine) {
    row.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') { st.hover = true; sync(st); } });
    row.addEventListener('pointerleave', () => { st.hover = false; sync(st); });
  }
  let x0 = 0, last = 0, pid = null;
  row.addEventListener('pointerdown', (e) => {
    if (!e.isPrimary || e.button !== 0) return;
    pid = e.pointerId; x0 = last = e.clientX; st.moved = 0;
  });
  row.addEventListener('pointermove', (e) => {
    if (pid === null || e.pointerId !== pid) return;
    const dx = e.clientX - last; last = e.clientX;
    st.moved += Math.abs(dx);
    if (!st.drag) {
      if (Math.abs(e.clientX - x0) <= DRAG_PX) return;
      st.drag = true;
      try { row.setPointerCapture(pid); } catch (_) { /* capture is optional */ }
      sync(st);
    }
    const pxPerMs = st.S / st.D;
    const sign = st.reversed ? -1 : 1;
    st.anim.currentTime = wrap(st.anim.currentTime - (sign * dx) / pxPerMs, st.D);
  });
  const end = (e) => {
    if (pid === null || (e && e.pointerId !== pid)) return;
    pid = null;
    if (!st.drag) return;
    st.drag = false;
    try { row.releasePointerCapture(e.pointerId); } catch (_) { /* not captured */ }
    sync(st);
  };
  row.addEventListener('pointerup', end);
  row.addEventListener('pointercancel', end);
  // A photo dragged with the mouse must not turn into the browser's own image drag.
  row.addEventListener('dragstart', (e) => e.preventDefault());
  // After a real drag the click that ends it is not a visit. Keyboard clicks (detail 0) always go through.
  row.addEventListener('click', (e) => { if (e.detail !== 0 && st.moved > DRAG_PX) { e.preventDefault(); e.stopPropagation(); } }, true);
  st.originals.forEach((a, i) => {
    a.addEventListener('focus', () => { if (a.matches(':focus-visible')) focusOn(st, i); });
    a.addEventListener('blur', () => focusOff(st));
  });
}

export function initWall() {
  const walls = Array.from(document.querySelectorAll('[data-wall]'));
  if (!walls.length) return;
  const reduce = document.documentElement.classList.contains('calm');
  walls.forEach((wall) => {
    if (reduce) return;   // calm: plain strips (CSS)
    const rows = Array.from(wall.querySelectorAll('.wave__row'));
    const states = rows.map((row, k) => rowState(row, k));
    states.forEach((st) => bindRow(st));
    // Off screen rows pause; near rows get eager images.
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        const st = states.find((s) => s.row === e.target);
        if (!st) return;
        st.visible = e.isIntersecting;
        sync(st);
      });
    }, { threshold: 0 });
    states.forEach((st) => io.observe(st.row));
    const near = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting)) {
        wall.querySelectorAll('img[loading="lazy"]').forEach((img) => { img.loading = 'eager'; });
        near.disconnect();
      }
    }, { rootMargin: '600px 0px' });
    near.observe(wall);
    addEventListener('resize', () => states.forEach(resize));
    document.addEventListener('visibilitychange', () => states.forEach(sync));
    new MutationObserver(() => states.forEach(sync)).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
  });
}
