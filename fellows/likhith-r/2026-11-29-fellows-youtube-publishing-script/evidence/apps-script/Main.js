// Main.js — setup(), run(), teardown() for the YouTube publish pipeline (Part 2).
//
// Watches PASS_FOLDER_ID (Part 1's Pass folder) for new shortcuts. For each one:
//   1. size check — too large to upload safely? -> TOO_LARGE, mirrored for a human to see
//   2. upload to YouTube (private) -> save the returned video id
//   3. add to the target playlist
// Steps 2 and 3 are tracked separately so a failure between them never causes a
// re-upload: once a video id is saved, only the playlist step is retried.

const FILE_FIELDS = 'id,name,mimeType,trashed,parents,createdTime,appProperties,shortcutDetails,size';

function setup() {
  const c = cfg_();
  const p = props_();
  if ([1, 5, 10, 15, 30].indexOf(c.intervalMin) === -1) {
    throw new Error('INTERVAL_MIN must be 1, 5, 10, 15 or 30.');
  }
  const pass = Drive.Files.get(c.passFolderId, {
    fields: 'id,name,mimeType,capabilities(canAddChildren)', supportsAllDrives: true,
  });
  if (pass.mimeType !== FOLDER_MIME) throw new Error('PASS_FOLDER_ID is not a folder: ' + pass.name);
  if (!pass.capabilities.canAddChildren) {
    throw new Error('This account cannot add files to "' + pass.name + '". It needs Editor access.');
  }
  // Confirm the playlist is reachable under this account before relying on it later.
  YouTube.Playlists.list('snippet', { id: c.playlistId });

  if (!c.logSheetId) p.setProperty('LOG_SHEET_ID', createLog_());
  p.setProperty('PAGE_TOKEN', Drive.Changes.getStartPageToken().startPageToken);
  p.setProperty('SETUP_AT', String(Date.now()));
  p.setProperty('LAST_RUN', String(Date.now()));

  removeTriggers_();
  ScriptApp.newTrigger('run').timeBased().everyMinutes(c.intervalMin).create();
  Logger.log('Watching "%s" every %s min. Log: %s', pass.name, c.intervalMin,
    SpreadsheetApp.openById(p.getProperty('LOG_SHEET_ID')).getUrl());
}

// Stops the timer. Nothing in Drive or YouTube is changed.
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
    if (!c.logSheetId) throw new Error('Run setup() first.');
    const sh = logSheet_(c);
    const known = new Set(readLog_(sh).map(function (r) { return String(r[COL.shortcutId]); }));
    const added = c.collect === 'query' ? collectByQuery_(c, sh, known) : collectChanges_(c, sh, known);
    const done = processPending_(c, sh, started + RUN_BUDGET_MS);
    props_().setProperty('LAST_RUN', String(started));
    Logger.log('New shortcuts: %s. Processed: %s.', added, done);
  } finally {
    lock.releaseLock();
  }
}

// ---- 1. COLLECT -------------------------------------------------------------------------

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

