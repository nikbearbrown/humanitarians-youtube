// B04 · checks: the 99 lines as tiles in song order, coloured by the skill's own review: check, glance, confident.
import { base, CORAL, LAV, MINT } from "./_ww.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, R = env.data.rev;
  const cols = P ? 11 : 11, size = 0.42, gap = 0.08;
  const col = { check: CORAL, glance: LAV, sure: MINT };
  const tiles = R.map((v, i) => {
    const b = K.glowBox(size, size, 0.12, col[v], 0.4);
    const x = (i % cols) - (cols - 1) / 2, y = Math.floor(i / cols) - 4;
    b.position.set(x * (size + gap), -y * (size + gap), 0); scene.add(b); return { b, v, i };
  });
  return function renderAt(t) {
    const show = K.clamp((t - (c.marks - 0.6)) / 1.4);
    const hC = Math.exp(-Math.pow((t - c.check - 0.4) / 0.7, 2)), hG = Math.exp(-Math.pow((t - c.glance - 0.4) / 0.7, 2));
    const ok = K.prog(t, c.kept - 0.4, 0.8);
    tiles.forEach((o) => {
      const on = K.clamp(show * tiles.length - o.i);
      o.b.scale.setScalar(Math.max(0.001, on));
      const hl = o.v === "check" ? hC : o.v === "glance" ? hG : 0;
      o.b.material.emissiveIntensity = 0.35 + 1.6 * hl;
      o.b.position.z = 0.35 * hl;
      if (ok > 0 && o.v !== "sure") o.b.material.color.copy(K.mix(o.v === "check" ? CORAL : LAV, MINT, ok * 0.55));
    });
    const u = t / D;
    cam.position.set(0.6 * Math.sin(u * 2), -0.6 + 0.6 * u, P ? 9.6 : 8.4); cam.lookAt(0, 0, 0);
    dust(t); r.render(scene, cam);
  };
}
