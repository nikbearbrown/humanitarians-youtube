// B04 · nothing lost: the 1,228-byte song folds into a 537-byte block (drawn to scale: one cube per byte), then unfolds into
// exactly the same wall.
import { base, wall, box, mixHex, CREAM, MINT, ORANGE } from "./_zip.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data;
  const g = new THREE.Group(); scene.add(g); const W = wall(K, g, d, P), n = d.zip, nc = P ? 36 : 28, s = 0.105, nr = Math.ceil(n / nc);
  const NC = W.cells.length;
  const home = (k) => { const j = Math.floor((k / NC) * n); return [((j % nc) - (nc - 1) / 2) * s, ((nr - 1) / 2 - Math.floor(j / nc)) * s]; };
  const fr = K.frameRect(nc * s + 0.16, nr * s + 0.16, 0.025, MINT, 0); g.add(fr);
  return function renderAt(t) {
    const a0 = K.prog(t, 0.1, 0.8);
    W.set((q, k) => {
      const dl = 0.7 * (k / NC), f = K.prog(t, c.to - 0.9 + dl, 0.9, K.ease.inOut), b = K.prog(t, c.unzip - 0.1 + dl * 1.6, 1.0, K.ease.inOut), p = f * (1 - b), h = home(k), ok = K.prog(t, c.same - 0.6 + q.r * 0.03, 0.3);
      return { x: q.x + (h[0] - q.x) * p, y: q.y + (h[1] - q.y) * p, z: 0.9 * Math.sin(Math.PI * p) * (p > 0 && p < 1 ? 1 : 0), s: a0 * (1 - 0.12 * p), c: p > 0.02 ? mixHex(CREAM, MINT, p) : mixHex(q.ch >= 0 ? ORANGE : CREAM, MINT, ok * (0.45 + 0.55 * Math.exp(-Math.pow((t - c.same + 0.2 - q.r * 0.03) / 0.35, 2)))) };
    });
    const z = K.prog(t, c.to + 0.6, 0.6) * (1 - K.prog(t, c.unzip - 0.2, 0.5)); fr.children.forEach((q) => { q.material.opacity = 0.8 * z; }); fr.visible = z > 0.01;
    g.rotation.y = -0.2 + 0.26 * (t / D); g.rotation.x = -0.1;
    const u = t / D;
    cam.position.set(0, 0.1, (P ? 9.3 : 11.6) - 0.5 * u); cam.lookAt(0, 0, 0);
    g.updateMatrixWorld(true);
    K.pin("p-zip", new THREE.Vector3(0, nr * s / 2 + 0.42, 0).applyMatrix4(g.matrixWorld), cam, env, z);
    dust(t); r.render(scene, cam);
  };
}
