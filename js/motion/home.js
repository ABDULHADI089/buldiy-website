// motion/home.js - v4.5.0 - 2026-12-18
// Home scroll story. v4.4: nothing is pinned, no smooth-scroll library and no snap: one wheel tick always moves the page.
// Reveals play once, when the item enters the view: 24 px rise (transform) over 0.4 s, or a short scale-in. No text is
// hidden for longer than that. The 3D camera follows the page position (progress.Uh for the hero, progress.Uf for the
// services section); it never holds the scroll. The CRM roller stacks its five steps and each one turns its colour on enter.
export function init({ gsap, ScrollTrigger, ctx, tier }) {
  const q = (s, c = document) => c.querySelector(s);
  const qa = (s, c = document) => Array.from(c.querySelectorAll(s));
  const full = tier === 'full';
  const progress = window.b4.progress;

  // one-time rise: the items move 24 px into place when the trigger reaches the start line (transform only)
  const rise = (items, trigger, start = 'top 85%', stagger = 0.03) => {
    if (!items || !items.length || !trigger) return;
    gsap.fromTo(items, { y: 24 }, { y: 0, duration: 0.4, ease: 'expo.out', stagger,
      scrollTrigger: { trigger, start, once: true } });
  };

  ctx.add(() => {
    // hero: the camera follows the hero's place on the page
    ScrollTrigger.create({ trigger: '.hero--home', start: 'top top', end: 'bottom top', onUpdate: (self) => { progress.Uh = self.progress; } });

    // services: the camera follows the section's place on the page; the cards rise once
    const svc = q('.svc');
    if (svc) {
      ScrollTrigger.create({ trigger: svc, start: 'top bottom', end: 'bottom top', onUpdate: (self) => { progress.Uf = self.progress; } });
      rise(qa('.svc__card', svc), q('.svc__track', svc), 'top 85%', 0.06);
    }

    // scenes: the photo settles while the scene passes (scrub over the scene's own range, nothing held);
    // the words rise once; the social title lines slide in from the sides once
    qa('.scene').forEach((sc) => {
      const img = q('.scene__media img', sc);
      if (img) gsap.fromTo(img, { scale: full ? 1.08 : 1.12 }, { scale: 1, ease: 'none',
        scrollTrigger: { trigger: sc, start: 'top bottom', end: 'bottom top', scrub: true } });
      rise(qa('.w', sc), q('.scene__text', sc) || sc);
    });
    const socialScene = q('.scene--social');
    if (socialScene) {
      const tr = { trigger: socialScene, start: 'top 70%', once: true };
      const a = q('.st-a', socialScene); const b = q('.st-b', socialScene);
      if (a) gsap.fromTo(a, { x: -60 }, { x: 0, duration: 0.4, ease: 'expo.out', scrollTrigger: tr });
      if (b) gsap.fromTo(b, { x: 60 }, { x: 0, duration: 0.4, ease: 'expo.out', scrollTrigger: tr });
    }

    // reel: its photos load eagerly as it comes into view (no empty boxes while it scrolls). Native horizontal scroll, no pin.
    const strip = q('.strip');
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

    // CRM roller: the five steps stack, and each one turns its colour when it enters the view (no pin, no snap)
    const roller = q('.roller');
    if (roller) {
      qa('.roller__item', roller).forEach((item) => {
        ScrollTrigger.create({ trigger: item, start: 'top 75%', once: true, onEnter: () => item.classList.add('is-on') });
      });
      rise(qa('.roller__words', roller), roller, 'top 80%', 0.05);
    }

    // AI prompt: its words rise once; the status line shows as done after they settle
    const prompt = q('.prompt');
    if (prompt) {
      const status = q('.ai__status');
      gsap.fromTo(qa('.w', prompt), { y: 12 }, { y: 0, duration: 0.4, ease: 'expo.out', stagger: 0.02,
        scrollTrigger: { trigger: prompt, start: 'top 80%', once: true,
          onEnter: () => { if (status) setTimeout(() => status.classList.add('is-done'), 700); } } });
    }

    // AI tiles: rise once with a small tilt that settles
    const tiles = qa('.ai__tile');
    if (tiles.length) {
      const rot = [-4, 3, -2, 4, -3];
      tiles.forEach((t, i) => gsap.fromTo(t, { y: 24, rotate: rot[i] }, { y: 0, rotate: 0, duration: 0.4, ease: 'expo.out', delay: i * 0.05,
        scrollTrigger: { trigger: '.ai__tiles', start: 'top 85%', once: true } }));
    }

    // CTA: the glow fades in with the page (decoration only); the words rise once
    const cta = q('.cta');
    if (cta) {
      gsap.fromTo(q('.cta__glow'), { opacity: 0 }, { opacity: 1, scrollTrigger: { trigger: cta, start: 'top 80%', end: 'center center', scrub: 0.6 } });
      rise(qa('.w', cta), cta, 'top 70%', 0.04);
    }

    // stickers scale in once (they keep their text visible from the start)
    qa('.btn-row .sticker').forEach((s) => gsap.from(s, { scale: 0.85, duration: 0.4, ease: 'back.out(1.4)',
      scrollTrigger: { trigger: s, start: 'top 85%', once: true } }));

    // statement: the words rise once
    qa('.stmt[data-words]').forEach((p) => rise(qa('.w', p), p, 'top 85%', 0.02));
  });
}
