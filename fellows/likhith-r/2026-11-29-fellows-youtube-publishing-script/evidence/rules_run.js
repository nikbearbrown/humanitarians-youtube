// rules_run.js — runs the real classifySize (Rules.js, copied verbatim) on sample sizes at the default limit.
const { classifySize } = require('./Rules.js');
const MAX = 45; // Config.js default: Number(p.MAX_UPLOAD_MB || 45)
for (const mb of [6, 44.9, 45, 60]) {
  const v = classifySize(mb, MAX);
  console.log(`classifySize(${mb}, ${MAX}) -> ${v.result} | ${v.reason}`);
}
