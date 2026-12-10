// B02 · data: qr.py's fill order. Data modules start flat; a head snakes through the grid two columns at a time from
// the bottom-right corner and every module it passes takes its bit: data codewords white, spare (error-correction)
// codewords green. Function modules stay in their part colours, dimmed.
import { COL, KCOL, stage, code, paint, orbit } from "./_qr.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 12 });
  const c = env.cue, D = env.D, g = env.data.code, order = env.data.order;
  const Q = code(K, scene, g);
  const idx = {}; order.forEach((o, i) => { idx[o[0] * g.n + o[1]] = i; });
  const N = order.length;
  const head = K.glow(0xffffff, 1.3, 0); scene.add(head);
  const tr = K.trail(36, 0x4fd1ff, 0.95); scene.add(tr);
  const t0 = c.two - 0.4, t1 = Math.max(c.header + 0.6, D - 1.6);
  return function renderAt(t) {
    const k = N * K.prog(t, t0, t1 - t0, (x) => x);
    paint(K, Q, g.M, (rr, cc, d, b) => {
      const kd = g.K[rr][cc];
      if (kd !== 7) return { h: b.h * (d ? 0.8 : 1), color: d ? K.mix(KCOL[kd] || COL.ink, 0x0d1117, 0.45) : b.color };
      const i = idx[rr * g.n + cc];
      const p = K.clamp(k - i, 0, 6) / 6;
      if (p <= 0) return { h: 0.02, color: COL.flat };
      const cw = order[i][2];
      const col = cw < 0 ? COL.flat : cw < 44 ? COL.data : COL.green;
      return { h: d ? 0.02 + 0.14 * K.ease.back(p) : 0.025, color: d ? col : K.mix(COL.flat, cw < 44 ? 0x2a3038 : 0x173326, p) };
    });
    const ki = Math.min(Math.floor(k), N - 1);
    const live = k > 0.5 && k < N - 0.5;
    const pts = [];
    for (let j = Math.max(0, ki - 35); j <= ki; j++) { const p = Q.T.pos(order[j][0], order[j][1]); pts.push(new THREE.Vector3(p.x, p.y, 0.3)); }
    tr.userData.set(pts); tr.visible = live;
    const hp = Q.T.pos(order[ki][0], order[ki][1]);
    head.position.set(hp.x, hp.y, 0.35); head.material.opacity = live ? 0.95 : 0;
    orbit(K, cam, t, D, { dist: 12.6, spin0: -26, spin1: 10, tilt0: 30, tilt1: 26, portrait: env.portrait });
    dust(t);
    r.render(scene, cam);
  };
}
