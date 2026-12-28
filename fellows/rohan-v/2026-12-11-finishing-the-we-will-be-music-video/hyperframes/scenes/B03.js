// B03 · alignment: one Hindi/English line pair's words as boxes, each line on its own track scaled to its own span,
// placed at the aligned start/end times (work/alignment.json of the final project); a playhead sweeps each track at
// real speed and each word lights as it is sung.
import { base, GOLD, WHITE } from "./_ww.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, W = env.data.words;
  const len = P ? 9.0 : 7.9, OX = P ? 0 : 0.35, LY = [0.6, -0.7];
  const span = [0, 1].map((li) => { const ws = W.filter((w) => w.line === li); return [ws[0].s, ws[ws.length - 1].e]; });
  const X = (li, sec) => OX - len / 2 + ((sec - span[li][0]) / (span[li][1] - span[li][0])) * len;
  LY.forEach((y) => scene.add(K.tube([[OX - len / 2 - 0.2, y - 0.26, 0], [OX + len / 2 + 0.2, y - 0.26, 0]], 0.012, 0xffffff, 0.3)));
  const boxes = W.map((w, i) => {
    const b = K.glowBox(Math.max(0.12, X(w.line, w.e) - X(w.line, w.s) - 0.08), 0.32, 0.18, w.hi ? GOLD : WHITE, 0.25);
    const lane = LY[w.line];
    b.position.set((X(w.line, w.s) + X(w.line, w.e)) / 2, lane, 0); scene.add(b); return { b, w, i, lane };
  });
  const heads = LY.map((y) => { const h = K.slab(0.03, 0.9, GOLD, 0.0); h.position.set(-len / 2, y, 0.1); scene.add(h); return h; });
  return function renderAt(t) {
    const show = K.prog(t, c.voice - 0.3, 1.0);
    const sweepT = span[0][0] + (t - c.lineup) * 1.0;
    heads.forEach((h, li) => {
      h.position.x = X(li, K.clamp(sweepT, span[li][0], span[li][1]));
      h.material.opacity = 0.8 * K.prog(t, c.lineup - 0.2, 0.4) * (sweepT < span[li][0] ? 0.3 : 1);
    });
    boxes.forEach((o) => {
      const sung = sweepT >= o.w.s, now = sweepT >= o.w.s && sweepT <= o.w.e + 0.15;
      o.b.material.opacity = show * (0.35 + 0.65 * (sung ? 1 : 0));
      o.b.material.emissiveIntensity = 0.25 + (sung ? 0.9 : 0) + (now ? 1.6 : 0);
      o.b.scale.y = 1 + (now ? 0.35 : 0);
      K.pin("w" + o.i, new THREE.Vector3(o.b.position.x, o.lane + (o.w.hi ? 0.55 : -0.55), 0), cam, env, show * (0.45 + 0.55 * (sung ? 1 : 0)));
    });
    const u = t / D;
    cam.position.set(-0.4 + 0.8 * u, 0.5, P ? 10.4 : 9.6); cam.lookAt(0, -0.05, 0);
    dust(t); r.render(scene, cam);
  };
}
