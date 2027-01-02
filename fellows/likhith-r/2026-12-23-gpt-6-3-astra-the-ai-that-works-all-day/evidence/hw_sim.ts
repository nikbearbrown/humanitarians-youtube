// hw_sim.ts — simulate BrutalistHesitantWriter timing for B01. Run from runtime/remotion:
//   NODE_PATH=$PWD/node_modules npx esbuild <this> --bundle --platform=node --outfile=<scratch>/hw.cjs && node <scratch>/hw.cjs
import { buildTimeline, brutalistHesitantWriterSchema } from '../../../../runtime/remotion/src/scenes/BrutalistHesitantWriter';
const texts: Record<string, string> = {
  v4: 'AI can now\nwork all day.\nSet the limits\nfirst.',
  v3: 'AI can now\nwork all day.\nSet limits first.',
  v3b: 'AI works all day\nnow. Set the\nlimits first.',
  h16: 'AI can now work all day.\nSet limits first.',
};
const fps = 30;
for (const beat of [3.6]) {
  for (const [k, text] of Object.entries(texts)) {
    const p = brutalistHesitantWriterSchema.parse({ text, triggerWords: '', replacementWords: '', seed: 'astra-persist', charMs: 15, jitter: 14, mistakeRate: 0, hesitateWithin: 0, hesitateBetween: 0 });
    const steps = buildTimeline(p, fps);
    let acc = 0, done = -1;
    for (const s of steps) { acc += s.hold; if (done < 0 && s.text === text) done = acc - s.hold; }
    console.log(k, 'final at', (done / fps).toFixed(2), 's  of beat', beat, done >= 0 && done / fps < beat * 0.85 ? 'OK' : 'LATE');
  }
}
