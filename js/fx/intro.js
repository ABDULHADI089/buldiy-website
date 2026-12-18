// fx/intro.js - v4.4.0 - 2026-12-18
// Home intro (spec 9.13): the B draws itself (about 0.9 s). Then an iris opens from the B's place while the drawn B moves
// onto the hero poster. v4.4: at most 1.5 s in all; the overlay takes no pointer or wheel input except its skip button, and
// the content underneath is never held back. Skip button or Esc: a short fade, no iris.
// The head script adds html.intro; the CSS failsafe removes the overlay at 1.5 s.
export function initIntro() {
  const root = document.documentElement;
  // 'body .intro' (not '.intro'): the head script puts class intro on <html> too, and a bare query returned the root on a first visit, so end() hid the whole page.
  const el = document.querySelector('body .intro');
  if (!root.classList.contains('intro') || !el) { root.classList.remove('intro'); return; }
  const svg = el.querySelector('.intro__b');
  const paths = el.querySelectorAll('path');
  const ease = 'cubic-bezier(0.65, 0, 0.35, 1)';
  const anims = [];
  if (paths[0]) anims.push(paths[0].animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: 800, easing: ease, fill: 'both' }));
  if (paths[1]) anims.push(paths[1].animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: 350, delay: 400, easing: ease, fill: 'both' }));
  const origin = matchMedia('(max-width: 1023px)').matches ? '50% 30%' : '72% 45%';
  let ended = false;
  let timer = null;
  let cap = null;
  const end = () => {
    if (ended) return;
    ended = true;
    clearTimeout(timer);
    clearTimeout(cap);
    anims.forEach((a) => a.cancel());
    el.style.display = 'none';
    root.classList.remove('intro');
    root.classList.add('intro-done');
    document.removeEventListener('keydown', onKey);
  };
  const payoff = () => {
    if (ended) return;
    clearTimeout(timer);
    const target = document.querySelector('.hero--home .b-poster');
    if (svg && target && svg.animate) {
      const a = svg.getBoundingClientRect();
      const b = target.getBoundingClientRect();
      const dx = (b.left + b.width / 2) - (a.left + a.width / 2);
      const dy = (b.top + b.height / 2) - (a.top + a.height / 2);
      const sc = a.width ? b.width / a.width : 1;
      svg.animate([{ transform: 'translate(0, 0) scale(1)' }, { transform: `translate(${dx}px, ${dy}px) scale(${sc})` }],
        { duration: 500, easing: ease, fill: 'forwards' });
    }
    const iris = el.animate([{ clipPath: `circle(150% at ${origin})` }, { clipPath: `circle(0% at ${origin})` }],
      { duration: 450, easing: ease, fill: 'forwards' });
    iris.onfinish = end;
    setTimeout(end, 600);   // safety net if the animation never finishes
  };
  const skip = () => {
    if (ended) return;
    clearTimeout(timer);
    const fade = el.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 200, fill: 'forwards' });
    fade.onfinish = end;
    setTimeout(end, 300);
  };
  const onKey = (e) => { if (e.key === 'Escape' || e.key === 'Esc') skip(); };
  const skipBtn = el.querySelector('.intro__skip');
  if (skipBtn) skipBtn.addEventListener('click', skip);
  document.addEventListener('keydown', onKey);
  timer = setTimeout(payoff, 900);
  cap = setTimeout(end, 1450);   // hard cap: the intro never lasts past 1.5 s
}
