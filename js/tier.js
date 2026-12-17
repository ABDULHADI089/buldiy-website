// tier.js - v4.1.0 - 2026-12-17
// Decides once per page load which experience runs: full, lite, flat or static (spec v4 section 6.1).
// Reduced motion always wins, even over ?tier=. ?tier=full|lite|flat|static forces a tier for testing only.
export function detectTier() {
  const mq = (q) => matchMedia(q).matches;
  if (mq('(prefers-reduced-motion: reduce)')) return 'static';
  const forced = new URLSearchParams(location.search).get('tier');
  if (['full', 'lite', 'flat', 'static'].includes(forced)) return forced;
  try { if (localStorage.getItem('b4-motion') === 'off') return 'static'; } catch (e) { /* storage blocked */ }
  const c = navigator.connection || {};
  if (c.saveData || /(^|-)(2g|3g)$/.test(c.effectiveType || '')) return 'flat';
  const mem = navigator.deviceMemory || 8;   // Safari/Firefox: undefined, assume capable
  const cores = navigator.hardwareConcurrency || 4;
  if (mem < 2 || cores < 2) return 'flat';
  if (!webgl2Ok()) return 'flat';
  const fine = mq('(hover: hover) and (pointer: fine)');
  if (fine && mem >= 4 && cores >= 4 && innerWidth >= 1024) return 'full';
  return 'lite';
}

function webgl2Ok() {
  try {
    const gl = document.createElement('canvas').getContext('webgl2', { failIfMajorPerformanceCaveat: true });
    if (!gl) return false;
    const ext = gl.getExtension('WEBGL_debug_renderer_info');
    const r = ext ? String(gl.getParameter(ext.UNMASKED_RENDERER_WEBGL)) : '';
    gl.getExtension('WEBGL_lose_context')?.loseContext();
    return !/swiftshader|llvmpipe|software/i.test(r);
  } catch (e) { return false; }
}
