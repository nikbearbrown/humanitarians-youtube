// _qr.js — the QR code as a field of raised tiles (qr.py's own grid). Dark modules stand up; light modules lie flat.
// Kinds (qr.py KIND_NAMES): 1 finder, 2 separator, 3 timing, 4 alignment, 5 format, 6 dark module, 7 data.
export const COL = { finder: 0xffb547, timing: 0x4fd1ff, align: 0xb79cff, format: 0xff6fa8, data: 0xf3f5f7,
  red: 0xff5a5a, green: 0x5ce19a, flat: 0x1a212b, ink: 0xe9edf1 };
export const KCOL = { 1: COL.finder, 2: COL.finder, 3: COL.timing, 4: COL.align, 5: COL.format, 6: COL.format, 7: COL.data };

export function stage(K, canvas, env, o = {}) {
  const { THREE } = K;
  const { r, scene, cam } = K.setup(canvas, env.W, env.H, { fov: o.fov || 30, exposure: 1.1 });
  K.lights(scene, 0xffffff, 0x334455);
  const dust = K.dust(scene, 260, 14, 0x9fc4ff, 0.05, o.seed || 11);
  return { THREE, r, scene, cam, dust };
}

// the code as tiles. size = tile pitch. returns helpers: tile index, kind, dark, centre of (r, c)
export function code(K, scene, g, size = 0.2) {
  const T = K.tiles(scene, g.n, size, 0.03, { rough: 0.38 });
  const n = g.n;
  const at = (r, c) => r * n + c;
  return { T, n, at, dark: (r, c) => g.M[r][c] === 1, kind: (r, c) => g.K[r][c], size };
}

// paint every tile: base look (dark = raised ink, light = flat); f(r, c) may override {h, color, z}
export function paint(K, Q, M, f) {
  const { T, n } = Q;
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
    const d = M[r][c] === 1;
    const base = { h: d ? 0.16 : 0.025, color: d ? COL.ink : COL.flat, z: 0, s: 1 };
    const o = f ? f(r, c, d, base) || base : base;
    T.set(r * n + c, o.h, o.color, o.z || 0, o.s === undefined ? 1 : o.s);
  }
  T.commit();
}

// a camera that floats over the code: tilt from the plane's normal, slow orbit
export function orbit(K, cam, t, D, o = {}) {
  const p = K.prog(t, 0, D, K.ease.inOut);
  const dist = (o.dist || 9) * (o.portrait ? 0.9 : 0.93);
  const tilt = K.deg(K.lerp(o.tilt0 ?? 34, o.tilt1 ?? 24, p));
  const spin = K.deg(K.lerp(o.spin0 ?? -18, o.spin1 ?? 14, p));
  const tx = o.tx || 0, ty = o.ty || 0;
  cam.up.set(0, 0, 1);
  cam.position.set(tx + Math.sin(spin) * Math.sin(tilt) * dist, ty - Math.cos(spin) * Math.sin(tilt) * dist, Math.cos(tilt) * dist);
  cam.lookAt(tx, ty, 0);
}
