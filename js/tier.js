// tier.js - v4.5.0 - 2026-12-24
// Decides once per page load which motion tier runs: full, lite, flat or static (spec v4 section 6.1).
// v4.5.0 final round 2: slow connections, save-data, low memory and browsers without hardware WebGL2 get the lite tier
// (CSS and GSAP animations run), not the flat grid. Only the heavy WebGL 3D (js/three/universe.js) depends on hasWebgl().
// Reduced motion keeps a motion tier (lite) and softens every movement to a fade (CSS and motion/setup.js).
// ?tier=full|lite|flat|static forces a tier for testing only. The stored Pause motion value (b4-motion) is no longer read.
let webglCache = null;

export function hasWebgl() {
  if (webglCache === null) webglCache = webgl2Ok();
  return webglCache;
}

export function detectTier() {
  const mq = (q) => matchMedia(q).matches;
  if (mq('(prefers-reduced-motion: reduce)')) return 'lite';   // the OS setting always wins: fades only, no 3D
  const forced = new URLSearchParams(location.search).get('tier');
  if (['full', 'lite', 'flat', 'static'].includes(forced)) return forced;
  const c = navigator.connection || {};
  const slow = !!c.saveData || /(^|-)(2g|3g)$/.test(c.effectiveType || '');
  const mem = navigator.deviceMemory || 8;   // Safari/Firefox: undefined, assume capable
  const cores = navigator.hardwareConcurrency || 4;
  if (slow || mem < 2 || cores < 2) return 'lite';
  if (!hasWebgl()) return 'lite';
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
