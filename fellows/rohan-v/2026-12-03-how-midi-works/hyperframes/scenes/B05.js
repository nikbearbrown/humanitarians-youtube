// B05 · listen: the same roll, played twice (midi.py's piano.wav, then pluck.wav: the first four bars, 8 s each). During
// each clip a playhead sweeps the roll in real time (0.5 s a beat) and the sounding notes light; the roll glows in that
// instrument's colour (soft piano = sky, bright pluck = amber). The notes never change.
import { COL, stage, roll, reveal } from "./_midi.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = stage(K, canvas, env, { seed: 35 });
  const D = env.D, win = env.data.win, spq = env.data.roll.spq;
  const R = roll(K, scene, env.data.roll);
  const ph = K.slab(0.05, 6.6, 0xffffff, 0); scene.add(ph);
  const tint = [COL.pads, COL.amber];
  const wash = K.slab(32 * R.XS + 1.2, 6.4, COL.pads, 0); wash.position.set(0, -0.35, -0.06); scene.add(wash);
  return function renderAt(t) {
    let active = -1, rt = 0;
    win.forEach((w, i) => { if (t >= w.from && t < w.to) { active = i; rt = t - w.from; } });
    const bt = active >= 0 ? rt / spq : -1;
    reveal(K, R, active >= 0 ? Math.max(bt, 0) + 40 : 40, false);       // all notes shown
    if (active >= 0) R.notes.forEach((nn) => { if (bt >= nn.b && bt < nn.b + nn.len) { nn.box.scale.set(1, 1, 3.5); nn.box.material.emissiveIntensity = 1.8; } });
    ph.position.set(R.X(Math.max(bt, 0)), -0.35, 0.12); ph.material.opacity = active >= 0 ? 0.6 : 0;
    wash.material.color.setHex(tint[Math.max(active, 0)]); wash.material.opacity = active >= 0 ? 0.08 : 0;
    // camera: slow drift across the first four bars (the part that plays)
    const p = K.prog(t, 0, D, K.ease.inOut);
    const fx = K.lerp(R.X(2), R.X(14), p);
    cam.position.set(fx + 2.2, 2.2, env.portrait ? 11.5 : 10.0);
    cam.lookAt(fx, -0.5, 0);
    dust(t);
    r.render(scene, cam);
  };
}
