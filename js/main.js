// main.js - v4.4.0 - 2026-12-18
// Entry module. Order: tier -> UI (always, cheap) -> effects -> lazy motion libraries -> lazy 3D.
// Every init runs inside its own try/catch: one failing feature never stops the page (failsafe, item 14).
import { detectTier } from './tier.js';
import { initHeader } from './ui/header.js';
import { initBoards } from './ui/board.js';
import { initTabs } from './ui/tabs.js';
import { initPricing } from './ui/pricing.js';
import { initLightbox } from './ui/lightbox.js';
import { initMotionToggle } from './ui/motion-toggle.js';
import { initMagnetic } from './fx/magnetic.js';
import { initTilt } from './fx/tilt.js';
import { initCursor } from './fx/cursor.js';
import { initKinetic } from './fx/kinetic.js';
import { initMarquee } from './fx/marquee.js';
import { initIntro } from './fx/intro.js';

const root = document.documentElement;
const page = document.body.dataset.page || 'index';
let tier = 'flat';
try { tier = detectTier(); } catch (e) { tier = 'flat'; }
root.dataset.tier = tier;
window.b4 = { tier, page, progress: { Uh: 0, Uf: 0 } };

// Falls back to the flat layout (no GSAP, no 3D) and removes any overlay that is still waiting.
function degrade(reason) {
  console.error(reason);
  root.dataset.tier = 'flat';
  window.b4.tier = 'flat';
  root.classList.remove('intro', 'motion-on');   // everything shows: no hidden start states without a working motion layer
  root.classList.add('intro-done');
}

const safe = (name, fn) => {
  try { fn(); } catch (e) { console.error(name + ' failed', e); }
};
safe('header', initHeader);
safe('boards', initBoards);
safe('tabs', initTabs);
safe('pricing', initPricing);
safe('lightbox', initLightbox);
safe('motion toggle', () => initMotionToggle(tier));
safe('intro', initIntro);
safe('kinetic', () => initKinetic(tier));
safe('magnetic', () => initMagnetic(tier));
safe('tilt', () => initTilt(tier));
safe('cursor', () => initCursor(tier));
safe('marquee', () => initMarquee(tier));

async function start() {
  if (tier === 'static' || page === '404') {  // 404: no GSAP, no 3D (spec 10.8)
    root.classList.remove('intro');
    root.classList.add('intro-done');
    return;
  }
  try {
    const motion = await import('./motion/setup.js');
    await motion.startMotion(tier, page);
  } catch (err) {
    degrade('motion failed: ' + (err && err.message));
    return;
  }
  // Web and Social heroes have no 3D B (spec 10.3, 10.4 as revised in v4.1). The 3D never holds the scroll (v4.4).
  if ((tier === 'full' || tier === 'lite') && page !== 'web' && page !== 'social') {
    const kick = () => import('./three/universe.js')
      .then((m) => m.startUniverse({ tier, page }))
      .then(() => { if (window.ScrollTrigger) window.ScrollTrigger.refresh(); })   // scroll positions re-measure after the canvas exists
      .catch((err) => { console.error('3D failed', err); });
    const idle = window.requestIdleCallback || ((fn) => setTimeout(fn, 300));
    const when = () => idle(() => { kick(); }, { timeout: 1500 });
    if (document.readyState === 'complete') when(); else window.addEventListener('load', when, { once: true });
  }
}
start().catch((err) => degrade('start failed: ' + (err && err.message)));