// Fallback (COLLECT = 'query'): shortcuts created since the last run, with 15 minutes overlap.
function collectByQuery_(c, sh, known) {
  const last = Number(props_().getProperty('LAST_RUN') || c.setupAt);
  const since = new Date(last - 15 * 60 * 1000).toISOString();
  let pageToken = null;
  let added = 0;
  do {
    const res = Drive.Files.list({
      q: "mimeType='" + SHORTCUT_MIME + "' and trashed=false and createdTime > '" + since + "'",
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

function listChanges_(token, options) {
  try {
    return Drive.Changes.list(token, options);
  } catch (e) {
    if (!/argument|parameter|pageToken/i.test(String(e.message))) throw e;
    return Drive.Changes.list(Object.assign({ pageToken: token }, options));
  }
}

// A log row for a shortcut worth recording, or null.
function consider_(c, f, known) {
  if (!f || f.trashed || f.mimeType !== SHORTCUT_MIME || known.has(f.id)) return null;
  if (f.appProperties && f.appProperties.haiUpload) return null;          // this script's own output
  if (c.setupAt && Date.parse(f.createdTime) < c.setupAt) return null;    // already there before setup
  const chain = chainToRoot_(f, c.passFolderId);
  if (!chain) return null;                                                // not under the Pass folder
  if (!chain.names.length) return null;                                   // sitting directly in Pass, no Fellow
  if (chain.names[chain.names.length - 1] === TOO_LARGE_NAME) return null; // inside our own output folder

  known.add(f.id);
  return newRow_({
    shortcutId: f.id, name: f.name, fellow: chain.names[chain.names.length - 1],
    fellowId: chain.topId, detected: new Date(), attempts: 0, result: 'PENDING',
  });
}

// ---- 2. PROCESS -------------------------------------------------------------------------

function processPending_(c, sh, deadline) {
  const rows = readLog_(sh);
  let done = 0;
  for (let i = 0; i < rows.length; i++) {
    const r = rows[i];
    if (r[COL.result] !== 'PENDING' && r[COL.result] !== 'UPLOADED') continue;
    if (Date.now() > deadline) {
      Logger.log('Time budget used; the rest wait for the next run.');
      break;
    }
    r[COL.attempts] = Number(r[COL.attempts] || 0) + 1;
    r[COL.lastChecked] = new Date();
    try {
      processOne_(c, r);
      if (r[COL.result] === 'PLAYLISTED' || r[COL.result] === 'TOO_LARGE' ||
          r[COL.result] === 'UPLOAD_FAILED' || r[COL.result] === 'PLAYLIST_FAILED' ||
          r[COL.result] === 'GONE') done++;
    } catch (e) {
      r[COL.reason] = 'error, will retry: ' + e.message;   // state unchanged, retried next run
    }
    writeRow_(sh, i + 2, r);
  }
  return done;
}

function processOne_(c, r) {
  // Already uploaded (has a video id) but not yet playlisted -> only retry the playlist step.
  // This is the guard against duplicate uploads: once youtubeId is set, upload never runs again.
  if (r[COL.result] === 'UPLOADED' && r[COL.youtubeId]) {
    if (Number(r[COL.attempts]) > MAX_ATTEMPTS) {
      // Give up on the playlist step specifically. The video is already live on YouTube
      // (unlisted/private, not lost) -- it just needs to be added to the playlist by hand.
      r[COL.result] = 'PLAYLIST_FAILED';
      r[COL.reason] = 'uploaded as video id ' + r[COL.youtubeId] + ' but could not be added to the ' +
        'playlist after ' + MAX_ATTEMPTS + ' attempts; add it manually';
      return;
    }
    addToPlaylist_(c, r);
    return;
  }

  let shortcut;
  try {
    shortcut = Drive.Files.get(String(r[COL.shortcutId]), {
      fields: 'id,name,trashed,shortcutDetails', supportsAllDrives: true,
    });
  } catch (e) {
    r[COL.result] = 'GONE';
    r[COL.reason] = 'shortcut no longer reachable';
    return;
  }
  if (shortcut.trashed) {
    r[COL.result] = 'GONE';
    r[COL.reason] = 'shortcut deleted before it was processed';
    return;
  }

  const targetId = shortcut.shortcutDetails && shortcut.shortcutDetails.targetId;
  if (!targetId) {
    r[COL.result] = 'GONE';
    r[COL.reason] = 'shortcut has no target';
    return;
  }

  let target;
  try {
    target = Drive.Files.get(targetId, { fields: 'id,name,trashed,size', supportsAllDrives: true });
  } catch (e) {
    // The original was permanently deleted (past Trash), not just moved to Trash.
    // Handled immediately here instead of falling through to the generic retry path,
    // which would otherwise waste MAX_ATTEMPTS runs discovering the same thing.
    r[COL.result] = 'GONE';
    r[COL.reason] = 'source video permanently deleted';
    return;
  }
  if (target.trashed) {
    r[COL.result] = 'GONE';
    r[COL.reason] = 'source video was deleted';
    return;
  }

  const sizeMB = Math.round((Number(target.size) || 0) / 1024 / 1024 * 10) / 10;
  r[COL.sizeMB] = sizeMB;
  const verdict = classifySize(sizeMB, c.maxUploadMB);
  if (verdict.result === 'TOO_LARGE') {
    r[COL.result] = 'TOO_LARGE';
    r[COL.reason] = verdict.reason;
    const folderId = mirrorFolder_(TOO_LARGE_NAME, c.passFolderId, String(r[COL.fellowId]), String(r[COL.fellow]));
    createShortcut_(folderId, target, verdict.reason);
    return;
  }

  if (Number(r[COL.attempts]) > MAX_ATTEMPTS) {
    r[COL.result] = 'UPLOAD_FAILED';
    r[COL.reason] = 'gave up after ' + MAX_ATTEMPTS + ' attempts';
    return;
  }

  const blob = DriveApp.getFileById(targetId).getBlob();
  const video = YouTube.Videos.insert({
    snippet: {
      title: titleFrom_(shortcut.name, String(r[COL.fellow])),
      description: 'Submitted by ' + r[COL.fellow] + ' via the Brutalist Fellows pipeline.',
      categoryId: '27',
    },
    status: { privacyStatus: 'private' },
  }, 'snippet,status', blob);

  // Save the video id BEFORE attempting the playlist step. If the playlist call below
  // fails, the next run sees youtubeId already set and skips straight to retrying just
  // the playlist add, never re-uploading.
  r[COL.youtubeId] = video.id;
  r[COL.result] = 'UPLOADED';
  r[COL.reason] = 'uploaded, awaiting playlist add';

  addToPlaylist_(c, r);
}

function addToPlaylist_(c, r) {
  YouTube.PlaylistItems.insert({
    snippet: {
      playlistId: c.playlistId,
      resourceId: { kind: 'youtube#video', videoId: String(r[COL.youtubeId]) },
    },
  }, 'snippet');
  r[COL.result] = 'PLAYLISTED';
  r[COL.reason] = 'live on the private playlist';
}

// "MCPProtocol_LikhithR" -> "MCP Protocol" (strips extension and the Fellow name, then
// splits camelCase into words). Falls back to the raw file name if nothing is left.
// Also enforces YouTube's title rules (<= 100 chars, no < or >) so a title never causes
// a guaranteed, permanent upload failure that would otherwise waste all MAX_ATTEMPTS retries.
function titleFrom_(fileName, fellow) {
  const noExt = fileName.replace(/\.[^.]+$/, '');
  const fellowSuffix = new RegExp('_?' + fellow.replace(/\s+/g, '') + '$', 'i');
  const base = noExt.replace(fellowSuffix, '');
  const spaced = base.replace(/([a-z0-9])([A-Z])/g, '$1 $2');
  const title = (spaced.trim() || fileName).replace(/[<>]/g, '');
  return title.slice(0, 100);
}

function removeTriggers_() {
  ScriptApp.getProjectTriggers()
    .filter(function (t) { return t.getHandlerFunction() === 'run'; })
    .forEach(function (t) { ScriptApp.deleteTrigger(t); });
}
