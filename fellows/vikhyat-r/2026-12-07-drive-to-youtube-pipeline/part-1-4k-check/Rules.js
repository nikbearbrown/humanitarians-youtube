// Rules.js — the decisions, with no Google calls, so they can be tested locally:
//   node test/rules.test.js

// The only sizes that pass: true 4K, landscape or portrait.
const PASS_SIZES = { '3840x2160': '16:9', '2160x3840': '9:16' };

function isVideo(mimeType) {
  return typeof mimeType === 'string' && mimeType.indexOf('video/') === 0;
}

// width/height come from Drive's videoMediaMetadata. Drive fills them in only after it
// has processed the upload, so "missing" means "wait", until waitHours have passed.
function classify(width, height, ageHours, waitHours) {
  if (!width || !height) {
    if (ageHours >= waitHours) {
      return { result: 'FAIL', reason: 'Drive could not read the video size within ' + waitHours + ' h' };
    }
    return { result: 'WAIT', reason: 'waiting for Drive to process the video' };
  }
  const shape = PASS_SIZES[width + 'x' + height];
  if (shape) return { result: 'PASS', reason: width + '×' + height + ' — 4K ' + shape };
  return { result: 'FAIL', reason: failReason(width, height) };
}

function failReason(width, height) {
  const ratio = width / height;
  if (Math.abs(ratio - 16 / 9) < 0.01) return width + '×' + height + ' is 16:9 but not 4K (needs 3840×2160)';
  if (Math.abs(ratio - 9 / 16) < 0.01) return width + '×' + height + ' is 9:16 but not 4K (needs 2160×3840)';
  return width + '×' + height + ' is not 16:9 or 9:16 (' + ratio.toFixed(2) + ':1)';
}

// Which top-level folder a file belongs to. `chain` is the list of folder names from the
// file's own folder up to, but not including, the root. Returns one of:
//   { kind: 'fellow', fellow }     inside a Fellow folder
//   { kind: 'unassigned' }         sitting directly in the root
//   { kind: 'ignore' }             inside Pass or Fail (the script's own output)
//   { kind: 'skip', fellow }       inside a folder on the skip list
function placeOf(chain, passName, failName, skipNames) {
  if (chain.length === 0) return { kind: 'unassigned' };
  const top = chain[chain.length - 1];
  if (top === passName || top === failName) return { kind: 'ignore' };
  if (skipNames.indexOf(top) !== -1) return { kind: 'skip', fellow: top };
  return { kind: 'fellow', fellow: top };
}

function parseList(text) {
  return String(text || '').split(',').map(function (s) { return s.trim(); }).filter(String);
}

if (typeof module !== 'undefined') {
  module.exports = { PASS_SIZES, isVideo, classify, failReason, placeOf, parseList };
}
