// three/universe.js - v4.4.0 - 2026-12-18
// The 3D Buldiy universe (spec 7): a glowing ribbon B traced from the logo, dust, nebula, a camera that flies
// through the B's upper loop on Home, bloom on full, glow shells on lite, adaptive quality, poster handover.
// Placement is stored as screen fractions, so the 3D B and the CSS poster share one centre at every width.
import * as THREE from 'three';
import { STROKES } from './b-path.js';
import { ribbonGeometry } from './ribbon.js';

const VERT = `attribute float aU; varying float vU; varying vec3 vN; varying vec3 vV; varying float vD;
void main() { vU = aU; vec4 mv = modelViewMatrix * vec4(position, 1.0); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); vD = -mv.z; gl_Position = projectionMatrix * mv; }`;
const PAL = `uniform vec3 uC0, uC1, uC2, uC3;
vec3 pal(float t) { t = fract(t); float s = t * 4.0; vec3 a = mix(uC0, uC1, clamp(s, 0.0, 1.0)); a = mix(a, uC2, clamp(s - 1.0, 0.0, 1.0)); a = mix(a, uC3, clamp(s - 2.0, 0.0, 1.0)); return mix(a, uC0, clamp(s - 3.0, 0.0, 1.0)); }`;
const FRAG_RIBBON = PAL + `uniform float uTime, uIntensity, uHue, uRimAmt, uSpec, uEdgeAmt; uniform vec3 uRim, uEdge, uFade; varying float vU; varying vec3 vN; varying vec3 vV; varying float vD;
void main() { vec3 N = normalize(vN), V = normalize(vV); vec3 L = normalize(vec3(0.4, 0.6, 0.7));
  float diff = 0.45 + 0.55 * max(dot(N, L), 0.0); float fres = pow(1.0 - max(dot(N, V), 0.0), 2.5);
  float spec = pow(max(dot(N, normalize(L + V)), 0.0), 48.0); vec3 base = pal(vU * 2.6 - uTime * 0.04 + uHue);
  vec3 col = base * diff * 1.25 + mix(base, uRim, 0.35) * fres * uRimAmt + vec3(1.0) * spec * uSpec;
  col = mix(col, uEdge, clamp(fres * uEdgeAmt, 0.0, 1.0));   // v4.4.0: ink edge on white (amount 0 in dark)
  gl_FragColor = vec4(mix(uFade, col * uIntensity, smoothstep(0.3, 1.1, vD)), 1.0);   // surfaces right at the camera fade out to the page colour (black in dark)
  #include <colorspace_fragment>
}`;
const FRAG_SHELL = PAL + `uniform float uTime, uAlpha, uHue; varying float vU; varying vec3 vN; varying vec3 vV; varying float vD;
void main() { float f = pow(max(dot(normalize(vN), normalize(vV)), 0.0), 2.0);
  gl_FragColor = vec4(pal(vU * 2.6 - uTime * 0.04 + uHue) * f * uAlpha * smoothstep(0.3, 1.1, vD), 1.0);
  #include <colorspace_fragment>
}`;

// v4.4.0 colour schemes. Dark is the v4 look (every value equals the v4.4 literal). Light follows prefers-color-scheme
// (spec ui-direction-standalone-v4.4-light.md, section 5): a glossy solid B on white with an ink edge, no glow shells, a faint lilac halo.
const THEMES = {
  dark: { clear: 0x05061a, clearHex: '#05061a', fade: 0x000000, rimAmt: 0.45, spec: 0.36, edge: 0x1b0f5c, edgeAmt: 0.0, intensity: 1.0,
          shells: true, haloBlend: THREE.AdditiveBlending, haloMax: 0.18,
          dustLimited: false, dustBlend: THREE.AdditiveBlending, dustOpacity: 1.0, dustTint: 0xffffff, nebula: true },
  light: { clear: 0xf7f8fc, clearHex: '#f7f8fc', fade: 0xf7f8fc, rimAmt: 0.20, spec: 0.30, edge: 0x1b0f5c, edgeAmt: 0.45, intensity: 1.0,
           shells: false, haloBlend: THREE.NormalBlending, haloMax: 0.10,
           dustLimited: true, dustBlend: THREE.NormalBlending, dustOpacity: 0.28, dustTint: 0x4b3fb0, nebula: false },
};

