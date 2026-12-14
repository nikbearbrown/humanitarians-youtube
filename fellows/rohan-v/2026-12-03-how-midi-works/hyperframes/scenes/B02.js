// B02 · the file: midi.py's tune as a player-piano roll (x = beat, y = key; drums on their own strip below). On "roll" a
// playhead unrolls the eight bars and every note fades in as it passes; then the camera pulls back to the whole file.
import { stage, roll, reveal } from "./_midi.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = stage(K, canvas, env, { seed: 32 });
  const c = env.cue, D = env.D;
  const R = roll(K, scene, env.data.roll);
  const ph = K.slab(0.05, 6.6, 0xffffff, 0); scene.add(ph);
  const t0 = c.roll - 0.6, t1 = Math.min(c.bytes - 0.6, t0 + 8.5);
  return function renderAt(t) {
    const bt = 32 * K.prog(t, t0, t1 - t0, (x) => x);
    reveal(K, R, bt, t < t1 + 0.1);
    const live = t > t0 && t < t1;
    ph.position.set(R.X(bt), -0.35, 0.12); ph.material.opacity = live ? 0.55 : 0;
    // camera: follow the playhead close up, then pull back to see the whole roll
    const back = K.prog(t, t1 - 0.6, 2.2, K.ease.inOut);
    const fx = live || back < 1 ? K.lerp(R.X(Math.max(bt, 4)) - 1.5, 0, back) : 0;
    const dist = K.lerp(env.portrait ? 11.5 : 10.5, env.portrait ? 19.5 : 16.5, back);
    cam.position.set(fx + 2.6 * (1 - back), 1.8 + 1.6 * back, dist);
    cam.lookAt(fx, -0.4, 0);
    dust(t);
    r.render(scene, cam);
  };
}
