// hw_sim.ts — simulate BrutalistHesitantWriter timing for B01 seeds. Run from runtime/remotion:
//   NODE_PATH=$PWD/node_modules npx esbuild <this> --bundle --platform=node --outfile=/tmp/hw.cjs && node /tmp/hw.cjs
// (the import below is an absolute path to this checkout).
import { buildTimeline, brutalistHesitantWriterSchema } from '<toolkit>/runtime/remotion/src/scenes/BrutalistHesitantWriter';
const texts: Record<string, string> = {
  v4: 'One shared\nsecret and\none clock:\nno messages.',
  v3: 'One secret,\none clock,\nno messages.',
  v3b: 'One shared\nsecret, one\nclock: no\nmessages.',
  h16: 'One shared secret and one clock:\nno messages needed.',
};
const fps = 30, beat = 3.607;  // 2026-12-09: typed straight, no trigger
for (const [k, text] of Object.entries(texts)) {
  const final = text;
  for (const seed of ['totp-v','totp-a','totp-b','totp-c','totp-d','totp-e','totp-f']) {
    const p = brutalistHesitantWriterSchema.parse({ text, triggerWords: '', replacementWords: '', seed, charMs: 15, jitter: 14, mistakeRate: 0, hesitateWithin: 0, hesitateBetween: 0 });
    const steps = buildTimeline(p, fps);
    let acc = 0, done = -1, total = 0;
    for (const s of steps) { acc += s.hold; if (done < 0 && s.text === final) done = acc - s.hold; }
    total = acc;
    console.log(k, seed, 'final at', (done / fps).toFixed(2), 's  total', (total / fps).toFixed(2), 's  beat', beat, done >= 0 && done / fps < beat * 0.85 ? 'OK' : 'LATE');
  }
}
