// gallery/wall3d.js - v4.5.0 - 2026-12-24
// The 3D photo wall on photo-video.html. Ported from the Buldiy gallery demo 1 (v1.1.0) with these changes:
// no scroll lock (the page always scrolls past the wall), the tiny built-in previews show at once (no 6 s wait),
// the site's Pause motion switch stops it, the lite tier runs at 30 frames a second with no mouse tilt,
// and reduced motion or the flat tier get a plain grid. Loaded by main.js only when the wall is near the viewport.

const TAU = Math.PI * 2;
const RAD = 180 / Math.PI;
const DRIFT = 0.085;                 // radians per second
const LITE_FRAME_MS = 1000 / 30;     // lite tier: at most 30 frames a second

function sitePaused() {
  try { return localStorage.getItem('b4-motion') === 'off'; } catch (e) { return false; }
}

// Plain grid: every photo loads lazily once the wall is near. Used for reduced motion and the flat tier.
function plain(root) {
  root.querySelectorAll('img[data-src]').forEach((img) => {
    img.loading = 'lazy';
    img.src = img.getAttribute('data-src');
  });
}

export function initWall(root, tier) {
  if (!root || root.dataset.bg3dReady) return;
  const reducedMq = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (reducedMq.matches || tier === 'flat' || !window.HTMLDialogElement || !Element.prototype.animate || !window.PointerEvent) {
    plain(root);
    return;
  }
  root.dataset.bg3dReady = 'true';
  root.classList.add('is-3d');
  start(root, tier);
}

