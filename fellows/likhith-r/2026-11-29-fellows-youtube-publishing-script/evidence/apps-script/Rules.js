// Rules.js — the decisions, with no Google calls, so they can be tested locally:
//   node test/rules.test.js

function classifySize(sizeMB, maxUploadMB) {
  if (sizeMB > maxUploadMB) {
    return {
      result: 'TOO_LARGE',
      reason: sizeMB + 'MB exceeds the ' + maxUploadMB + 'MB upload limit; re-render shorter or at a lower bitrate',
    };
  }
  return { result: 'OK', reason: sizeMB + 'MB, within the ' + maxUploadMB + 'MB limit' };
}

if (typeof module !== 'undefined') {
  module.exports = { classifySize };
}