// Home camera path (spec 7.8). Rows 1 to 3 follow the B: their x values move with the B's x (reference x 2.2).
const KEYS = [  // C, camera position, look-at, B-follow weight
  [0.00, [0, 0, 7], [0, 0, 0], 0],
  [0.10, [1.5, 0.5, 4.2], [2.27, 0.80, 0], 1],
  [0.20, [2.27, 0.80, 1.6], [2.27, 0.80, -5], 1],
  [0.26, [2.27, 0.80, -1.2], [1.9, 0.8, -7], 1],
  [0.45, [0.6, 0.3, -12], [0.3, 0.1, -18], 0],
  [0.70, [-0.6, -0.2, -28], [-0.4, 0, -34], 0],
  [1.00, [0, 0, -48], [0, 0, -54], 0],
];
const B_REF_X = 2.2;
const HUE = { index: 0, marketing: 0.10, web: 0.0, social: 0.5, photo: 0.75, crm: 0.25, contact: 0.6, '404': 0.4 };

// Screen placement of the B centre (fx, fy as fractions of the viewport, from the top-left), depth z, scale s.
// Camera fov 40 at (0, 0, 7). Wide = 1024 and up; mid = 768 to 1023; phone = below 768.
const PLACE = {
  home: {
    wide: { fx: 0.77, fy: 0.48, z: 0, s: 1.45 },
    mid: { fx: 0.81, fy: 0.32, z: 0, s: 1.3 },
    phone: { fx: 0.5, fy: 0.294, z: 0, s: 1.0 },
  },
  inner: {
    wide: { fx: 0.833, fy: 0.225, z: -1.5, s: 0.55 },
    mid: { fx: 0.5, fy: 0.2, z: -1.5, s: 0.55 },
    phone: { fx: 0.5, fy: 0.193, z: -1.5, s: 0.55 },
  },
};
const TAN = Math.tan((40 * Math.PI) / 360);