function start(root, tier) {
  const quiet = sitePaused();          // Pause motion (site switch): no spin, no entrance, instant turns
  const lite = tier !== 'full';        // lite and static: fewer frames, no mouse tilt
  const fineQuery = window.matchMedia('(hover: hover) and (pointer: fine)');

  const stage = root.querySelector('[data-bg3d-stage]');
  const wheel = root.querySelector('[data-bg3d-wheel]');
  const ringEls = root.querySelectorAll('.bg3d__ring');
  const pauseBtn = root.querySelector('.bg3d__pause');
  const view = root.querySelector('.bg3d__view');
  const shade = view.querySelector('.bg3d__shade');
  const big = view.querySelector('.bg3d__big');
  const count = view.querySelector('.bg3d__count');
  const closeBtn = view.querySelector('.bg3d__close');
  const prevBtn = view.querySelector('.bg3d__prev');
  const nextBtn = view.querySelector('.bg3d__next');
  const buttons = [closeBtn, prevBtn, nextBtn];

  const cards = [];
  const rings = [
    { el: ringEls[0], dir: 1, cards: [] },
    { el: ringEls[1], dir: -0.8, cards: [] }
  ];
  rings.forEach((ring, r) => {
    ring.el.querySelectorAll('.bg3d__card').forEach((el) => {
      const img = el.querySelector('img');
      const dim = document.createElement('span');
      dim.className = 'bg3d__dim';
      el.appendChild(dim);
      el.setAttribute('draggable', 'false');
      const card = {
        el, img, dim, ring: r, i: cards.length,
        ratio: +el.getAttribute('data-w') / +el.getAttribute('data-h'),
        a: 0, d: -1, away: null,
        src: img.getAttribute('data-src'), load: null, tries: 0
      };
      cards.push(card);
      ring.cards.push(card);
    });
  });

  /* ---------- state ---------- */
  let radius = 400;
  let baseTilt = -7;
  let user = 0, drift = 0, vel = 0, goal = null;
  let tiltX = baseTilt, tiltZ = 0, aimX = baseTilt, aimZ = 0;
  let auto = 0;                        // eases auto spin in and out
  let paused = quiet, visible = true, holding = false, dragging = false, hovering = false, keyFocus = false;
  let raf = 0, last = 0;
  let openIndex = -1, closing = false, entered = false;

  pauseBtn.dataset.paused = String(paused);
  pauseBtn.setAttribute('aria-label', paused ? 'Start spinning' : 'Pause spinning');
  if (quiet) pauseBtn.hidden = true;   // site Pause motion is on: nothing spins, so there is nothing to toggle

  /* ---------- geometry (runs only when the stage size changes) ---------- */
  let sizeW = 0, sizeH = 0;
  function layout() {
    const W = stage.clientWidth, Hs = stage.clientHeight;
    if (!W || !Hs || (W === sizeW && Hs === sizeH)) return;
    sizeW = W; sizeH = Hs;
    const phone = W < 700;
    const H = Math.round(Math.min(Hs * 0.43, W * (phone ? 0.45 : 0.31), 360));
    const gap = Math.round(H * (phone ? 0.055 : 0.07));
    const lengths = rings.map((ring) => ring.cards.reduce((sum, c) => sum + Math.round(H * c.ratio) + gap, 0));
    const around = Math.max(lengths[0], lengths[1]);
    radius = around / TAU;
    rings.forEach((ring, r) => {
      const extra = (around - lengths[r]) / ring.cards.length;
      let pos = 0, first = 0;
      ring.cards.forEach((c, i) => {
        const w = Math.round(H * c.ratio);
        const centre = pos + (w + gap + extra) / 2;
        if (i === 0) first = centre;
        c.a = (centre - first) / around * TAU + (r ? TAU / 26 : 0);
        pos += w + gap + extra;
        const s = c.el.style;
        s.width = w + 'px';
        s.height = H + 'px';
        s.marginLeft = -w / 2 + 'px';
        s.marginTop = -H / 2 + 'px';
        s.borderRadius = Math.max(7, Math.round(H * 0.04)) + 'px';
        s.transform = cardTransform(c);
        c.d = -1;
      });
      ring.y = (r ? 1 : -1) * (H + gap) / 2;
    });
    baseTilt = phone ? -5 : -7;
    aimX = tiltX = baseTilt;
    const depth = Math.round(Math.max(900, radius * (phone ? 3.6 : 3.3)));
    stage.style.perspective = depth + 'px';
    centre(H + gap / 2, depth, Hs);
    render();
  }
  /* the tilted wall sits low and uneven on screen: measure it and centre it */
  function centre(half, depth, stageHeight) {
    const t = baseTilt / RAD;
    let top = 0, bottom = 0;
    [-half, half].forEach((y) => {
      [-radius, radius].forEach((z) => {
        const yy = y * Math.cos(t) - z * Math.sin(t);
        const zz = y * Math.sin(t) + z * Math.cos(t) - radius;
        const screen = yy * depth / (depth - zz);
        top = Math.min(top, screen);
        bottom = Math.max(bottom, screen);
      });
    });
    const mid = Math.round(stageHeight / 2 - (top + bottom) / 2 - 6);
    wheel.style.top = mid + 'px';
    stage.style.perspectiveOrigin = '50% ' + mid + 'px';
  }
  function cardTransform(c) {
    return 'rotateY(' + (c.a * RAD).toFixed(3) + 'deg) translateZ(' + radius.toFixed(1) + 'px)';
  }

  function ringAngle(r) { return user + rings[r].dir * drift; }

  function render() {
    wheel.style.transform = 'translateZ(' + (-radius).toFixed(1) + 'px) rotateX(' + tiltX.toFixed(2) + 'deg) rotateZ(' + tiltZ.toFixed(2) + 'deg)';
    rings.forEach((ring, r) => {
      const angle = ringAngle(r);
      ring.el.style.transform = 'translateY(' + ring.y + 'px) rotateY(' + (angle * RAD).toFixed(3) + 'deg)';
      ring.cards.forEach((c) => {
        const facing = Math.cos(angle + c.a);
        let d = facing >= 0 ? (1 - facing) * 0.55 : 0.55 - facing * 0.27;
        d = Math.round(d * 50) / 50;
        if (d !== c.d) { c.d = d; c.dim.style.opacity = d; }
        const away = facing < 0.3;
        if (away !== c.away) { c.away = away; c.el.classList.toggle('is-away', away); }
      });
    });
  }

  /* ---------- photo loading: front first, then in the order the spin brings them ---------- */
  let loading = 0;

  function facingAngle(c) {
    let angle = (ringAngle(c.ring) + c.a) % TAU;
    if (angle > Math.PI) angle -= TAU;
    if (angle < -Math.PI) angle += TAU;
    return angle;
  }
  /* smaller number = needed sooner */
  function urgency(c) {
    const angle = facingAngle(c);
    if (Math.cos(angle) > 0) return Math.abs(angle);
    const toEdge = rings[c.ring].dir > 0 ? -Math.PI / 2 - angle : angle - Math.PI / 2;
    return Math.PI + ((toEdge % TAU) + TAU) % TAU;
  }
  function loadCard(c, urgent) {
    if (c.load) return c.load;
    loading++;
    c.load = new Promise((done) => {
      const img = c.img;
      function ready() {
        img.onload = img.onerror = null;
        const finished = () => { loading--; done(); pump(); };
        if (img.decode) img.decode().then(finished, finished); else finished();
      }
      function failed() {
        if (c.tries++ < 2) { setTimeout(() => { img.src = c.src + '?retry=' + c.tries; }, 900); return; }
        img.onload = img.onerror = null;
        loading--; done(); pump();
      }
      img.onload = ready;
      img.onerror = failed;
      img.decoding = 'sync';
      if (urgent) img.setAttribute('fetchpriority', 'high');
      img.src = c.src;
    });
    return c.load;
  }
  function pump() {
    if (!entered) return;
    while (loading < 4) {
      let next = null, best = Infinity;
      cards.forEach((c) => {
        if (c.load) return;
        const u = urgency(c);
        if (u < best) { best = u; next = c; }
      });
      if (!next) return;
      loadCard(next, false);
    }
  }
  /* every photo on the near side of the wall, all at once */
  function loadFront() {
    return cards.filter((c) => Math.cos(facingAngle(c)) > 0.15)
      .sort((a, b) => urgency(a) - urgency(b))
      .map((c) => loadCard(c, true));
  }

  /* ---------- one frame loop ---------- */
  function canRun() { return visible && !document.hidden && openIndex < 0; }
  function kick() {
    if (!raf && canRun()) { last = 0; raf = requestAnimationFrame(tick); }
  }
  function halt() {
    if (raf) cancelAnimationFrame(raf);
    raf = 0;
  }
  function tick(now) {
    raf = 0;
    if (!canRun()) return;
    if (lite && last && now - last < LITE_FRAME_MS - 2) {   // lite: skip the frames that come too soon
      raf = requestAnimationFrame(tick);
      return;
    }
    const dt = last ? Math.min((now - last) / 1000, 0.05) : 1 / 60;
    last = now;
    const spinning = entered && !quiet && !paused && !holding && !keyFocus;
    const want = spinning ? (hovering ? 0.3 : 1) : 0;
    auto += (want - auto) * Math.min(1, dt * (spinning ? 2.2 : 9));
    if (Math.abs(want - auto) < 0.004) auto = want;
    drift += DRIFT * auto * dt;

    if (goal !== null) {
      user += (goal - user) * Math.min(1, dt * 8);
      if (Math.abs(goal - user) < 0.002) { user = goal; goal = null; }
    } else if (!holding && vel) {
      user += vel * dt;
      vel *= Math.exp(-dt / 0.7);
      if (Math.abs(vel) < 0.015) vel = 0;
    }
    tiltX += (aimX - tiltX) * Math.min(1, dt * 4);
    tiltZ += (aimZ - tiltZ) * Math.min(1, dt * 4);
    const tilting = Math.abs(aimX - tiltX) > 0.02 || Math.abs(aimZ - tiltZ) > 0.02;
    render();
    if (auto > 0 || want > 0 || goal !== null || vel || dragging || tilting) raf = requestAnimationFrame(tick);
  }

  function goalFor(c) {
    const target = -c.a - rings[c.ring].dir * drift;
    return target + Math.round((user - target) / TAU) * TAU;
  }
  function turnTo(c) {
    loadCard(c, true);
    vel = 0;
    if (quiet) { user = goalFor(c); goal = null; render(); }
    else { goal = goalFor(c); kick(); }
  }

  /* ---------- drag ---------- */
  let startX = 0, startY = 0, lastX = 0, lastT = 0, moved = false, downCard = null, pid = null;

  function findCard(node) {
    const el = node && node.closest ? node.closest('.bg3d__card') : null;
    if (!el) return null;
    for (let i = 0; i < cards.length; i++) if (cards[i].el === el) return cards[i];
    return null;
  }

  stage.addEventListener('pointerdown', (e) => {
    if (!e.isPrimary || e.button !== 0 || e.target.closest('.bg3d__pause')) return;
    holding = true; dragging = false; moved = false; pid = e.pointerId;
    startX = lastX = e.clientX; startY = e.clientY; lastT = e.timeStamp;
    vel = 0; goal = null;
    downCard = findCard(e.target);
  });
  stage.addEventListener('pointermove', (e) => {
    if (e.pointerType === 'mouse') {
      const over = !!e.target.closest('.bg3d__card');
      if (over !== hovering) { hovering = over; kick(); }
    }
    if (!holding || e.pointerId !== pid) return;
    const dx = e.clientX - startX, dy = e.clientY - startY;
    if (Math.abs(dx) > 8 || Math.abs(dy) > 8) moved = true;
    if (!dragging) {
      if (Math.abs(dx) > 6 && Math.abs(dx) > Math.abs(dy)) {
        dragging = true; moved = true; lastX = e.clientX; lastT = e.timeStamp;
        stage.classList.add('is-drag');
        try { stage.setPointerCapture(pid); } catch (err) { /* capture is optional */ }
        kick();
      }
      return;
    }
    const step = (e.clientX - lastX) / radius;
    const dt = Math.max(8, e.timeStamp - lastT) / 1000;
    user += step;
    vel = vel * 0.35 + (step / dt) * 0.65;
    lastX = e.clientX; lastT = e.timeStamp;
    kick();
  });
  function release(e) {
    if (!holding || e.pointerId !== pid) return;
    holding = false;
    if (e.type === 'pointercancel') moved = true;
    if (!dragging || quiet || e.timeStamp - lastT > 90) vel = 0;
    vel = Math.max(-4, Math.min(4, vel));
    dragging = false;
    stage.classList.remove('is-drag');
    kick();
  }
  window.addEventListener('pointerup', release);
  window.addEventListener('pointercancel', release);
  stage.addEventListener('pointerleave', () => { if (hovering) { hovering = false; kick(); } });
  stage.addEventListener('dragstart', (e) => { e.preventDefault(); });

  stage.addEventListener('click', (e) => {
    if (e.target.closest('.bg3d__pause')) return;
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;   // modified click: the link works as a normal link
    const card = e.detail === 0 ? findCard(e.target) : (moved ? null : downCard);
    if (findCard(e.target) || card) e.preventDefault();
    if (card) open(card);
  });

  /* keyboard: focused photo turns to the front, arrows spin */
  stage.addEventListener('focusin', (e) => {
    const card = findCard(e.target);
    keyFocus = e.target.matches(':focus-visible');
    if (card && keyFocus && openIndex < 0) turnTo(card);
    kick();
  });
  stage.addEventListener('focusout', () => { keyFocus = false; kick(); });
  stage.addEventListener('keydown', (e) => {
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    if (e.altKey || e.ctrlKey || e.metaKey) return;   // browser shortcuts (Alt+Left back, Ctrl+Right) are not cancelled
    e.preventDefault();
    const from = goal === null ? user : goal;
    goal = from + (e.key === 'ArrowLeft' ? 1 : -1) * TAU / 13;
    if (quiet) { user = goal; goal = null; render(); } else kick();
  });
  /* never let focus scroll the clipped stage */
  stage.addEventListener('scroll', () => { stage.scrollLeft = 0; stage.scrollTop = 0; });

  pauseBtn.addEventListener('click', () => {
    paused = !paused;
    vel = 0;
    pauseBtn.dataset.paused = String(paused);
    pauseBtn.setAttribute('aria-label', paused ? 'Start spinning' : 'Pause spinning');
    kick();
  });

  /* gentle tilt that follows a mouse (full tier only) */
  if (!lite) {
    window.addEventListener('pointermove', (e) => {
      if (e.pointerType !== 'mouse' || !fineQuery.matches || quiet || !visible || openIndex >= 0) return;
      const px = e.clientX / window.innerWidth * 2 - 1;
      const py = e.clientY / window.innerHeight * 2 - 1;
      aimX = baseTilt - py * 4;
      aimZ = px * 1.4;
      kick();
    }, { passive: true });
  }

  /* ---------- full view ---------- */
  let box = { x: 0, y: 0, w: 1, h: 1 };
  let token = 0;

  function placeBig(c) {
    const W = view.clientWidth, H = view.clientHeight, phone = W < 700;
    const side = phone ? 12 : 92, top = 68, bottom = phone ? 84 : 28;
    const maxW = W - side * 2, maxH = H - top - bottom;
    const w = Math.min(maxW, maxH * c.ratio);
    const h = w / c.ratio;
    box = { x: (W - w) / 2, y: top + (maxH - h) / 2, w, h };
    big.style.left = box.x + 'px';
    big.style.top = box.y + 'px';
    big.style.width = w + 'px';
    big.style.height = h + 'px';
  }
  function fromCard(c) {
    const r = c.el.getBoundingClientRect();
    const dx = r.left + r.width / 2 - (box.x + box.w / 2);
    const dy = r.top + r.height / 2 - (box.y + box.h / 2);
    return 'translate(' + dx + 'px,' + dy + 'px) scale(' + r.width / box.w + ',' + r.height / box.h + ')';
  }
  function show(c) {
    const mine = ++token;
    loadCard(c, true);
    big.src = c.src;
    big.alt = c.img.alt;
    big.width = +c.el.getAttribute('data-w');
    big.height = +c.el.getAttribute('data-h');
    placeBig(c);
    count.textContent = (c.i + 1) + ' / ' + cards.length;
    const hi = new Image();
    hi.src = c.el.href;
    const swap = () => { if (mine === token) big.src = hi.src; };
    if (hi.decode) hi.decode().then(swap, () => {}); else hi.onload = swap;
  }
  function fade(el, from, to, ms) {
    return el.animate([{ opacity: from }, { opacity: to }], { duration: ms, easing: 'ease', fill: 'forwards' });
  }
  function stopAnimations() {
    [big, shade, count].concat(buttons).forEach((el) => {
      el.getAnimations().forEach((a) => { a.cancel(); });
    });
  }

  /* No scroll lock: the page keeps scrolling behind the viewer, as the wall does. */
  function open(c) {
    if (openIndex >= 0) return;
    closing = false;
    stopAnimations();
    big.style.transform = '';
    openIndex = c.i;
    halt();
    holding = dragging = false; vel = 0; goal = null;
    view.showModal();
    show(c);
    if (quiet) {
      fade(big, 0, 1, 220);
    } else {
      big.animate([{ transform: fromCard(c) }, { transform: 'none' }], { duration: 540, easing: 'cubic-bezier(.2,.85,.2,1)' });
    }
    c.el.classList.add('is-out');
    fade(shade, 0, 1, quiet ? 220 : 380);
    buttons.concat(count).forEach((el) => { fade(el, 0, 1, 300); });
    closeBtn.focus({ preventScroll: true });
  }

  function go(step) {
    if (openIndex < 0 || closing) return;
    cards[openIndex].el.classList.remove('is-out');
    openIndex = (openIndex + step + cards.length) % cards.length;
    const c = cards[openIndex];
    /* turn the wall behind the dark layer so closing lands in front */
    user = goalFor(c);
    render();
    c.el.classList.add('is-out');
    big.getAnimations().forEach((a) => { a.cancel(); });
    big.style.transform = '';
    show(c);
    const shift = quiet ? 0 : step * 56;
    big.animate([{ opacity: 0, transform: 'translateX(' + shift + 'px)' }, { opacity: 1, transform: 'none' }], { duration: 300, easing: 'cubic-bezier(.2,.8,.2,1)' });
  }

  function finish() {
    if (openIndex < 0) return;
    const c = cards[openIndex];
    openIndex = -1;
    closing = false;
    token++;
    c.el.classList.remove('is-out');
    if (view.open) view.close();
    stopAnimations();
    big.style.transform = '';
    c.el.focus({ preventScroll: true });
    kick();
  }

  function close() {
    if (openIndex < 0 || closing) return;
    closing = true;
    const c = cards[openIndex];
    buttons.concat(count).forEach((el) => { fade(el, 1, 0, 180); });
    let anim;
    if (quiet) {
      anim = fade(big, 1, 0, 200);
    } else {
      const start = big.style.transform || 'none';
      big.getAnimations().forEach((a) => { a.cancel(); });
      anim = big.animate([{ transform: start }, { transform: fromCard(c) }], { duration: 440, easing: 'cubic-bezier(.4,0,.2,1)', fill: 'forwards' });
    }
    fade(shade, 1, 0, quiet ? 200 : 440);
    anim.onfinish = finish;
  }

  closeBtn.addEventListener('click', close);
  prevBtn.addEventListener('click', () => { go(-1); });
  nextBtn.addEventListener('click', () => { go(1); });
  view.addEventListener('cancel', (e) => { e.preventDefault(); close(); });
  view.addEventListener('close', finish);
  view.addEventListener('keydown', (e) => {
    if ((e.key === 'ArrowLeft' || e.key === 'ArrowRight') && (e.altKey || e.ctrlKey || e.metaKey)) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    else if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'Tab') {
      e.preventDefault();
      let i = buttons.indexOf(document.activeElement);
      i = i < 0 ? 0 : (i + (e.shiftKey ? -1 : 1) + buttons.length) % buttons.length;
      buttons[i].focus();
    }
  });

  /* swipe: left or right changes photo, down or a tap outside closes */
  let sx = 0, sy = 0, sid = null;
  view.addEventListener('pointerdown', (e) => {
    if (!e.isPrimary || e.button !== 0 || closing || e.target.closest('button')) return;
    sid = e.pointerId; sx = e.clientX; sy = e.clientY;
    try { view.setPointerCapture(sid); } catch (err) { /* capture is optional */ }
  });
  view.addEventListener('pointermove', (e) => {
    if (e.pointerId !== sid || quiet) return;
    const dx = e.clientX - sx, dy = e.clientY - sy;
    big.style.transform = Math.abs(dx) > Math.abs(dy) ? 'translateX(' + dx + 'px)' : 'translateY(' + Math.max(0, dy) + 'px)';
  });
  function swipeEnd(e) {
    if (e.pointerId !== sid) return;
    sid = null;
    const dx = e.clientX - sx, dy = e.clientY - sy;
    const cancelled = e.type === 'pointercancel';
    const onPhoto = sx >= box.x && sx <= box.x + box.w && sy >= box.y && sy <= box.y + box.h;
    if (!cancelled && Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy)) { go(dx < 0 ? 1 : -1); return; }
    if (!cancelled && dy > 90 && dy > Math.abs(dx)) { close(); return; }
    if (!cancelled && !onPhoto && Math.abs(dx) < 8 && Math.abs(dy) < 8) {
      /* wait for the click to land here, not on the wall behind */
      setTimeout(close, 0);
      return;
    }
    if (big.style.transform) {
      big.animate([{ transform: big.style.transform }, { transform: 'none' }], { duration: 220, easing: 'ease-out' });
      big.style.transform = '';
    }
  }
  view.addEventListener('pointerup', swipeEnd);
  view.addEventListener('pointercancel', swipeEnd);

  /* ---------- lifecycle ---------- */
  let resizeTimer = 0;
  window.addEventListener('resize', () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => {
      layout();
      if (openIndex >= 0) placeBig(cards[openIndex]);
    }, 120);
  });
  document.addEventListener('visibilitychange', () => { if (document.hidden) halt(); else kick(); });
  if (window.IntersectionObserver) {
    new IntersectionObserver((entries) => {
      visible = entries[entries.length - 1].isIntersecting;
      if (visible) kick(); else halt();
    }, { threshold: 0.02 }).observe(stage);
  }

  /* entrance: photos gather from scattered places into the wall, once.
     The tiny built-in previews are already on the cards, so the wall is never blank while the photos load. */
  function enter() {
    if (entered) return;
    entered = true;
    layout();
    root.classList.add('is-ready');
    if (quiet) {
      cards.forEach((c) => { c.el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 400 }); });
    } else {
      let seed = 7;
      const rand = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647 - 0.5; };
      cards.forEach((c) => {
        const spread = radius * 1.7;
        const x = rand() * spread, y = rand() * spread, z = rand() * spread + radius * 0.35, turn = rand() * 80;
        const base = cardTransform(c);
        c.el.animate([
          { opacity: 0, transform: base + ' translate3d(' + x + 'px,' + y + 'px,' + z + 'px) rotateZ(' + turn + 'deg)' },
          { opacity: 1, transform: base + ' translate3d(0px,0px,0px) rotateZ(0deg)' }
        ], { duration: 900, delay: (c.i * 37 % 26) * 12, easing: 'cubic-bezier(.16,.9,.25,1)', fill: 'backwards' });
      });
    }
    kick();
  }
  layout();
  enter();
  loadFront();
  pump();
}
