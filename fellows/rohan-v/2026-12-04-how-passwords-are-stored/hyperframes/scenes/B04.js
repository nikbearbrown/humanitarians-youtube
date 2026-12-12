// B04 · slow on purpose: two lanes. Top, a fast hash (SHA-256): a straight track with a dense stream of guesses
// flying through. Bottom, a slow hash (PBKDF2, 600,000 rounds): every guess must ride a long coil (each turn stands for
// many thousands of rounds; drawn, not to scale) and crawls through it. The ratio on screen is results.json's
// (389,341× fewer guesses a second); motion is slowed to be seen.
import { COL, stage } from "./_pw.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 45 });
  const c = env.cue, D = env.D;
  const L = 4.4, YF = 1.35, YS = -1.15;
  const fastT = K.tubeN([[-L, YF, 0], [L, YF, 0]], 0.035, COL.blue, 0.55, 60); scene.add(fastT);
  const coil = [], TURNS = 26, N = 900;
  for (let i = 0; i <= N; i++) { const u = i / N, a = TURNS * 2 * Math.PI * u; coil.push([-L + 2 * L * u, YS + 0.55 * Math.cos(a), 0.55 * Math.sin(a)]); }
  const slowT = K.tubeN(coil, 0.028, COL.violet, 0.7, 2400, 8); scene.add(slowT);
  const curve = slowT.userData.curve;
  const sparks = Array.from({ length: 40 }, () => { const s = K.glow(COL.blue, 0.32, 0); scene.add(s); return s; });
  const crawl = K.glow(COL.violet, 0.75, 0); scene.add(crawl);
  const tr = K.trail(60, COL.violet, 0.9); scene.add(tr);
  const gate = [K.ring(0.32, COL.blue, 0.8, 0.03), K.ring(0.75, COL.violet, 0.8, 0.03)];
  gate[0].position.set(-L, YF, 0); gate[1].position.set(-L, YS, 0); gate.forEach((g) => { g.rotation.y = Math.PI / 2; scene.add(g); });
  return function renderAt(t) {
    const fOn = K.prog(t, c.fast - 0.4, 0.8);
    fastT.material.opacity = 0.55 * fOn;
    gate[0].material.opacity = 0.8 * fOn;
    sparks.forEach((s, i) => {
      const u = ((t - c.fast) * 1.6 + i / sparks.length) % 1;
      s.position.set(-L + 2 * L * u, YF, 0);
      s.material.opacity = t > c.fast - 0.2 ? fOn * 0.95 * Math.sin(Math.PI * u) : 0;
    });
    // the coil draws itself in on "slow", then one guess crawls through it
    const draw = K.prog(t, c.slow - 0.4, 2.2, K.ease.inOut);
    K.drawTube(slowT, draw);
    gate[1].material.opacity = 0.8 * K.prog(t, c.slow - 0.4, 0.6);
    const u = K.clamp((t - c.repeat) / (D - c.repeat + 6));    // never gets through before the beat ends
    const live = t > c.repeat - 0.2;
    const pts = [];
    for (let j = 0; j < 60; j++) pts.push(curve.getPointAt(Math.max(0, u - (59 - j) * 0.0009)));
    tr.userData.set(pts); tr.visible = live;
    crawl.position.copy(curve.getPointAt(u)); crawl.material.opacity = live ? 0.95 : 0;
    const p = K.prog(t, 0, D, K.ease.inOut);
    const a = K.deg(K.lerp(-16, 12, p)), rr = env.portrait ? 12.5 : 11.2;
    cam.position.set(Math.sin(a) * rr, 1.6 + 0.6 * (1 - p), Math.cos(a) * rr);
    cam.lookAt(0, 0.1, 0);
    dust(t);
    r.render(scene, cam);
  };
}
