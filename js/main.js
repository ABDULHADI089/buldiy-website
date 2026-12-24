// main.js - v5.0.0 - 2026-12-24
// Entry module (v5 "Ribbon on white"): header, boards, tabs, pricing, lightbox, motion, and the photo wave.
// No tiers, no WebGL, no GSAP, no pause button. Every init runs in its own try/catch (one failing part never stops the page).
import { initHeader } from './ui/header.js';
import { initBoards } from './ui/board.js';
import { initTabs } from './ui/tabs.js';
import { initPricing } from './ui/pricing.js';
import { initLightbox } from './ui/lightbox.js';
import { initMotion } from './motion.js';
import { initWall } from './wall.js';

const safe = (name, fn) => {
  try { fn(); } catch (e) { console.error(name + ' failed', e); }
};
safe('header', initHeader);
safe('boards', initBoards);
safe('tabs', initTabs);
safe('pricing', initPricing);
safe('lightbox', initLightbox);
safe('motion', initMotion);
safe('wall', initWall);
