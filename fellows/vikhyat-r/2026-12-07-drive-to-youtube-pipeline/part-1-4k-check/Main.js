// Main.js — the functions you run: setup(), run(), teardown().
//
// One run (every INTERVAL_MIN minutes, or by hand from the editor):
//   1. COLLECT  new videos since the last run → log rows marked PENDING
//   2. PROCESS  each PENDING row → read its size → PASS / FAIL / still waiting → shortcut
// The phases are separate so a run cut off at Apps Script's 6-minute limit loses nothing:
// unfinished rows stay PENDING and the next run picks them up.

const FILE_FIELDS = 'id,name,mimeType,trashed,parents,createdTime,appProperties';

// Run once by hand. Checks access, creates Pass and Fail (in RESULTS_FOLDER_ID if set,
// otherwise inside the root) and the log sheet, records "now" as
// the starting point (videos already in the folder are never checked), starts the timer.
// Running it again starts fresh from that moment.
function setup() {
  const c = cfg_();
  const p = props_();
  if ([1, 5, 10, 15, 30].indexOf(c.intervalMin) === -1) {
    throw new Error('INTERVAL_MIN must be 1, 5, 10, 15 or 30.');
  }
  const root = Drive.Files.get(c.rootId, {
    fields: 'id,name,mimeType,capabilities(canAddChildren)', supportsAllDrives: true,
  });
  if (root.mimeType !== FOLDER_MIME) throw new Error('ROOT_FOLDER_ID is not a folder: ' + root.name);
  if (!root.capabilities.canAddChildren) {
    throw new Error('This account cannot add files to "' + root.name + '". It needs Editor access.');
  }
  if (c.resultsId !== c.rootId) {
    const results = Drive.Files.get(c.resultsId, {
      fields: 'id,name,mimeType,capabilities(canAddChildren)', supportsAllDrives: true,
    });
    if (results.mimeType !== FOLDER_MIME) throw new Error('RESULTS_FOLDER_ID is not a folder: ' + results.name);
    if (!results.capabilities.canAddChildren) {
      throw new Error('This account cannot add files to "' + results.name + '". It needs Editor access.');
    }
  }
  p.setProperty('PASS_ID', topFolder_(c.resultsId, PASS_NAME));
  p.setProperty('FAIL_ID', topFolder_(c.resultsId, FAIL_NAME));
  if (!c.logSheetId) p.setProperty('LOG_SHEET_ID', createLog_());
  p.setProperty('PAGE_TOKEN', Drive.Changes.getStartPageToken().startPageToken);
  p.setProperty('SETUP_AT', String(Date.now()));
  p.setProperty('LAST_RUN', String(Date.now()));

  removeTriggers_();
  ScriptApp.newTrigger('run').timeBased().everyMinutes(c.intervalMin).create();
  Logger.log('Watching "%s" every %s min. Log: %s', root.name, c.intervalMin,
    SpreadsheetApp.openById(p.getProperty('LOG_SHEET_ID')).getUrl());
}

// Stops the timer. Nothing in Drive is changed.
function teardown() {
  removeTriggers_();
  Logger.log('Timer removed.');
}

function run() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(5000)) {
    Logger.log('The previous run is still going; skipping this one.');
    return;
  }
  const started = Date.now();
  try {
    const c = cfg_();
    if (!c.passId || !c.logSheetId) throw new Error('Run setup() first.');
    const sh = logSheet_(c);
    const known = new Set(readLog_(sh).map(function (r) { return String(r[COL.fileId]); }));
    const added = c.collect === 'query' ? collectByQuery_(c, sh, known) : collectChanges_(c, sh, known);
    const done = processPending_(c, sh, started + RUN_BUDGET_MS);
    props_().setProperty('LAST_RUN', String(started));
    Logger.log('New videos: %s. Checked: %s.', added, done);
  } finally {
    lock.releaseLock();
  }
}

// ---- 1. COLLECT -------------------------------------------------------------------------

// Drive's change list for this whole account, filtered to videos under the root folder.
function collectChanges_(c, sh, known) {
  const p = props_();
  let token = p.getProperty('PAGE_TOKEN');
  if (!token) throw new Error('Run setup() first.');
  let added = 0;
  while (token) {
    const res = listChanges_(token, {
      pageSize: 1000, includeRemoved: false,
      includeItemsFromAllDrives: true, supportsAllDrives: true,
      fields: 'nextPageToken,newStartPageToken,changes(fileId,removed,file(' + FILE_FIELDS + '))',
    });
    const rows = [];
    (res.changes || []).forEach(function (ch) {
      const row = consider_(c, ch.removed ? null : ch.file, known);
      if (row) rows.push(row);
    });
    appendLog_(sh, rows);   // rows first, token second: a crash here repeats a page, never skips one
    added += rows.length;
    if (res.newStartPageToken) {
      p.setProperty('PAGE_TOKEN', res.newStartPageToken);
      break;
    }
    token = res.nextPageToken;
    p.setProperty('PAGE_TOKEN', token);
  }
  return added;
}

