// _midi.js — midi.py's tune as a glowing player-piano roll, and a small 3D keyboard.
// Roll notes are [beat, length in beats, key, velocity]; x = beat, y = key (drums on their own strip below).
export const COL = { mel: 0xc6f35c, bass: 0xff9f43, pads: 0x6ec6ff, drums: 0xff6b8a, amber: 0xffc24b, paper: 0x10201f };

export function stage(K, canvas, env, o = {}) {
  const { r, scene, cam } = K.setup(canvas, env.W, env.H, { fov: o.fov || 32, exposure: 1.12 });
  K.lights(scene, 0xffffff, 0x224444);
  const dust = K.dust(scene, 280, 16, 0x9ff0e0, 0.05, o.seed || 21);
  return { THREE: K.THREE, r, scene, cam, dust };
}

export function roll(K, scene, data, o = {}) {
  const { THREE } = K;
  const XS = o.xs || 0.5, YS = o.ys || 0.11, M0 = o.m0 || 56;
  const X = (b) => (b - 16) * XS, Y = (m) => (m - M0) * YS;
  const g = new THREE.Group(); scene.add(g);
  const paper = K.slab(32 * XS + 1.2, 6.4, COL.paper, 0.55); paper.material.blending = THREE.NormalBlending;
  paper.position.set(0, -0.45, -0.08); g.add(paper);
  for (let bar = 0; bar <= 8; bar++) { const l = K.slab(0.015, 6.2, 0x4f7f7a, 0.35); l.position.set(X(bar * 4), -0.35, -0.05); g.add(l); }
  const notes = [];
  const add = (list, col, kind) => list.forEach(([b, len, m, v]) => {
    const y = kind === "drums" ? -3.2 + ({ 36: 0, 38: 0.22, 42: 0.44 }[m] || 0.66) : Y(m) + ({ mel: 0.45, pads: 0, bass: -0.45 }[kind] || 0);   // parts nudged apart so a shared key never overlaps
    const box = K.glowBox(Math.max(len * XS - 0.04, 0.06), kind === "drums" ? 0.14 : YS * 0.86, 0.08, col, 0.35 + v / 160);
    box.position.set(X(b + len / 2), y, 0); g.add(box);
    notes.push({ box, b, len, m, v, kind, col });
  });
  add(data.bass, COL.bass, "bass"); add(data.pads, COL.pads, "pads"); add(data.mel, COL.mel, "mel"); add(data.drums, COL.drums, "drums");
  return { g, X, Y, notes, XS };
}

// show notes up to beat bt (fade in as the head passes), light those sounding at bt
export function reveal(K, R, bt, lit = true) {
  R.notes.forEach((n) => {
    const on = K.clamp((bt - n.b) / 0.6 + 1);
    const sounding = lit && bt >= n.b && bt < n.b + n.len;
    n.box.visible = on > 0.01;
    n.box.scale.set(1, 1, 1 + (sounding ? 2.5 : 0));
    n.box.material.emissiveIntensity = (0.25 + n.v / 200) * on + (sounding ? 1.2 : 0);
    n.box.material.opacity = on;
  });
}

// a keyboard from key lo to hi (white keys along x)
export function keyboard(K, scene, lo = 48, hi = 72, w = 0.36) {
  const { THREE } = K;
  const g = new THREE.Group(); scene.add(g);
  const black = new Set([1, 3, 6, 8, 10]);
  const keys = {};
  let xi = 0;
  const whites = [];
  for (let m = lo; m <= hi; m++) if (!black.has(m % 12)) whites.push(m);
  const x0 = -((whites.length - 1) * w) / 2;
  for (let m = lo; m <= hi; m++) {
    const isB = black.has(m % 12);
    const mat = new THREE.MeshStandardMaterial({ color: isB ? 0x1a2224 : 0xe8f0ee, roughness: 0.4, emissive: 0x000000 });
    const mesh = new THREE.Mesh(new THREE.BoxGeometry(isB ? w * 0.58 : w * 0.94, isB ? 0.22 : 0.18, isB ? 1.0 : 1.6), mat);
    const x = isB ? x0 + (xi - 0.5) * w : x0 + xi * w;
    mesh.position.set(x, isB ? 0.14 : 0, isB ? -0.3 : 0);
    g.add(mesh); keys[m] = { mesh, x, isB };
    if (!isB) xi++;
  }
  return { g, keys };
}
