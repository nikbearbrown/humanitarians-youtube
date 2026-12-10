// node test/rules.test.js — checks the decisions in Rules.js without touching Google.
const assert = require('assert');
const { isVideo, classify, placeOf, parseList } = require('../Rules.js');

let n = 0;
function t(name, fn) { fn(); n++; console.log('ok  ' + name); }

t('true 4K landscape passes', () => {
  assert.deepStrictEqual(classify(3840, 2160, 0, 24), { result: 'PASS', reason: '3840×2160 — 4K 16:9' });
});
t('true 4K portrait passes', () => {
  assert.strictEqual(classify(2160, 3840, 0, 24).result, 'PASS');
});
t('1080p fails as 16:9 but not 4K', () => {
  const v = classify(1920, 1080, 0, 24);
  assert.strictEqual(v.result, 'FAIL');
  assert.match(v.reason, /16:9 but not 4K/);
});
t('1080p portrait fails as 9:16 but not 4K', () => {
  assert.match(classify(1080, 1920, 0, 24).reason, /9:16 but not 4K/);
});
t('DCI 4K (4096×2160) fails on shape', () => {
  assert.match(classify(4096, 2160, 0, 24).reason, /not 16:9 or 9:16 \(1\.90:1\)/);
});
t('8K fails: right shape, not 4K', () => {
  assert.strictEqual(classify(7680, 4320, 0, 24).result, 'FAIL');
});
t('off by one pixel fails', () => {
  assert.strictEqual(classify(3840, 2161, 0, 24).result, 'FAIL');
});
t('missing size waits', () => {
  assert.strictEqual(classify(undefined, undefined, 1, 24).result, 'WAIT');
});
t('missing size after the wait limit fails', () => {
  assert.match(classify(undefined, undefined, 25, 24).reason, /could not read the video size/);
});

t('video types', () => {
  assert.ok(isVideo('video/mp4') && isVideo('video/quicktime'));
  assert.ok(!isVideo('application/vnd.google-apps.shortcut') && !isVideo('image/png') && !isVideo(undefined));
});

const skip = ['claude-nbb'];
t('file in a Fellow folder belongs to that Fellow', () => {
  assert.deepStrictEqual(placeOf(['Brutalist_Vikhyat_R'], 'Pass', 'Fail', skip), { kind: 'fellow', fellow: 'Brutalist_Vikhyat_R' });
});
t('file in a sub-subfolder still belongs to the top-level Fellow folder', () => {
  assert.strictEqual(placeOf(['week 3', 'drafts', 'Brutalist_Likhith'], 'Pass', 'Fail', skip).fellow, 'Brutalist_Likhith');
});
t('file directly in the root is unassigned', () => {
  assert.strictEqual(placeOf([], 'Pass', 'Fail', skip).kind, 'unassigned');
});
t('anything inside Pass or Fail is ignored', () => {
  assert.strictEqual(placeOf(['Brutalist_Vikhyat_R', 'Pass'], 'Pass', 'Fail', skip).kind, 'ignore');
  assert.strictEqual(placeOf(['Fail'], 'Pass', 'Fail', skip).kind, 'ignore');
});
t('skip-list folders are skipped', () => {
  assert.strictEqual(placeOf(['claude-nbb'], 'Pass', 'Fail', skip).kind, 'skip');
});
t('skip list parsing', () => {
  assert.deepStrictEqual(parseList(' claude-nbb, filmloop ,,'), ['claude-nbb', 'filmloop']);
  assert.deepStrictEqual(parseList(undefined), []);
});

console.log(n + ' passed');
