// B01 · one stream: the owner's instructions, the email and the question as three sheets of tiles (one per word piece, real counts);
// then every tile joins one winding line and the colours fade out: the model has no wall between them.
import { base, cells, mixHex, BLUE, PAPER, LILAC } from "./_inj.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, [n0, n1, n2] = env.data.n, N = n0 + n1 + n2;
  const g = new THREE.Group(); scene.add(g);
  const TW = 0.17, C = cells(K, g, N, TW, 0.115, 0.05), R = K.rng(5);
  const sheet = (i) => i < n0 ? [0, i, 9] : i < n0 + n1 ? [1, i - n0, 9] : [2, i - n0 - n1, 7];
  const SX = P ? 2.5 : 1.98, X = P ? [-2.45, 0.35, 2.75] : [-SX, 0, SX], top = P ? 0.85 : 0.9;
  const from = Array.from({ length: N }, (_, i) => { const [s, k, per] = sheet(i); return { s, x: X[s] + (k % per - (per - 1) / 2) * 0.195, y: top - Math.floor(k / per) * 0.185 }; });
  const W = P ? 5.9 : 4.9, ROWS = 5, GY = P ? 0.56 : 0.66, rad = GY / 2, L = ROWS * W + (ROWS - 1) * Math.PI * rad;
  const at = (s) => { let y = (ROWS - 1) / 2 * GY, dir = 1; for (let k = 0; k < ROWS; k++) {
    if (s <= W || k === ROWS - 1) return { x: dir * (s - W / 2), y, a: 0 }; s -= W;
    const arc = Math.PI * rad; if (s <= arc) { const a = s / rad; return { x: dir * (W / 2 + Math.sin(a) * rad), y: y - rad + Math.cos(a) * rad, a: -dir * a }; } s -= arc; y -= GY; dir = -dir; } };
  const to = Array.from({ length: N }, (_, i) => at((i + 0.5) / N * L)), jit = from.map(() => R());
  return function renderAt(t) {
    const show = [c.instr - 0.3, c.email - 0.2, c.question - 0.2], u = t / D, same = K.prog(t, c.nothing - 0.2, 1.4, K.ease.inOut), head = K.clamp((t - c.stream) / Math.max(1, c.nothing - c.stream)) * 1.15;
    C.set((i) => {
      const f = from[i], q = to[i], a = K.prog(t, show[f.s] + 0.25 * jit[i], 0.5), m = K.prog(t, c.stream - 0.7 + 0.9 * (i / N) + 0.15 * jit[i], 0.9, K.ease.inOut);
      const pulse = m > 0.99 ? Math.max(0, 1 - Math.abs(i / N - head) * 16) : 0, col = f.s === 1 ? PAPER : BLUE;
      return { x: K.lerp(f.x, q.x, m), y: K.lerp(f.y, q.y, m), z: 0.9 * (1 - a) + Math.sin(Math.PI * m) * (0.5 + 0.5 * jit[i]) + 0.05 * Math.sin(t * 1.6 + i * 0.35) * m + 0.16 * pulse, rz: q.a * m, s: a * (1 + 0.25 * pulse), c: mixHex(col, LILAC, 0.92 * same) };
    });
    g.rotation.y = -0.16 + 0.3 * u; g.rotation.x = -0.12;
    cam.position.set(0, 0.1, (P ? 9.2 : 9.8) - 0.5 * u); cam.lookAt(0, 0, 0);
    g.updateMatrixWorld(true);
    const off = 1 - K.prog(t, c.stream - 0.8, 0.4);
    X.forEach((x, k) => K.pin("p-" + k, new THREE.Vector3(x, top + (P ? 0.42 : 0.36), 0).applyMatrix4(g.matrixWorld), cam, env, off * K.prog(t, show[k], 0.5)));
    dust(t); r.render(scene, cam);
  };
}
