// _pw.js — the vault at night. A made-up site's 1,000 accounts (passwords.py's own) as a field of tiles, 32 × 32
// (the last 24 slots stay empty). Colour keeps one meaning: fingerprint blue, salt peach, slow violet, cracked red,
// safe (never on the guessing list) mint.
export const COL = { blue: 0x7fa4ff, peach: 0xffd3a1, violet: 0xd17bff, red: 0xff5a6a, mint: 0x4be3a0,
  flat: 0x161a30, ink: 0xe6e9f7, dim: 0x2a2f52 };

export function stage(K, canvas, env, o = {}) {
  const { r, scene, cam } = K.setup(canvas, env.W, env.H, { fov: o.fov || 30, exposure: 1.1 });
  K.lights(scene, 0xffffff, 0x2a3366);
  const dust = K.dust(scene, 260, 14, 0xa9b8ff, 0.05, o.seed || 41);
  return { THREE: K.THREE, r, scene, cam, dust };
}

// one colour per unsalted fingerprint group (rank 0 = the biggest group); shared groups bright, lone ones dim
export function groupCol(K, rank, size) {
  const c = new K.THREE.Color();
  c.setHSL(((rank * 0.6180339) % 1) * 0.55 + 0.52, 0.75, size > 1 ? 0.62 : 0.30);   // blues through violets
  return c;
}

export function field(K, scene, size = 0.25) {
  const T = K.tiles(scene, 32, size, 0.04, { rough: 0.4 });
  return { T, n: 32, N: 1000 };
}

// a slow floating camera over the plane (z up)
export function orbit(K, cam, t, D, o = {}) {
  const p = K.prog(t, 0, D, K.ease.inOut);
  const dist = (o.dist || 12) * (o.portrait ? 0.92 : 1.22);
  const tilt = K.deg(K.lerp(o.tilt0 ?? 32, o.tilt1 ?? 22, p));
  const spin = K.deg(K.lerp(o.spin0 ?? -16, o.spin1 ?? 12, p));
  const tx = o.tx || 0, ty = o.ty || 0;
  cam.up.set(0, 0, 1);
  cam.position.set(tx + Math.sin(spin) * Math.sin(tilt) * dist, ty - Math.cos(spin) * Math.sin(tilt) * dist, Math.cos(tilt) * dist);
  cam.lookAt(tx, ty, 0);
}
