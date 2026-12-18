// motion/inner.js - v4.4.0 - 2026-12-18
// Motion for the inner pages (spec 8.4 M1-M3, W1, S1, P1, P2, C1, K1, statement M2). v4.4: nothing is pinned, sticky or
// snapped; the CRM modules are the tabs on every tier. Reveals play once on enter (transform only, or 0.4 s).
export function init({ gsap, ScrollTrigger, ctx, tier }) {
  const qa = (s, c = document) => Array.from(c.querySelectorAll(s));
  const q = (s, c = document) => c.querySelector(s);
  const full = tier === 'full';
  const progress = window.b4.progress;

  // one-time rise: the items move 24 px into place when the trigger reaches the start line (transform only)
  const rise = (items, trigger, start = 'top 85%', stagger = 0.03) => {
    if (!items || !items.length || !trigger) return;
    gsap.fromTo(items, { y: 24 }, { y: 0, duration: 0.4, ease: 'expo.out', stagger,
      scrollTrigger: { trigger, start, once: true } });
  };

  ctx.add(() => {
    const hero = q('.hero[data-universe-zone]');
    if (hero) ScrollTrigger.create({ trigger: hero, start: 'top top', end: 'bottom top', onUpdate: (self) => { progress.Uh = self.progress; } });

    // Marketing: fan (M1, full): the cards open as the hero passes (scrub over the hero's own range, nothing held)
    const fan = q('.fan');
    if (fan && full) {
      const cards = qa('.fan__card');
      const tl = gsap.timeline({ scrollTrigger: { trigger: '.hero--marketing', start: 'top top', end: 'bottom top', scrub: 0.6 } });
      tl.fromTo(cards[0], { rotate: -8, x: 0 }, { rotate: -16, x: () => -0.1 * window.innerWidth }, 0)
        .fromTo(cards[1], { y: 0 }, { y: () => -0.08 * window.innerHeight }, 0)
        .fromTo(cards[2], { rotate: 8, x: 0 }, { rotate: 16, x: () => 0.1 * window.innerWidth }, 0);
    }
    // Marketing stack: each card rises once as it comes into view (plain cards, no sticky stack)
    qa('.stack__card').forEach((card) => rise([card], card, 'top 90%', 0));

    // Web design hero (W1): the photo settles while the hero passes (no pin); the copy never moves
    const webHero = q('.hero--web');
    if (webHero && full) {
      const img = q('.frame img', webHero);
      if (img) gsap.fromTo(img, { scale: 1.08 }, { scale: 1, ease: 'none',
        scrollTrigger: { trigger: webHero, start: 'top top', end: 'bottom top', scrub: true } });
    }

    // Social hero (S1): the photo settles while the hero passes (no pin); the headline stays whole
    const socialHero = q('.hero--social');
    if (socialHero && full) {
      const img = q('.hero__visual-social img', socialHero);
      if (img) gsap.fromTo(img, { scale: 1.12 }, { scale: 1, ease: 'none',
        scrollTrigger: { trigger: socialHero, start: 'top top', end: 'bottom top', scrub: true } });
    }

    // Photo & Video: collage spread (P1, all motion tiers)
    const collage = q('.collage');
    if (collage) {
      const figs = qa('figure', collage);
      const tl = gsap.timeline({ scrollTrigger: { trigger: '.hero--photo', start: 'top top', end: 'bottom top', scrub: 0.6 } });
      tl.fromTo(figs[0], { rotate: -10 }, { rotate: -18, y: () => -0.1 * window.innerHeight }, 0)
        .fromTo(figs[1], { y: 0 }, { y: () => -0.1 * window.innerHeight }, 0)
        .fromTo(figs[2], { rotate: 10 }, { rotate: 18, y: () => -0.1 * window.innerHeight }, 0);
    }

    // Photo & Video: the reel (P2) is a native horizontal scroller (no pin). Its photos load eagerly as it comes into view.
    const reel = q('.reel');
    const reelTrack = q('.reel--desk .reel__track');
    if (reel && reelTrack) {
      const imgs = qa('.reel__item img', reel);
      ScrollTrigger.create({
        trigger: reel, start: 'top 120%', once: true,
        onEnter: () => { imgs.forEach((img) => { img.loading = 'eager'; }); },
      });
    }

    // CRM: board tilts in (C1, all motion tiers; scrub over its own range, nothing held)
    const board = q('.hero--crm .hero__board');
    if (board) gsap.fromTo(board.querySelector('.board'), { rotateX: 14, rotateY: -16 }, { rotateX: 0, rotateY: 0, ease: 'none',
      scrollTrigger: { trigger: board, start: 'top 70%', end: 'bottom top', scrub: 0.6 } });

    // Contact: directory rows rise once (K1)
    const rows = qa('.dir__row');
    if (rows.length) gsap.fromTo(rows, { x: -24 }, { x: 0, duration: 0.4, ease: 'expo.out', stagger: 0.05,
      scrollTrigger: { trigger: '.dir', start: 'top 85%', once: true } });

    // Statement (M2) on every inner page: the words rise once
    qa('.stmt[data-words]').forEach((p) => rise(qa('.w', p), p, 'top 85%', 0.02));

    // Lite/flat service heroes: image settles while the hero passes (no pin)
    if (!full) qa('.hero__visual-social img, .frame img').forEach((img) => gsap.fromTo(img, { scale: 1.12 }, { scale: 1, ease: 'none',
      scrollTrigger: { trigger: img, start: 'top bottom', end: 'bottom top', scrub: true } }));
  });
}
