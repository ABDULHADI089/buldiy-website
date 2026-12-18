// three/ribbon.js - v4.4.0 - 2026-12-18
// Twisted elliptical ribbon along a curve (spec 7.3). Generated geometry only: no downloaded models.
import * as THREE from 'three';

export function ribbonGeometry(curve, { segments, radial, R, flat = 0.45, twist = Math.PI * 1.5, taper = 0.06 }) {
  const frames = curve.computeFrenetFrames(segments, false);
  const pos = []; const nor = []; const aU = []; const index = [];
  const P = new THREE.Vector3(); const d = new THREE.Vector3(); const n = new THREE.Vector3();
  for (let i = 0; i <= segments; i++) {
    const u = i / segments;
    curve.getPointAt(u, P);
    const N = frames.normals[i]; const B = frames.binormals[i];
    const t = Math.max(0, Math.min(1, u / taper, (1 - u) / taper));
    const r = R * (0.25 + 0.75 * Math.sqrt(t));          // brush taper at both ends
    const phi = u * twist;                                // ribbon twist along the stroke
    const cp = Math.cos(phi); const sp = Math.sin(phi);
    for (let j = 0; j <= radial; j++) {
      const th = (j / radial) * Math.PI * 2; const c = Math.cos(th); const s = Math.sin(th);
      const ex = c; const ey = s * flat;                 // ellipse point
      const nx = c; const ny = s / flat;                 // ellipse normal
      const a = ex * cp - ey * sp; const b = ex * sp + ey * cp;
      const na = nx * cp - ny * sp; const nb = nx * sp + ny * cp;
      d.copy(N).multiplyScalar(a).addScaledVector(B, b);
      n.copy(N).multiplyScalar(na).addScaledVector(B, nb).normalize();
      pos.push(P.x + d.x * r, P.y + d.y * r, P.z + d.z * r);
      nor.push(n.x, n.y, n.z);
      aU.push(u);
    }
  }
  for (let i = 0; i < segments; i++) for (let j = 0; j < radial; j++) {
    const a = i * (radial + 1) + j; const b = (i + 1) * (radial + 1) + j;
    index.push(a, b, a + 1, b, b + 1, a + 1);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  g.setAttribute('aU', new THREE.Float32BufferAttribute(aU, 1));
  g.setIndex(index);
  return g;
}
