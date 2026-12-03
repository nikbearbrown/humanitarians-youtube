// Log.js — one row per shortcut this script has seen. The sheet is what stops a shortcut
// being processed twice, and it is the record of every upload result.

const LOG_COLUMNS = [
  'shortcutId', 'name', 'fellow', 'fellowId', 'detected', 'sizeMB',
  'result', 'youtubeId', 'reason', 'attempts', 'lastChecked',
];
const COL = {};
LOG_COLUMNS.forEach(function (name, i) { COL[name] = i; });

// result is one of: PENDING · UPLOADED · PLAYLISTED · TOO_LARGE · UPLOAD_FAILED · PLAYLIST_FAILED · GONE

function createLog_() {
  const ss = SpreadsheetApp.create('HAI YouTube publish — log');
  const sh = ss.getSheets()[0];
  sh.setName('Log');
  sh.getRange(1, 1, 1, LOG_COLUMNS.length).setValues([LOG_COLUMNS]).setFontWeight('bold');
  sh.setFrozenRows(1);
  ['A:A', 'D:D', 'H:H'].forEach(function (a) { sh.getRange(a).setNumberFormat('@'); });  // IDs stay text
  return ss.getId();
}

function logSheet_(c) {
  const sh = SpreadsheetApp.openById(c.logSheetId).getSheetByName('Log');
  if (!sh) throw new Error('The log spreadsheet has no "Log" sheet.');
  return sh;
}

function readLog_(sh) {
  const last = sh.getLastRow();
  if (last < 2) return [];
  return sh.getRange(2, 1, last - 1, LOG_COLUMNS.length).getValues();
}

function appendLog_(sh, rows) {
  if (!rows.length) return;
  sh.getRange(sh.getLastRow() + 1, 1, rows.length, LOG_COLUMNS.length).setValues(rows);
}

function writeRow_(sh, rowNumber, values) {
  sh.getRange(rowNumber, 1, 1, LOG_COLUMNS.length).setValues([values]);
}

function newRow_(fields) {
  return LOG_COLUMNS.map(function (name) { return fields[name] === undefined ? '' : fields[name]; });
}