function radialTexture(size, stops) {
  const c = document.createElement('canvas');
  c.width = c.height = size;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(size / 2, size / 2, 0, size / 2, size / 2, size / 2);
  stops.forEach(([o, col]) => grd.addColorStop(o, col));
  g.fillStyle = grd;
  g.fillRect(0, 0, size, size);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function placement(page, w, h) {
  const bucket = w >= 1024 ? 'wide' : w >= 768 ? 'mid' : 'phone';
  const set = PLACE[page === 'index' ? 'home' : 'inner'][bucket];
  const d = 7 - set.z;
  const halfH = d * TAN;
  const halfW = halfH * (w / h);
  return {
    p: [(set.fx - 0.5) * 2 * halfW, (0.5 - set.fy) * 2 * halfH, set.z],
    s: set.s,
  };
}

const smooth = (t) => t * t * (3 - 2 * t);

let current = null;

export async function startUniverse({ tier, page }) {
  if (current) return current;
  const root = document.documentElement;
  const full = tier === 'full';
  const home = page === 'index';
  const progress = window.b4.progress;
  const params = new URLSearchParams(location.search);
  const debugFps = params.get('debug') === 'fps';
  const adapt = params.get('adapt') !== '0';
  const canvas = document.createElement('canvas');
  canvas.className = 'universe';
  canvas.setAttribute('aria-hidden', 'true');

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: !full, alpha: false, powerPreference: 'high-performance' });
  } catch (e) { return null; }
  document.body.insertBefore(canvas, document.body.firstChild);
  const CLEAR_DIRECT = 0x05061a;                                             // sRGB hex, direct render
  renderer.setClearColor(CLEAR_DIRECT, 1);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NoToneMapping;
  let dprCap = full ? 1.5 : 1.25;
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, dprCap));
  renderer.setSize(window.innerWidth, window.innerHeight, false);

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(40, window.innerWidth / window.innerHeight, 0.05, 120);
  camera.position.set(0, 0, 7);

  const uniforms = {
    uTime: { value: 0 }, uC0: { value: new THREE.Color('#0022cc') }, uC1: { value: new THREE.Color('#7b00ff') },
    uC2: { value: new THREE.Color('#ff2bd6') }, uC3: { value: new THREE.Color('#e60000') },
    uRim: { value: new THREE.Color('#3ad1ff') }, uIntensity: { value: 1.0 }, uHue: { value: HUE[page] ?? 0 },
    uFade: { value: new THREE.Color(0x000000) }, uEdge: { value: new THREE.Color(0x1b0f5c) },
    uEdgeAmt: { value: 0 }, uRimAmt: { value: 0.45 }, uSpec: { value: 0.36 },
  };
  const ribbonMat = new THREE.ShaderMaterial({ uniforms, vertexShader: VERT, fragmentShader: FRAG_RIBBON });
  const shellMat = new THREE.ShaderMaterial({
    uniforms: { ...uniforms, uAlpha: { value: 0.55 } }, vertexShader: VERT, fragmentShader: FRAG_SHELL,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  });

  const curves = {
    ribbon: new THREE.CatmullRomCurve3(STROKES.ribbon.map((p) => new THREE.Vector3(...p)), false, 'centripetal', 0.5),
    stem: new THREE.CatmullRomCurve3(STROKES.stem.map((p) => new THREE.Vector3(...p)), false, 'centripetal', 0.5),
  };
  const L = full
    ? { rib: [600, 16], stem: [160, 16], shell: [300, 12] }
    : { rib: [300, 10], stem: [80, 10], shell: [200, 8] };
  const bGroup = new THREE.Group();
  const ribbonMesh = new THREE.Mesh(ribbonGeometry(curves.ribbon, { segments: L.rib[0], radial: L.rib[1], R: 0.13, flat: 0.32, twist: Math.PI * 2.5 }), ribbonMat);
  const stemMesh = new THREE.Mesh(ribbonGeometry(curves.stem, { segments: L.stem[0], radial: L.stem[1], R: 0.12, flat: 0.32, twist: Math.PI * 0.5 }), ribbonMat);
  const ribbonShell = new THREE.Mesh(ribbonGeometry(curves.ribbon, { segments: L.shell[0], radial: L.shell[1], R: 0.14, flat: 0.8 }), shellMat);
  const stemShell = new THREE.Mesh(ribbonGeometry(curves.stem, { segments: L.shell[0] / 2, radial: L.shell[1], R: 0.13, flat: 0.8 }), shellMat);
  ribbonMesh.renderOrder = 1; stemMesh.renderOrder = 1;
  ribbonShell.renderOrder = 2; stemShell.renderOrder = 2;
  // shell visibility is set by applyTheme (below): on in dark on every tier, as before
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({
    map: radialTexture(128, [[0, 'rgba(255,255,255,1)'], [1, 'rgba(255,255,255,0)']]),
    color: 0x7b00ff, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0.18, transparent: true,
  }));
  halo.scale.set(3, 3, 1);
  halo.position.set(0, 0, -0.4);
  bGroup.add(ribbonMesh, stemMesh, ribbonShell, stemShell, halo);
  scene.add(bGroup);

  // dust and nebula (spec 7.6; nebula kept faint so the hero copy sits on the dark void)
  const count = home ? (full ? 6000 : 1200) : (full ? 3000 : 800);
  const dustPos = new Float32Array(count * 3);
  const dustCol = new Float32Array(count * 3);
  const palette = [[0.79, 0.82, 1.0], [0.48, 0.0, 1.0], [1.0, 0.17, 0.84], [0.9, 0.0, 0.0]];
  const zRange = home ? [-60, 9] : [-20, 6];
  for (let i = 0; i < count; i++) {
    dustPos[i * 3] = (Math.random() * 28) - 14;
    dustPos[i * 3 + 1] = (Math.random() * 16) - 8;
    dustPos[i * 3 + 2] = zRange[0] + Math.random() * (zRange[1] - zRange[0]);
    const r = Math.random();
    const pc = r < 0.7 ? palette[0] : r < 0.85 ? palette[1] : r < 0.95 ? palette[2] : palette[3];
    dustCol[i * 3] = pc[0]; dustCol[i * 3 + 1] = pc[1]; dustCol[i * 3 + 2] = pc[2];
  }
  const dustGeo = new THREE.BufferGeometry();
  dustGeo.setAttribute('position', new THREE.BufferAttribute(dustPos, 3));
  dustGeo.setAttribute('color', new THREE.BufferAttribute(dustCol, 3));
  const dustMat = new THREE.PointsMaterial({
    size: 0.045, sizeAttenuation: true, map: radialTexture(64, [[0, '#fff'], [1, 'rgba(255,255,255,0)']]),
    vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  });
  const dust = new THREE.Points(dustGeo, dustMat);
  scene.add(dust);
  const nebulaTex = radialTexture(128, [[0, 'rgba(255,255,255,1)'], [1, 'rgba(255,255,255,0)']]);
  const nebulae = [];
  [[0x0022cc, -6, 3, -30, 14], [0x7b00ff, 8, -4, -40, 16], [0xe60000, 2, 6, -55, 12]].forEach(([col, x, y, z, s]) => {
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: nebulaTex, color: col, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0.05, transparent: true }));
    sp.position.set(x, y, z);
    sp.scale.set(s, s, 1);
    scene.add(sp);
    nebulae.push(sp);
  });

  // bloom (full only). BLOOM_ON is false (since v4.1.0): with the EffectComposer the whole frame washes to a
  // periwinkle (about #262a5a) in the tests, while the direct render stays at #05061a. Direct render is used.
  const BLOOM_ON = false;
  let composer = null;
  let bloomOn = false;
  if (full && BLOOM_ON) {
    try {
      const [{ EffectComposer }, { RenderPass }, { UnrealBloomPass }, { OutputPass }] = await Promise.all([
        import('three/addons/postprocessing/EffectComposer.js'),
        import('three/addons/postprocessing/RenderPass.js'),
        import('three/addons/postprocessing/UnrealBloomPass.js'),
        import('three/addons/postprocessing/OutputPass.js'),
      ]);
      const size = renderer.getDrawingBufferSize(new THREE.Vector2());
      const rt = new THREE.WebGLRenderTarget(size.x, size.y, { type: THREE.HalfFloatType, samples: 4 });
      composer = new EffectComposer(renderer, rt);
      composer.addPass(new RenderPass(scene, camera));
      composer.addPass(new UnrealBloomPass(new THREE.Vector2(size.x / 2, size.y / 2), 0.55, 0.4, 0.82));
      composer.addPass(new OutputPass());
      bloomOn = true;
    } catch (e) { composer = null; }
    if (!composer) { ribbonShell.visible = stemShell.visible = true; }
  }
  if (!composer) { ribbonShell.visible = stemShell.visible = true; }

  // placement and resize
  const B = { cur: placement(page, window.innerWidth, window.innerHeight) };
  const applyPlacement = () => {
    B.cur = placement(page, window.innerWidth, window.innerHeight);
    bGroup.position.set(...B.cur.p);
    bGroup.scale.setScalar(B.cur.s);
  };
  applyPlacement();

  // teardown bookkeeping (item 16): every listener is registered through on() and removed by stop()
  let dead = false;
  const undo = [];
  const on = (target, type, fn, opts) => { target.addEventListener(type, fn, opts); undo.push(() => target.removeEventListener(type, fn, opts)); };

  // colour scheme: follows prefers-color-scheme live, through the same listener list as everything else (no reload, no storage)
  let shellsWanted = true;   // dark: shells on (the composer is off, so they were always on)
  let haloMax = THEMES.dark.haloMax;
  let currentTheme = 'dark';
  const applyTheme = (name) => {
    const t = THEMES[name]; currentTheme = name;
    renderer.setClearColor(t.clear, 1);
    uniforms.uFade.value.set(t.fade); uniforms.uEdge.value.set(t.edge);
    uniforms.uEdgeAmt.value = t.edgeAmt; uniforms.uRimAmt.value = t.rimAmt; uniforms.uSpec.value = t.spec; uniforms.uIntensity.value = t.intensity;
    ribbonShell.visible = stemShell.visible = shellsWanted && t.shells;
    halo.material.blending = t.haloBlend; halo.material.needsUpdate = true; haloMax = t.haloMax;
    dust.visible = !t.dustLimited || (home && full);
    dustMat.blending = t.dustBlend; dustMat.opacity = t.dustOpacity; dustMat.color.set(t.dustTint); dustMat.needsUpdate = true;
    nebulae.forEach((sp) => { sp.visible = t.nebula; });
    if (window.b4) { window.b4.theme = name; window.b4.clear = t.clearHex; }   // read-only hooks for the tests
  };
  const schemeMq = matchMedia('(prefers-color-scheme: light)');
  applyTheme(schemeMq.matches ? 'light' : 'dark');
  on(schemeMq, 'change', (e) => applyTheme(e.matches ? 'light' : 'dark'));
  let rt = 0;
  const resize = () => {
    const w = window.innerWidth; const h = window.innerHeight;
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    renderer.setSize(w, h, false);
    if (composer) composer.setSize(w, h);
    applyPlacement();
  };
  on(window, 'resize', () => { clearTimeout(rt); rt = setTimeout(resize, 150); }, { passive: true });

  // pointer parallax (fine pointers only)
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  let px = 0; let py = 0; let tpx = 0; let tpy = 0;
  if (fine) on(window, 'pointermove', (e) => { tpx = (e.clientX / window.innerWidth) * 2 - 1; tpy = (e.clientY / window.innerHeight) * 2 - 1; }, { passive: true });

  // zones and visibility
  const zones = Array.from(document.querySelectorAll('[data-universe-zone]'));
  const inZone = new Set();
  const io = new IntersectionObserver((es) => { es.forEach((e) => { if (e.isIntersecting) inZone.add(e.target); else inZone.delete(e.target); }); });
  zones.forEach((z) => io.observe(z));
  if (!zones.length) inZone.add(canvas);
  let running = false;
  let ready = false;
  const shouldRun = () => document.visibilityState === 'visible' && inZone.size > 0 && !root.classList.contains('motion-off');

  // adaptive quality (spec 7.10): 60-frame means; bloom off, DPR 1, fewer dust, stop
  let step = 0; let samples = 0; let acc = 0; let frames = 0; let lastT = -1; let lastMs = -1;
  let fpsEl = null; let fpsT = 0; let fpsN = 0;
  if (debugFps) {
    fpsEl = document.createElement('div');
    fpsEl.style.cssText = 'position:fixed;top:4px;right:4px;z-index:200;font:12px monospace;color:#fff;background:#000a;padding:2px 6px';
    document.body.appendChild(fpsEl);
  }
  const degrade = () => {
    step += 1;
    if (step === 1 && composer) { composer = null; bloomOn = false; ribbonShell.visible = stemShell.visible = shellsWanted && THEMES[currentTheme].shells; }
    else if (step === 2) { dprCap = 1; renderer.setPixelRatio(1); }
    else if (step === 3) { dustGeo.setDrawRange(0, Math.min(1200, count)); }
    else if (step >= 4) { stop(true); return; }
    samples = 0; acc = 0;
  };

  const sync = () => {
    if (dead) return;
    const want = shouldRun();
    if (want && !running) {
      running = true;
      frames = 0; samples = 0; acc = 0; lastT = -1; lastMs = -1;   // timing restarts: no false slow frame
      renderer.setAnimationLoop(frame);
    }
    if (!want && running) { running = false; renderer.setAnimationLoop(null); }
    canvas.classList.toggle('is-on', running && ready);
  };
  on(document, 'visibilitychange', sync);
  const syncTimer = setInterval(sync, 250);

  // per-frame scratch (reused, no allocation in the loop)
  const tp = new THREE.Vector3(); const tl = new THREE.Vector3(); const hp = new THREE.Vector3();
  let spin = 0; let lastScrollY = window.scrollY; let smoothVel = 0; let clock = 0;
  function frame(now) {
    if (dead) return;
    if (lastT < 0) { lastT = now; lastMs = now; }
    const dt = Math.min((now - lastT) / 1000, 1 / 20);
    lastT = now;
    clock += dt;
    uniforms.uTime.value = clock;
    const Uh = progress.Uh; const Uf = progress.Uf;
    const k = 1 - Math.exp(-dt * 5);
    px += (tpx - px) * (1 - Math.exp(-dt * 4));
    py += (tpy - py) * (1 - Math.exp(-dt * 4));
    let baseY;
    if (home && full) {
      // camera follows the B's upper loop; rows 1 to 3 move with the B when its x changes
      const C = 0.2 * Uh + 0.8 * Uf;
      const dx = B.cur.p[0] - B_REF_X;
      let i = 0;
      while (i < KEYS.length - 2 && C > KEYS[i + 1][0]) i += 1;
      const a = KEYS[i]; const b = KEYS[i + 1];
      const s = smooth(Math.max(0, Math.min(1, (C - a[0]) / (b[0] - a[0]))));
      tp.set(
        a[1][0] + (b[1][0] - a[1][0]) * s + dx * (a[3] + (b[3] - a[3]) * s),
        a[1][1] + (b[1][1] - a[1][1]) * s,
        a[1][2] + (b[1][2] - a[1][2]) * s,
      );
      tl.set(
        a[2][0] + (b[2][0] - a[2][0]) * s + dx * (a[3] + (b[3] - a[3]) * s),
        a[2][1] + (b[2][1] - a[2][1]) * s,
        a[2][2] + (b[2][2] - a[2][2]) * s,
      );
      tp.x += px * 0.25; tp.y -= py * 0.15;
      camera.position.lerp(tp, k);
      camera.lookAt(tl);
      baseY = -0.25 * (1 - Math.min(1, C / 0.2));
    } else {
      camera.position.set(px * 0.25, -py * 0.15, 7);
      camera.lookAt(0, 0, 0);
      baseY = Uh * Math.PI * 0.5;
    }
    // scroll spin decays; pointer adds a little yaw and tilt (fine pointers only)
    const vel = (window.scrollY - lastScrollY) / Math.max(dt, 1e-3);
    lastScrollY = window.scrollY;
    smoothVel += (vel - smoothVel) * (1 - Math.exp(-dt * 6));
    spin += vel * 0.0004 * dt;
    spin *= Math.exp(-dt * 2.5);
    bGroup.rotation.y = baseY + px * 0.35 + spin;
    bGroup.rotation.x = -py * 0.2;
    bGroup.rotation.z = Math.sin(clock * 0.4) * 0.03;
    bGroup.position.y = B.cur.p[1] + Math.sin(clock * 0.6) * 0.05 + (home ? 0 : Uh * 1.2);
    dust.rotation.z = clock * 0.01;
    dust.position.x = -px * 0.3;
    dust.position.y = py * 0.2;
    // streaks: dust points grow with scroll speed (flight feel)
    dustMat.size = 0.045 * (1 + Math.min(2.5, Math.abs(smoothVel) / 900));
    // the halo fades out as the camera flies up to it, so it never fills the screen with a lilac wash
    halo.getWorldPosition(hp);
    const dh = Math.min(1, Math.max(0, (camera.position.distanceTo(hp) - 1.5) / 3.5));
    halo.material.opacity = haloMax * dh * dh * (3 - 2 * dh);
    // Composer path: the clear colour must be linear, because OutputPass encodes the frame to sRGB once.
    // The sRGB hex was encoded twice and washed the whole screen (measured in v4.1 tests).
    if (composer && bloomOn) composer.render(); else renderer.render(scene, camera);
    if (!ready) { ready = true; root.classList.add('is-poster-hidden'); sync(); }
    // measure
    const ms = now - lastMs; lastMs = now;
    if (frames > 2) { acc += ms; samples += 1; if (samples === 60) { if (adapt && acc / 60 > 20) degrade(); else { samples = 0; acc = 0; } } }
    frames += 1;
    if (fpsEl) {
      fpsN += 1;
      if (now - fpsT >= 1000) { fpsEl.textContent = fpsN + ' fps (' + tier + ', step ' + step + ')'; fpsN = 0; fpsT = now; }
    }
  }

  function stop(fallback) {
    if (dead) return;
    dead = true;
    running = false;
    clearInterval(syncTimer);
    clearTimeout(rt);
    undo.forEach((f) => f());
    io.disconnect();
    try { renderer.setAnimationLoop(null); } catch (e) { /* ignore */ }
    canvas.remove();
    try { renderer.dispose(); } catch (e) { /* ignore */ }
    root.classList.remove('is-poster-hidden');   // the CSS poster returns
    if (fallback) root.dataset.tier = 'flat';
    if (current && current.instance === handle) current = null;
  }
  canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); stop(true); }, false);
  const handle = { instance: null, stop: () => stop(false) };
  handle.instance = handle;
  current = handle;
  sync();
  return handle;
}

// Pause motion (spec 8.6): the universe stops, the poster returns.
export function stopUniverse() {
  if (current) current.stop();
  current = null;
}
