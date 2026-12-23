// B03 · the scan: a pulse steps down the rows, the columns listen, the untouched map is subtracted, and the finger is a hill
// (touchscreen.py's one_finger map, noise included).
import { base, tilt, bar, wire, outline, signalMap, S, cx, ry, TEAL, VIOLET } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, map = env.data.map;
  const T = tilt(K, scene, P); outline(K, T.g).g.position.z = -0.02;
  const M = signalMap(K, T.g, map, 1.7);
  const pulse = bar(K, 15 * S, S * 0.9, 0.05, TEAL, 0, 1.8); T.g.add(pulse);
  const lis = []; for (let i = 0; i < 15; i++) { const b = wire(K, S * 0.16, 32 * S, VIOLET, 0); b.position.set(cx(i), 0, 0.36); T.g.add(b); lis.push(b); }
  return function renderAt(t) {
    const a0 = K.prog(t, 0.2, 0.8), sub = K.prog(t, c.compare, 0.9, K.ease.inOut), hill = K.prog(t, c.hill - 0.5, 0.9, K.ease.back);
    // sweep position in rows (from the far end): one slow pass, then quick repeats
    const slow = K.clamp((t - c.send) / Math.max(0.5, c.compare - c.send)), fast = Math.max(0, t - c.again + 0.1) / 0.42;
    const q = t < c.send ? -1 : t < c.compare ? slow * 32 : t < c.again - 0.1 ? -1 : (fast % 1) * 32;
    const rr = 31 - q;
    pulse.position.set(0, ry(rr), 0.22); pulse.material.opacity = q >= 0 ? 0.9 : 0;
    const ls = K.prog(t, c.listen - 0.2, 0.4) * (1 - K.prog(t, c.compare - 0.2, 0.5));
    const lf = t > c.again - 0.1 ? 0.35 : 0;
    lis.forEach((b, i) => { b.material.opacity = Math.max(0.75 * ls * (0.6 + 0.4 * Math.sin(t * 9 + i)), lf); });
    M.set((row, k) => {
      const seen = t >= c.compare ? 1 : K.clamp(row - rr + 0.5);
      return a0 * (0.16 * seen * (1 - sub) + map[row][k] * hill);
    }, (row) => (q >= 0 ? Math.exp(-Math.pow((row - rr) / 1.1, 2)) : 0) + (t < c.compare ? 0.35 * K.clamp(row - rr + 0.5) * (q >= 0 ? 1 : 0) : 0.35 * (1 - sub) * (t < c.again ? 1 : 0)));
    const u = t / D;
    cam.position.set(-0.4 + 0.8 * u, 0.7, (P ? 10.0 : 10.4) - 1.2 * u); cam.lookAt(0.1, 0.1, 0);
    dust(t); r.render(scene, cam);
  };
}
