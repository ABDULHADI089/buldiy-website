// motion/inner.js - v4.1.0 - 2026-12-17
// Motion for the inner pages (spec 8.4 M1-M3, W1, S1, P1, P2, C1, C2, K1, statement M2). Full tier pins the heroes.
export function init({ gsap, ScrollTrigger, ctx, tier }) {
  const qa = (s, c = document) => Array.from(c.querySelectorAll(s));
  const q = (s, c = document) => c.querySelector(s);
  const full = tier === 'full';
  const progress = window.b4.progress;

  ctx.add(() => {
    const hero = q('.hero[data-universe-zone]');
    if (hero) ScrollTrigger.create({ trigger: hero, start: 'top top', end: 'bottom top', onUpdate: (self) => { progress.Uh = self.progress; } });

    // Marketing: fan (M1, full) and card stack scale (M3, full; sticky cards work without it)
    const fan = q('.fan');
    if (fan && full) {
      const cards = qa('.fan__card');
      const tl = gsap.timeline({ scrollTrigger: { trigger: '.hero--marketing', start: 'top top', end: 'bottom top', scrub: 0.6 } });
      tl.fromTo(cards[0], { rotate: -8, x: 0 }, { rotate: -16, x: () => -0.1 * window.innerWidth }, 0)
        .fromTo(cards[1], { y: 0 }, { y: () => -0.08 * window.innerHeight }, 0)
        .fromTo(cards[2], { rotate: 8, x: 0 }, { rotate: 16, x: () => 0.1 * window.innerWidth }, 0);
    }
    if (full) {
      const cards = qa('.stack__card');
      cards.forEach((card, i) => {
        const next = cards[i + 1];
        if (!next) return;
        const dim = card.querySelector('.stack__dim');
        gsap.timeline({ scrollTrigger: {
          trigger: next, start: 'top bottom', end: () => 'top ' + (parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--b4-header')) || 72) + 'px',
          scrub: true, invalidateOnRefresh: true,
        } })
          .fromTo(card, { scale: 1 }, { scale: 0.94, ease: 'none' }, 0)
          .fromTo(dim, { opacity: 0 }, { opacity: 0.5, ease: 'none' }, 0);
      });
    }

    // Web design: pinned frame (W1, full). The frame opens from an inset that leaves the top clear of the
    // headline; the scrim comes in from 60% so the copy always sits on a scrim by the time it moves.
    const webHero = q('.hero--web');
    if (webHero && full) {
      const frame = q('.frame');
      const copy = q('.hero--web .hero__copy');
      const tl = gsap.timeline({ scrollTrigger: { trigger: webHero, start: 'top top', end: '+=120%', pin: true, anticipatePin: 1, scrub: 0.8, invalidateOnRefresh: true } });
      tl.fromTo(frame, { rotateX: 24, scale: 0.72, clipPath: 'inset(38% 10% 6% 10% round 24px)' }, { rotateX: 0, scale: 1, clipPath: 'inset(0% 0% 0% 0% round 0px)', duration: 0.6 }, 0)
        .fromTo(q('.frame__scrim'), { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.6)
        .to(copy, { y: () => window.innerHeight - copy.offsetHeight - copy.offsetTop - 72, duration: 0.4 }, 0.4);
    }

    // Social: pinned photo zoom (S1, full). The headline stays whole and readable; only the photo zooms out.
    const socialHero = q('.hero--social');
    if (socialHero && full) {
      const tl = gsap.timeline({ scrollTrigger: { trigger: socialHero, start: 'top top', end: '+=120%', pin: true, anticipatePin: 1, scrub: 0.8 } });
      tl.fromTo(q('.hero--social img'), { scale: 1.5 }, { scale: 1, duration: 0.5 }, 0);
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

    // Photo & Video: pinned horizontal reel (P2, full). Photos load eagerly as the reel comes into view.
    const reel = q('.reel');
    const reelTrack = q('.reel--desk .reel__track');
    if (reel && reelTrack) {
      const imgs = qa('.reel__item img', reel);
      ScrollTrigger.create({
        trigger: reel, start: 'top 120%', once: true,
        onEnter: () => { imgs.forEach((img) => { img.loading = 'eager'; }); },
      });
    }
    if (reel && reelTrack && full && window.innerWidth >= 1024) {
      const dist = () => Math.max(0, reelTrack.scrollWidth - document.documentElement.clientWidth);
      const tween = gsap.to(reelTrack, { x: () => -dist(), ease: 'none' });
      ScrollTrigger.create({ trigger: reel, start: 'top top', end: () => '+=' + dist(), pin: true, anticipatePin: 1, scrub: 1, invalidateOnRefresh: true, animation: tween });
    }

    // CRM: board tilts in (C1, all motion tiers)
    const board = q('.hero--crm .hero__board');
    if (board) gsap.fromTo(board.querySelector('.board'), { rotateX: 14, rotateY: -16 }, { rotateX: 0, rotateY: 0, ease: 'none',
      scrollTrigger: { trigger: board, start: 'top 70%', end: 'bottom top', scrub: 0.6 } });

    // CRM theatre (C2, full at 1024 and up): the five modules step in one by one, pinned, with the roller's
    // word roll for the title and a turning mock. Below 1024 the tabs (v3) stay.
    const modules = q('.modules');
    if (modules && full && window.innerWidth >= 1024) {
      const panels = qa('.modules__panel', modules);
      const heads = panels.map((p) => q('.modules__text h3', p));
      const words = heads.map((h) => {
        const ws = h.textContent.trim().split(/\s+/);
        h.innerHTML = ws.map((w) => `<span class="rw"><span>${w}</span></span>`).join('');
        h.classList.add('roller__words');
        return qa('.rw > span', h);
      });
      const stick = panels.map((p) => q('.sticker', p));
      const bodies = panels.map((p) => q('.modules__text > p:not(.sticker)', p));
      const mocks = panels.map((p) => q('.modules__mock', p));
      gsap.set(words.slice(1).flat(), { yPercent: 110 });
      gsap.set(stick.slice(1), { scale: 0 });
      gsap.set(bodies.slice(1), { opacity: 0 });
      gsap.set(mocks.slice(1), { rotateY: 35, xPercent: 10, opacity: 0 });
      const setInert = (k) => panels.forEach((p, i) => { p.inert = i !== k; });
      setInert(0);
      const tl = gsap.timeline({
        scrollTrigger: {
          trigger: modules, start: 'top top', end: '+=400%', pin: true, anticipatePin: 1, scrub: 0.6,
          invalidateOnRefresh: true,
          snap: { snapTo: 1 / 4, duration: { min: 0.2, max: 0.6 }, delay: 0.05, ease: 'power2.inOut' },
          onUpdate: (self) => setInert(Math.min(4, Math.round(self.progress * 4))),
        },
      });
      for (let k = 0; k < 4; k += 1) {
        tl.to(words[k], { yPercent: -110, stagger: 0.08, duration: 0.5, ease: 'expo.out' }, k)
          .fromTo(words[k + 1], { yPercent: 110 }, { yPercent: 0, stagger: 0.08, duration: 0.6, ease: 'expo.out' }, k)
          .to(stick[k], { scale: 0, duration: 0.3 }, k)
          .fromTo(stick[k + 1], { scale: 0 }, { scale: 1, duration: 0.5, ease: 'back.out(1.7)' }, k)
          .to(bodies[k], { opacity: 0, duration: 0.25 }, k)
          .fromTo(bodies[k + 1], { opacity: 0 }, { opacity: 1, duration: 0.4 }, k + 0.45)
          .to(mocks[k], { rotateY: -35, xPercent: -10, opacity: 0, duration: 0.6, ease: 'power2.inOut' }, k)
          .fromTo(mocks[k + 1], { rotateY: 35, xPercent: 10, opacity: 0 }, { rotateY: 0, xPercent: 0, opacity: 1, duration: 0.6, ease: 'power2.inOut' }, k);
      }
    }

    // Contact: directory rows (K1)
    const rows = qa('.dir__row');
    if (rows.length) gsap.fromTo(rows, { x: -40, opacity: 0 }, { x: 0, opacity: 1, stagger: 0.08, duration: 0.7, ease: 'expo.out',
      scrollTrigger: { trigger: '.dir', start: 'top 80%', once: true } });

    // Statement reveal (M2) on every inner page
    qa('.stmt[data-words]').forEach((p) => gsap.fromTo(qa('.w', p), { opacity: 0.45 }, { opacity: 1, stagger: 0.05, ease: 'none',
      scrollTrigger: { trigger: p, start: 'top 80%', end: 'bottom 45%', scrub: 0.4 } }));

    // Lite/flat service heroes: image scale, no pin
    if (!full) qa('.hero__visual-social img, .frame img').forEach((img) => gsap.fromTo(img, { scale: 1.15 }, { scale: 1, ease: 'none',
      scrollTrigger: { trigger: img, start: 'top bottom', end: 'bottom top', scrub: true } }));
  });
}
