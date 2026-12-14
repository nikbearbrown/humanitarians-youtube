// B02 · the lyrics: all 99 sung lines in song order on a rising spiral, Hindi gold, English white.
import { base, GOLD, WHITE } from "./_ww.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, L = env.data.lang, S = env.data.start, T = env.data.dur;
  const bars = L.map((lg, i) => {
    const hi = lg === "hi";
    const b = K.glowBox(hi ? 0.9 : 0.75, 0.07, 0.07, hi ? GOLD : WHITE, hi ? 1.1 : 0.6);
    const th = (S[i] / T) * Math.PI * 4.2, rad = 2.3;
    b.position.set(rad * Math.sin(th), -2.0 + (S[i] / T) * 4.0, rad * Math.cos(th));
    b.rotation.y = th + Math.PI / 2;
    scene.add(b); return { b, hi, i };
  });
  return function renderAt(t) {
    const grow = K.clamp((t - (c.lines - 0.6)) / 2.2);
    const hiPulse = K.prog(t, c.hindi - 0.2, 0.6) * (1 - K.prog(t, c.english - 0.2, 0.6));
    const enPulse = K.prog(t, c.english - 0.2, 0.6) * (1 - K.prog(t, c.words - 0.2, 0.6));
    bars.forEach((o) => {
      const on = K.clamp(grow * bars.length - o.i);
      o.b.scale.setScalar(Math.max(0.001, on));
      o.b.material.emissiveIntensity = (o.hi ? 1.0 : 0.55) + (o.hi ? 1.2 * hiPulse : 1.2 * enPulse);
    });
    const u = t / D;
    const a = 0.5 + u * 1.4;
    cam.position.set((P ? 8.6 : 7.6) * Math.sin(a), 1.4 + 0.6 * u, (P ? 8.6 : 7.6) * Math.cos(a)); cam.lookAt(0, -0.1, 0);
    dust(t); r.render(scene, cam);
  };
}
