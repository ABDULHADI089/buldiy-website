# Vendored libraries (no build step)
| Library | Version | Files | Licence |
|---|---|---|---|
| three.js | 0.187.0 (npm "three") | three/three.module.min.js (three.module.js bundled + minified with esbuild), three/addons/* (unmodified examples/jsm files: EffectComposer, RenderPass, UnrealBloomPass, OutputPass, ShaderPass, MaskPass, Pass, CopyShader, LuminosityHighPassShader, OutputShader, SVGLoader) | MIT, three/LICENSE |
| GSAP + ScrollTrigger | 3.15.1 (npm "gsap") | gsap/gsap.min.js, gsap/ScrollTrigger.min.js | GreenSock Standard "No Charge" License, gsap/LICENSE.txt |
| Lenis | 1.3.31 (npm "lenis") | lenis/lenis.min.js, lenis/lenis.css | MIT, lenis/LICENSE |
Addons import "three": use an import map `{"imports":{"three":"./vendor/three/three.module.min.js","three/addons/":"./vendor/three/addons/"}}`.
