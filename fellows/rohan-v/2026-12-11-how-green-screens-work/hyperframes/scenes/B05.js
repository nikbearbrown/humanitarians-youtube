// B05 · why green: one RGGB sensor tile (2 green photosites of 4), then the green scarf that vanishes on a green screen.
import { pane, base } from "./_gs.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait;
  const tile = new THREE.Group(); scene.add(tile);
  const cols = [0xff5a5f, 0x3bd16f, 0x3bd16f, 0x5b8cff], cells = [];
  cols.forEach((col, i) => {
    const b = K.glowBox(0.9, 0.9, 0.25, col, 0.9);
    b.position.set((i % 2) * 1.0 - 0.5, 0.5 - Math.floor(i / 2) * 1.0, 0);
    tile.add(b); cells.push(b);
  });
  const shot = pane(K, scene, "gs-shot-scarf-green", 3.6, 0x3bd16f), al = pane(K, scene, "gs-alpha-scarf-green", 3.6, 0xff5a5f);
  return function renderAt(t) {
    const tIn = K.prog(t, 0.2, 1.0, K.ease.back), tOut = K.prog(t, c.vanish - 0.8, 1.0, K.ease.inOut);
    tile.rotation.set(-0.12 + 0.06 * Math.sin(t * 0.6), 0.22 * Math.sin(t * 0.4), 0);
    tile.scale.setScalar(Math.max(0.001, tIn * (1 - tOut) * (P ? 1.25 : 1.35)));
    const gPulse = Math.exp(-Math.pow((t - c.twice - 0.3) / 0.5, 2));
    cells.forEach((b, i) => { b.material.emissiveIntensity = 0.7 + ((i === 1 || i === 2) ? 1.6 * gPulse : 0); b.material.opacity = tIn * (1 - tOut); });
    const s1 = K.prog(t, c.scarf - 0.6, 1.0, K.ease.inOut), s2 = K.prog(t, c.scarf + 0.4, 1.0, K.ease.inOut);
    const sx = P ? 1.99 : 2.07;
    shot.g.position.set(-sx * s2, 0, -0.3 * s2); shot.g.rotation.y = 0.18 * s2; shot.set(s1);
    al.g.position.set(sx * s2, 0, 0); al.g.rotation.y = -0.18 * s2; al.set(s2);
    const u = t / D;
    cam.position.set(0.3 - 0.5 * u, 0.4, (P ? 10.7 : 9.4) - 0.8 * u); cam.lookAt(0, 0, 0);
    K.pin("p-tile", new THREE.Vector3(0, 1.55 * (P ? 1.25 : 1.35), 0), cam, env, tIn * (1 - tOut));
    K.pin("p-scarf", shot.top(), cam, env, s1);
    dust(t); r.render(scene, cam);
  };
}
