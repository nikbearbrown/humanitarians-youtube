// B01 · the next word: the real text so far as paper tiles (one per piece); at the gap, the model's four likeliest next words
// stand up as cards, as tall as their chance.
import { base, cells, box, textLines, mixHex, PAPER, GREY, GOLD } from "./_wm.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, { pieces, p } = env.data, g = new THREE.Group(); scene.add(g);
  const W = P ? 5.9 : 4.9, H = 0.3, T = textLines(pieces, W, H, 0.082, 0.045), N = T.length, Y = 1.05, C = cells(K, g, N, 1, 0.2, 0.05), last = T[N - 1];
  const gap = new THREE.Vector3(last.x + last.w / 2 + 0.32, last.y + Y, 0.05), ring = K.frameRect(0.5, 0.26, 0.022, GOLD, 0.9); ring.position.copy(gap); g.add(ring);
  const BX = (k) => (k - 1.5) * (P ? 1.78 : 1.22), Y0 = -1.55, HH = (q) => 0.12 + 2.35 * q / 100;
  const cards = p.map((q, k) => { const b = box(K, P ? 0.95 : 0.8, 1, 0.16, PAPER, 0.12); g.add(b); return b; }), links = p.map((q, k) => { const top = Y0 + HH(q), m = K.tubeN([gap.toArray(), [K.lerp(gap.x, BX(k), 0.5), (gap.y + top) / 2 + 0.25, 0.25], [BX(k), top + 0.34, 0.05]], 0.014, GOLD, 0.7, 60, 8); g.add(m); return m; });
  const names = ["likely", "second", "third", "third"];
  return function renderAt(t) {
    const u = t / D, t1 = c.choices - 0.4, wr = Math.max(1.2, t1 - 0.6);
    C.set((i) => { const a = K.prog(t, 0.25 + wr * 0.9 * (i / N), 0.3, K.ease.back), q = T[i]; return { x: q.x, y: q.y + Y, z: 0.5 * (1 - a), s: a, sx: q.w * 1, sy: 1, sz: 1, c: mixHex(PAPER, 0xb9b2a4, 0.5) }; });
    const on = K.prog(t, t1, 0.5), bl = 0.6 + 0.4 * Math.sin(t * 4); ring.children.forEach((s) => { s.material.opacity = 0.9 * on * bl; });
    cards.forEach((b, k) => { const a = K.prog(t, c[names[k]] - 0.3 + (k === 3 ? 0.35 : 0), 0.7, K.ease.back), h = HH(p[k]) * Math.max(0.001, a); b.scale.set(1, h, 1); b.position.set(BX(k), Y0 + h / 2, 0); b.visible = a > 0.01; K.drawTube(links[k], K.prog(t, c[names[k]] - 0.5 + (k === 3 ? 0.35 : 0), 0.5)); });
    const gp = K.prog(t, c.gap - 0.3, 0.8); cards.forEach((b) => { b.material.emissive.set(mixHex(PAPER, GOLD, gp)); b.material.emissiveIntensity = 0.12 + 0.25 * gp; });
    g.rotation.y = -0.2 + 0.3 * u; g.rotation.x = -0.04;
    cam.position.set(0, 0.15, (P ? 9.1 : 9.6) - 0.45 * u); cam.lookAt(0, 0, 0); g.updateMatrixWorld(true);
    p.forEach((q, k) => K.pin("p-" + k, new THREE.Vector3(BX(k), Y0 + HH(q) + 0.17, 0.1).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, c[names[k]] - 0.1 + (k === 3 ? 0.35 : 0), 0.4)));
    dust(t); r.render(scene, cam);
  };
}
