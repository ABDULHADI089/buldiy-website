// motion/home.js - v4.1.0 - 2026-12-17
// Home scroll story (spec 8.4 H1-H12). Full tier: pinned flight, three pinned scenes, pinned reel and roller.
// Lite/flat: the same content in flow with light reveals.
export function init({ gsap, ScrollTrigger, ctx, tier }) {
  const q = (s, c = document) => c.querySelector(s);
  const qa = (s, c = document) => Array.from(c.querySelectorAll(s));
  const full = tier === 'full';
  const progress = window.b4.progress;
  const smooth = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

  ctx.add(() => {
    // H1: hero progress feeds the universe camera
    ScrollTrigger.create({ trigger: '.hero--home', start: 'top top', end: 'bottom top', onUpdate: (self) => { progress.Uh = self.progress; } });

    // H2: flight (full): panels fly towards the viewer, turn, and leave to the side
    const flight = q('.flight');
    if (flight && full) {
      const cfg = qa('.flight .panel').map((el) => ({ el, z: Number(el.dataset.z), side: Number(el.dataset.side), y: Number(el.dataset.y) }));
      const ghost = q('.flight__ghost');
      const render = () => {
        const Uf = progress.Uf;
        const worldZ = Uf * 5300;
        const spread = Math.min(window.innerWidth * 0.26, 380);
        cfg.forEach(({ el, z, side, y }) => {
          const rel = z + worldZ;
          const x = side * spread * (1 + Math.max(0, rel) / 400);
          const op = smooth(-3400, -2400, rel) * (1 - smooth(300, 650, rel));
          el.style.opacity = op.toFixed(3);
          el.style.transform = `translate3d(calc(-50% + ${x.toFixed(1)}px), calc(-50% + ${y}px), ${Math.min(rel, 650).toFixed(1)}px) rotateY(${(side * -28)}deg)`;
          el.style.pointerEvents = op < 0.05 ? 'none' : '';
        });
        if (ghost) {
          const g = Math.min(Uf / 0.12, 1);
          ghost.style.transform = `translateY(-50%) scale(${(1 + 2.2 * g).toFixed(3)})`;
          ghost.style.opacity = (0.14 * (1 - g)).toFixed(3);
        }
      };
      render();
      ScrollTrigger.create({
        trigger: flight, start: 'top top', end: '+=450%', pin: true, anticipatePin: 1, scrub: 0.8,
        invalidateOnRefresh: true,
        onUpdate: (self) => { progress.Uf = self.progress; render(); },
      });
      cfg.forEach(({ el, z }) => el.addEventListener('focusin', () => {
        const st = ScrollTrigger.getAll().find((t) => t.trigger === flight);
        if (!st) return;
        const y = st.start + (st.end - st.start) * (-z / 5300);
        window.scrollTo({ top: y, behavior: 'instant' });
      }));
    } else if (flight) {
      qa('.flight .panel').forEach((el) => {
        gsap.fromTo(el, { rotateX: 18, y: 60, scale: 0.92, opacity: 0.4 },
          { rotateX: 0, y: 0, scale: 1, opacity: 1, ease: 'none',
            scrollTrigger: { trigger: el, start: 'top 95%', end: 'top 55%', scrub: 0.4 } });
      });
    }

    // H4-H6: scenes (full pinned; lite/flat image scale)
    if (full) {
      const sceneTl = (sel, build) => {
        const el = q(sel);
        if (!el) return;
        const tl = gsap.timeline({ scrollTrigger: { trigger: el, start: 'top top', end: '+=150%', pin: true, anticipatePin: 1, scrub: 0.8 } });
        build(tl, el);
      };
      sceneTl('.scene--web', (tl, el) => {
        tl.fromTo(el.querySelector('.scene__media'), { clipPath: 'inset(22% 30% 22% 30% round 24px)' }, { clipPath: 'inset(0% 0% 0% 0% round 0px)', duration: 0.4 }, 0)
          .fromTo(el.querySelector('.scene__media img'), { scale: 1.25 }, { scale: 1, duration: 0.4 }, 0)
          .fromTo(el.querySelector('.scene__title'), { y: () => -0.28 * window.innerHeight, scale: 1.15 }, { y: 0, scale: 1, duration: 0.4 }, 0)
          .fromTo(el.querySelector('.scene__scrim'), { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.35)
          .fromTo(qa('.w', el.querySelector('.scene__text')), { yPercent: 100, opacity: 0 }, { yPercent: 0, opacity: 1, stagger: 0.02, duration: 0.3 }, 0.45);
      });
      sceneTl('.scene--social', (tl, el) => {
        tl.fromTo(el.querySelector('.scene__media img'), { scale: 1.6 }, { scale: 1, duration: 0.5 }, 0)
          .fromTo(el.querySelector('.st-a'), { x: '-18vw' }, { x: 0, duration: 0.4 }, 0.1)
          .fromTo(el.querySelector('.st-b'), { x: '18vw' }, { x: 0, duration: 0.4 }, 0.1)
          .fromTo(el.querySelector('.scene__scrim'), { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.3)
          .fromTo(qa('.w', el.querySelector('.scene__text')), { yPercent: 100, opacity: 0 }, { yPercent: 0, opacity: 1, stagger: 0.02, duration: 0.3 }, 0.5);
      });
      sceneTl('.scene--photo', (tl, el) => {
        tl.fromTo(el.querySelector('.scene__media'), { clipPath: 'circle(12% at 50% 50%)' }, { clipPath: 'circle(75% at 50% 50%)', duration: 0.45 }, 0)
          .fromTo(el.querySelector('.scene__media img'), { scale: 1.2 }, { scale: 1, duration: 0.45 }, 0)
          .fromTo(el.querySelector('.scene__title'), { yPercent: 60, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.3 }, 0.2)
          .fromTo(el.querySelector('.scene__scrim'), { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.35)
          .fromTo(qa('.w', el.querySelector('.scene__text')), { yPercent: 100, opacity: 0 }, { yPercent: 0, opacity: 1, stagger: 0.02, duration: 0.3 }, 0.5);
      });
    } else {
      qa('.scene').forEach((sc) => {
        const img = sc.querySelector('.scene__media img');
        if (img) gsap.fromTo(img, { scale: 1.15 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: sc, start: 'top bottom', end: 'bottom top', scrub: true } });
        const words = qa('.w', sc);
        gsap.fromTo(words, { opacity: 0.2 }, { opacity: 1, stagger: 0.02, duration: 0.5,
          scrollTrigger: { trigger: sc, start: 'top 80%', once: true } });
      });
    }

    // H7: reel. Its photos load eagerly as the reel comes into view (no empty boxes while it scrolls).
    const strip = q('.strip');
    const track = q('.strip__track');
    if (strip) {
      const imgs = qa('.strip__item img', strip);
      ScrollTrigger.create({
        trigger: strip, start: 'top 120%', once: true,
        onEnter: () => {
          imgs.forEach((img) => { img.loading = 'eager'; });
          Promise.all(imgs.map((img) => (img.decode ? img.decode().catch(() => {}) : null))).then(() => ScrollTrigger.refresh());
        },
      });
    }
    if (strip && track && full) {
      const dist = () => Math.max(0, track.scrollWidth - document.documentElement.clientWidth);
      const tween = gsap.to(track, { x: () => -dist(), ease: 'none' });
      ScrollTrigger.create({
        trigger: strip, start: 'top top', end: () => '+=' + dist(), pin: true, anticipatePin: 1, scrub: 1,
        invalidateOnRefresh: true, animation: tween,
      });
      track.addEventListener('focusin', (e) => {
        const item = e.target.closest('.strip__item, .strip__end');
        const st = ScrollTrigger.getAll().find((t) => t.trigger === strip);
        if (!item || !st) return;
        const off = Math.max(0, Math.min(dist(), item.offsetLeft - (window.innerWidth - item.offsetWidth) / 2));
        window.scrollTo({ top: st.start + off, behavior: 'instant' });
      });
    }

    // H8: roller (full: pinned five-step, snapped, the stage floods with each brand colour; otherwise items rise once)
    const roller = q('.roller');
    if (roller && full) {
      const stage = q('.roller__stage', roller);
      const items = qa('.roller__item', roller);
      const words = items.map((it) => qa('.rw > span', it));
      const stick = items.map((it) => q('.sticker', it));
      const glow = q('.roller__glow', roller);
      const colours = ['#0022cc', '#7b00ff', '#ff2bd6', '#e60000', '#0022cc'];
      const flood = ['#0022cc', '#7b00ff', '#e60000', '#7b00ff', '#0022cc'];
      gsap.set(words.slice(1).flat(), { yPercent: 110 });
      gsap.set(stick.slice(1), { scale: 0 });
      const tl = gsap.timeline({
        scrollTrigger: {
          trigger: roller, start: 'top top', end: '+=250%', pin: true, anticipatePin: 1, scrub: 0.5,
          snap: { snapTo: 1 / 4, duration: { min: 0.2, max: 0.6 }, delay: 0.05, ease: 'power2.inOut' },
          onUpdate: (self) => {
            const k = Math.min(4, Math.round(self.progress * 4));
            items.forEach((it, i) => it.classList.toggle('is-on', i === k));
          },
        },
      });
      for (let k = 0; k < 4; k += 1) {
        tl.to(words[k], { yPercent: -110, stagger: 0.08, duration: 0.5, ease: 'expo.out' }, k)
          .fromTo(words[k + 1], { yPercent: 110 }, { yPercent: 0, stagger: 0.08, duration: 0.6, ease: 'expo.out' }, k)
          .to(stick[k], { scale: 0, duration: 0.3 }, k)
          .fromTo(stick[k + 1], { scale: 0 }, { scale: 1, duration: 0.5, ease: 'back.out(1.7)' }, k);
        if (glow) tl.to(glow, { '--glow': colours[k + 1], duration: 0.5 }, k);
        if (stage) tl.to(stage, { '--flood': flood[k + 1], duration: 0.5, ease: 'power2.inOut' }, k);
      }
    } else if (roller) {
      qa('.roller .rw > span').forEach((w) => {
        gsap.fromTo(w, { yPercent: 100 }, { yPercent: 0, duration: 0.8, ease: 'expo.out', scrollTrigger: { trigger: w, start: 'top 85%', once: true } });
      });
    }

    // H9: AI prompt types itself; H10: tiles rise once
    const prompt = q('.prompt');
    if (prompt) {
      const status = q('.ai__status');
      gsap.fromTo(qa('.w', prompt), { opacity: 0.12 }, {
        opacity: 1, stagger: 0.03, ease: 'none',
        scrollTrigger: {
          trigger: prompt, start: 'top 75%', end: 'top 25%', scrub: 0.5,
          onUpdate: (self) => { if (self.progress > 0.98 && status) status.classList.add('is-done'); },
        },
      });
    }
    const tiles = qa('.ai__tile');
    if (tiles.length) {
      const rot = [-4, 3, -2, 4, -3];
      tiles.forEach((t, i) => gsap.fromTo(t, { y: 60, rotate: rot[i], opacity: 0 }, {
        y: 0, rotate: 0, opacity: 1, duration: 0.9, ease: 'expo.out', delay: i * 0.08,
        scrollTrigger: { trigger: '.ai__tiles', start: 'top 85%', once: true },
      }));
    }

    // H11: CTA glow (opacity only: the glow already drifts with CSS transforms)
    const cta = q('.cta');
    if (cta) {
      gsap.fromTo(q('.cta__glow'), { opacity: 0 }, { opacity: 1, scrollTrigger: { trigger: cta, start: 'top 80%', end: 'center center', scrub: 0.6 } });
      gsap.fromTo(qa('.w', cta), { yPercent: 110 }, { yPercent: 0, stagger: 0.06, duration: 0.9, ease: 'expo.out',
        scrollTrigger: { trigger: cta, start: 'top 70%', once: true } });
    }

    // H12: stickers pop once
    qa('.btn-row .sticker').forEach((s) => gsap.from(s, { scale: 0, duration: 0.6, ease: 'back.out(1.7)',
      scrollTrigger: { trigger: s, start: 'top 85%', once: true } }));

    // M2-style statement reveal
    qa('.stmt[data-words]').forEach((p) => gsap.fromTo(qa('.w', p), { opacity: 0.45 }, { opacity: 1, stagger: 0.05, ease: 'none',
      scrollTrigger: { trigger: p, start: 'top 80%', end: 'bottom 45%', scrub: 0.4 } }));
  });
}