// Fallback (COLLECT = 'query'): videos created since the last run, with 15 minutes of overlap.
// The log makes the overlap harmless.
function collectByQuery_(c, sh, known) {
  const last = Number(props_().getProperty('LAST_RUN') || c.setupAt);
  const since = new Date(last - 15 * 60 * 1000).toISOString();
  let pageToken = null;
  let added = 0;
  do {
    const res = Drive.Files.list({
      q: "mimeType contains 'video/' and trashed=false and createdTime > '" + since + "'",
      fields: 'nextPageToken,files(' + FILE_FIELDS + ')', pageSize: 200, pageToken: pageToken,
      includeItemsFromAllDrives: true, supportsAllDrives: true,
    });
    const rows = [];
    (res.files || []).forEach(function (f) {
      const row = consider_(c, f, known);
      if (row) rows.push(row);
    });
    appendLog_(sh, rows);
    added += rows.length;
    pageToken = res.nextPageToken;
  } while (pageToken);
  return added;
}

// The Apps Script reference does not show this call's argument order; try the documented
// v3 pattern (required parameter first), then the object form.
function listChanges_(token, options) {
  try {
    return Drive.Changes.list(token, options);
  } catch (e) {
    if (!/argument|parameter|pageToken/i.test(String(e.message))) throw e;
    return Drive.Changes.list(Object.assign({ pageToken: token }, options));
  }
}

// A log row for a file worth recording, or null.
function consider_(c, f, known) {
  if (!f || f.trashed || !isVideo(f.mimeType) || known.has(f.id)) return null;
  if (f.appProperties && f.appProperties.haiQc) return null;              // the script's own output
  if (c.setupAt && Date.parse(f.createdTime) < c.setupAt) return null;    // older file renamed or moved
  const chain = chainToRoot_(f, c.rootId);
  if (!chain) return null;                                               // not under the root folder
  const place = placeOf(chain.names, PASS_NAME, FAIL_NAME, c.skip);
  if (place.kind === 'ignore') return null;                              // inside Pass or Fail

  known.add(f.id);
  const row = {
    fileId: f.id, name: f.name, path: chain.names.slice().reverse().join(' / '),
    detected: new Date(), attempts: 0,
  };
  if (place.kind === 'unassigned') {
    return newRow_(Object.assign(row, { result: 'UNASSIGNED', reason: 'not inside a Fellow folder' }));
  }
  if (place.kind === 'skip') {
    return newRow_(Object.assign(row, { fellow: place.fellow, result: 'SKIPPED', reason: 'folder is in SKIP_FOLDERS' }));
  }
  return newRow_(Object.assign(row, { fellow: place.fellow, fellowId: chain.topId, result: 'PENDING' }));
}

// ---- 2. PROCESS -------------------------------------------------------------------------

function processPending_(c, sh, deadline) {
  const rows = readLog_(sh);
  let done = 0;
  for (let i = 0; i < rows.length; i++) {
    const r = rows[i];
    if (r[COL.result] !== 'PENDING') continue;
    if (Date.now() > deadline) {
      Logger.log('Time budget used; the rest wait for the next run.');
      break;
    }
    r[COL.attempts] = Number(r[COL.attempts] || 0) + 1;
    r[COL.lastChecked] = new Date();
    try {
      checkOne_(c, r);
      if (r[COL.result] !== 'PENDING') done++;
    } catch (e) {
      r[COL.reason] = 'error, will retry: ' + e.message;    // stays PENDING
    }
    writeRow_(sh, i + 2, r);
  }
  return done;
}

function checkOne_(c, r) {
  let f;
  try {
    f = Drive.Files.get(String(r[COL.fileId]), {
      fields: 'id,name,trashed,videoMediaMetadata', supportsAllDrives: true,
    });
  } catch (e) {
    r[COL.result] = 'GONE';
    r[COL.reason] = 'no longer reachable';
    return;
  }
  if (f.trashed) {
    r[COL.result] = 'GONE';
    r[COL.reason] = 'deleted before it was checked';
    return;
  }
  const v = f.videoMediaMetadata || {};
  const ageHours = (Date.now() - new Date(r[COL.detected]).getTime()) / 3600000;
  const verdict = classify(v.width, v.height, ageHours, c.waitHours);
  r[COL.width] = v.width || '';
  r[COL.height] = v.height || '';
  r[COL.durationSec] = v.durationMillis ? Math.round(Number(v.durationMillis) / 100) / 10 : '';
  r[COL.reason] = verdict.reason;
  if (verdict.result === 'WAIT') return;

  // Use the Fellow folder's current name, in case it was renamed since the upload.
  const fellowNow = (folderInfo_(String(r[COL.fellowId])) || {}).name || r[COL.fellow];
  const folderId = mirrorFolder_(c, verdict.result, String(r[COL.fellowId]), fellowNow);
  r[COL.shortcutId] = createShortcut_(folderId, f, verdict.result + ' — ' + verdict.reason);
  r[COL.result] = verdict.result;
}

function removeTriggers_() {
  ScriptApp.getProjectTriggers()
    .filter(function (t) { return t.getHandlerFunction() === 'run'; })
    .forEach(function (t) { ScriptApp.deleteTrigger(t); });
}
