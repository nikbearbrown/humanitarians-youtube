// _ww.js — shared look for the We Will Be progress scenes: violet night, gold sparkles.
export function base(K, canvas, env, fov = 34) {
  const { THREE } = K;
  const o = K.setup(canvas, env.W, env.H, { fov, exposure: 1.05 });
  o.scene.add(new THREE.AmbientLight(0xffffff, 0.9));
  K.lights(o.scene, 0xffffff, 0x6a4fb0);
  o.dust = K.dust(o.scene, 260, 14, 0xf2c14e, 0.045, 23);
  return o;
}
export const GOLD = 0xf2c14e, WHITE = 0xf7f3ff, CORAL = 0xff7a59, LAV = 0xb9a7ff, MINT = 0x5ee6a8;
