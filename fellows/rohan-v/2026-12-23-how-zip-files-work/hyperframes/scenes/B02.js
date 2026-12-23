// B02 · copy: the second and third choruses fold into short notes that point back to the text they repeat (the two longest
// copies zipfiles.py found: 235 characters from 434 back, and 235 from 351 back).
import { base, wall, box, mixHex, CREAM, ORANGE, GREY } from "./_zip.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data;
  const g = new THREE.Group(); scene.add(g); const W = wall(K, g, d, P);
  const M = [0, 1, 2].map((k) => W.mid(k)), ex = W.W / 2;
  const chip = [1, 2].map((k) => { const b = new THREE.Group(); for (let i = 0; i < 3; i++) { const q = box(K, 0.3, 0.3, 0.3, ORANGE, 0, 0.8); q.position.x = (i - 1) * 0.38; b.add(q); } b.position.set(0, M[k].y, 0.25); g.add(b); return b; });
  const arc = (a, b, off) => { const m = K.tubeN([[0.75, a, 0.3], [ex + off, a - 0.0, 0.7], [ex + off + 0.35, (a + b) / 2, 0.8], [ex + off, b, 0.7], [ex - 0.5, b, 0.3]], 0.035, ORANGE, 0.95, 240, 10); g.add(m); return m; };
  const a1 = arc(M[1].y, M[0].y, 0.15), a2 = arc(M[2].y, M[1].y, 0.15);
  return function renderAt(t) {
    const a0 = K.prog(t, 0.1, 0.8), src = K.prog(t, c.back - 0.2, 0.7), ag = K.prog(t, c.again - 0.4, 0.6), f1 = K.prog(t, c.note - 0.5, 1.2, K.ease.inOut), go = K.prog(t, c.go - 0.2, 1.5, K.ease.inOut),
      cp = K.prog(t, c.copy - 0.2, 0.8), f2 = K.prog(t, c.copy + 0.5, 1.2, K.ease.inOut), g2 = K.prog(t, c.copy + 1.2, 1.2, K.ease.inOut);
    const F = [0, f1, f2];
    W.set((q) => {
      if (q.ch < 1) { const s = q.ch === 0; return { s: a0, z: s ? 0.14 * src + 0.1 * cp * Math.max(0, Math.sin(t * 5 - q.i * 0.03)) : 0, c: s ? mixHex(CREAM, ORANGE, 0.25 * src + 0.75 * cp) : mixHex(CREAM, GREY, 0.7 * src) }; }
      const f = F[q.ch], on = q.ch === 1 ? ag : K.prog(t, c.copy, 0.6);
      return { x: q.x * (1 - f), y: q.y + (M[q.ch].y - q.y) * f, z: 0.25 * f + 0.14 * on, s: a0 * (1 - 0.97 * f), c: mixHex(CREAM, ORANGE, on) };
    });
    chip.forEach((b, i) => { const f = K.clamp((F[i + 1] - 0.6) / 0.4), by = i ? 0 : K.prog(t, c.bytes - 0.3, 0.6, K.ease.back) - K.prog(t, c.bytes + 0.6, 0.6); b.visible = f > 0.01; b.scale.setScalar(Math.max(0.001, f * (1 + 0.35 * by))); b.children.forEach((q) => { q.material.opacity = f; }); });
    K.drawTube(a1, go); K.drawTube(a2, g2);
    g.rotation.y = -0.26 + 0.14 * (t / D); g.rotation.x = -0.1; g.position.x = P ? -0.3 : -0.35;
    const u = t / D;
    cam.position.set(0, 0.1, (P ? 9.7 : 11.9) - 0.6 * u); cam.lookAt(0, 0, 0);
    g.updateMatrixWorld(true);
    K.pin("p-note", new THREE.Vector3(P ? -1.75 : -1.4, M[1].y, 0.3).applyMatrix4(g.matrixWorld), cam, env, K.clamp((f1 - 0.7) / 0.3));
    dust(t); r.render(scene, cam);
  };
}
