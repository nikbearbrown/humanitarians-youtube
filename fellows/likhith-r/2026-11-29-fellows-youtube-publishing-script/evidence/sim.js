// sim.js — runs the REAL Apps Script sources (Main, Log, Config, Folders, Rules: copied verbatim from
// part-2-files) inside a node vm with mocked Google services. Nothing here touches Google.
// All ids are placeholders (no real Drive, playlist, sheet or video ids).
const fs = require('fs');
const vm = require('vm');
const SRC = ['Config.source.js', 'Log.source.js', 'Folders.source.js', 'Rules.js', 'Main.source.js']
  .map(f => fs.readFileSync(__dirname + '/' + f, 'utf8')).join('\n');

const MB = 1024 * 1024;
function makeWorld(opts) {
  const calls = { upload: 0, playlist: 0, created: [] };
  const files = {
    PASS: { id: 'PASS', name: 'Pass', parents: [] },
    'fellowA-folder': { id: 'fellowA-folder', name: 'Fellow A', parents: ['PASS'] },
    'fellowB-folder': { id: 'fellowB-folder', name: 'Fellow B', parents: ['PASS'] },
    ...opts.files,
  };
  const props = { PASS_FOLDER_ID: 'PASS', PLAYLIST_ID: 'PLAYLIST_ID', LOG_SHEET_ID: 'SHEET', SETUP_AT: String(opts.setupAt || 1) };
  const sheet = { rows: [['header']],
    getLastRow() { return this.rows.length; },
    getRange(r, c, nr, nc) { const s = this; return {
      getValues() { return s.rows.slice(r - 1, r - 1 + nr).map(x => x.slice()); },
      setValues(v) { v.forEach((row, i) => { s.rows[r - 1 + i] = row.slice(); }); },
    }; } };
  const logs = [];
  let playlistFailuresLeft = opts.playlistFailures || 0;
  const ctx = {
    console, Date, Set, Math, Number, String, Object, RegExp, Error, JSON,
    Logger: { log: (...a) => { let i = 1; logs.push(String(a[0]).replace(/%s/g, () => String(a[i++]))); } },
    PropertiesService: { getScriptProperties: () => ({ getProperties: () => ({ ...props }), getProperty: k => props[k], setProperty: (k, v) => { props[k] = v; } }) },
    Drive: { Files: {
      get(id) { const f = files[id]; if (!f || f.deleted) throw new Error('File not found: ' + id); return f; },
      list() { return { files: [] }; },
      create(meta) { const id = 'created-' + (calls.created.length + 1); files[id] = { id, ...meta }; calls.created.push({ id, name: meta.name, mimeType: meta.mimeType, parent: files[meta.parents[0]].name, appProperties: meta.appProperties, description: meta.description }); return files[id]; },
      update() {},
    } },
    DriveApp: { getFileById: id => ({ getBlob: () => ({ bytes: files[id].size }) }) },
    YouTube: {
      Videos: { insert(res, part, blob) { calls.upload++; calls.lastUpload = res; if (opts.uploadAlwaysFails) throw new Error('mock upload error'); return { id: 'VIDEO_ID' }; } },
      PlaylistItems: { insert() { calls.playlist++; if (opts.playlistAlwaysFails || playlistFailuresLeft > 0) { playlistFailuresLeft--; throw new Error('mock playlist error'); } return {}; } },
    },
  };
  vm.createContext(ctx);
  vm.runInContext(SRC + '\n;globalThis.__api = { consider_, processPending_, processOne_, cfg_, COL, newRow_, appendLog_, LOG_COLUMNS, RUN_BUDGET_MS, MAX_ATTEMPTS };', ctx);
  return { api: ctx.__api, sheet, calls, logs, files };
}
function show(w, label) {
  const { COL } = w.api;
  w.sheet.rows.slice(1).forEach(r => console.log(`  ${label} | name=${r[COL.name]} | fellow=${r[COL.fellow]} | sizeMB=${r[COL.sizeMB]} | result=${r[COL.result]} | youtubeId=${r[COL.youtubeId]} | attempts=${r[COL.attempts]} | reason=${r[COL.reason]}`));
}
function seed(w, name, fellow, fellowId, shortcutId) {
  w.api.appendLog_(w.sheet, [w.api.newRow_({ shortcutId, name, fellow, fellowId, detected: 'T0', attempts: 0, result: 'PENDING' })]);
}
const FAR = Date.now() + 1e9;
const video = (id, name, mb, extra = {}) => ({ id, name, size: String(Math.round(mb * MB)), ...extra });
const sc = (id, name, target, parent, extra = {}) => ({ id, name, mimeType: 'application/vnd.google-apps.shortcut', parents: [parent], createdTime: new Date(10).toISOString(), shortcutDetails: { targetId: target }, ...extra });

// ---------- 0. COLLECT: what consider_ picks up ----------
console.log('== 0. consider_: which shortcuts become log rows ==');
{
  const w = makeWorld({ setupAt: 5, files: { 'toolarge-top': { id: 'toolarge-top', name: 'TooLargeForUpload', parents: ['PASS'] } } });
  const c = w.api.cfg_();
  const cases = [
    ['new shortcut in Pass/Fellow A', sc('s1', 'RagPipelines_FellowA.mp4', 'v1', 'fellowA-folder')],
    ['our own output (appProperties.haiUpload)', sc('s2', 'Big_FellowB.mp4', 'v2', 'fellowB-folder', { appProperties: { haiUpload: 'shortcut' } })],
    ['created before setup', sc('s3', 'Old_FellowA.mp4', 'v3', 'fellowA-folder', { createdTime: new Date(1).toISOString() })],
    ['directly in Pass, no Fellow folder', sc('s4', 'Loose.mp4', 'v4', 'PASS')],
    ['inside Pass/TooLargeForUpload', sc('s5', 'X_FellowA.mp4', 'v5', 'toolarge-top')],
  ];
  for (const [label, f] of cases) {
    const row = w.api.consider_(c, f, new Set());
    console.log(`  ${label}: ${row ? 'row result=' + row[w.api.COL.result] + ', fellow=' + row[w.api.COL.fellow] : 'null (ignored)'}`);
  }
}

// ---------- 1. HAPPY PATH WITH ONE PLAYLIST FAILURE ----------
console.log('\n== 1. playlist step fails once, then succeeds ==');
{
  const w = makeWorld({ playlistFailures: 1, files: {
    v1: video('v1', 'RagPipelines_FellowA.mp4', 6.2), s1: sc('s1', 'RagPipelines_FellowA.mp4', 'v1', 'fellowA-folder') } });
  seed(w, 'RagPipelines_FellowA.mp4', 'Fellow A', 'fellowA-folder', 's1');
  show(w, 'before run 1');
  for (let run = 1; run <= 3; run++) {
    const done = w.api.processPending_(w.api.cfg_(), w.sheet, FAR);
    show(w, `after run ${run}`);
    console.log(`  run ${run}: finished rows=${done}, upload calls so far=${w.calls.upload}, playlist calls so far=${w.calls.playlist}`);
  }
  const s = w.calls.lastUpload.snippet;
  console.log(`  upload request: title=${JSON.stringify(s.title)} | description=${JSON.stringify(s.description)} | categoryId=${s.categoryId} | privacyStatus=${w.calls.lastUpload.status.privacyStatus}`);
  console.log(`  RESULT: YouTube.Videos.insert called ${w.calls.upload} time(s) ${w.calls.upload === 1 ? '(exactly once: PASS)' : '(FAIL)'}`);
}

// ---------- 2. TOO LARGE ----------
console.log('\n== 2. 60 MB video ==');
{
  const w = makeWorld({ files: { v2: video('v2', 'LongTalk_FellowB.mp4', 60), s2: sc('s2', 'LongTalk_FellowB.mp4', 'v2', 'fellowB-folder') } });
  seed(w, 'LongTalk_FellowB.mp4', 'Fellow B', 'fellowB-folder', 's2');
  w.api.processPending_(w.api.cfg_(), w.sheet, FAR);
  show(w, 'after run 1');
  w.calls.created.forEach(x => console.log(`  created: ${x.mimeType.split('.').pop()} "${x.name}" in "${x.parent}"${x.description ? ' | description=' + x.description : ''}`));
  console.log(`  upload calls: ${w.calls.upload}`);
}

// ---------- 3. GONE ----------
console.log('\n== 3. deleted shortcut / deleted video ==');
{
  const w = makeWorld({ files: {
    s3: sc('s3', 'A_FellowA.mp4', 'v3', 'fellowA-folder', { trashed: true }), v3: video('v3', 'A_FellowA.mp4', 5),
    s4: sc('s4', 'B_FellowB.mp4', 'v4', 'fellowB-folder'), v4: video('v4', 'B_FellowB.mp4', 5, { deleted: true }) } });
  seed(w, 'A_FellowA.mp4', 'Fellow A', 'fellowA-folder', 's3');
  seed(w, 'B_FellowB.mp4', 'Fellow B', 'fellowB-folder', 's4');
  w.api.processPending_(w.api.cfg_(), w.sheet, FAR);
  show(w, 'after run 1');
}

// ---------- 4. UPLOAD KEEPS FAILING ----------
console.log('\n== 4. upload fails every run ==');
{
  const w = makeWorld({ uploadAlwaysFails: true, files: { v5: video('v5', 'C_FellowA.mp4', 8), s5: sc('s5', 'C_FellowA.mp4', 'v5', 'fellowA-folder') } });
  seed(w, 'C_FellowA.mp4', 'Fellow A', 'fellowA-folder', 's5');
  for (let run = 1; run <= 6; run++) { w.api.processPending_(w.api.cfg_(), w.sheet, FAR); show(w, `after run ${run}`); }
  console.log(`  upload calls: ${w.calls.upload}`);
}

// ---------- 5. PLAYLIST KEEPS FAILING ----------
console.log('\n== 5. playlist add fails every run ==');
{
  const w = makeWorld({ playlistAlwaysFails: true, files: { v6: video('v6', 'D_FellowB.mp4', 7), s6: sc('s6', 'D_FellowB.mp4', 'v6', 'fellowB-folder') } });
  seed(w, 'D_FellowB.mp4', 'Fellow B', 'fellowB-folder', 's6');
  for (let run = 1; run <= 6; run++) { w.api.processPending_(w.api.cfg_(), w.sheet, FAR); show(w, `after run ${run}`); }
  console.log(`  upload calls: ${w.calls.upload}, playlist calls: ${w.calls.playlist}`);
}

// ---------- 6. TIME BUDGET ----------
console.log('\n== 6. deadline already passed ==');
{
  const w = makeWorld({ files: { v7: video('v7', 'E_FellowA.mp4', 6), s7: sc('s7', 'E_FellowA.mp4', 'v7', 'fellowA-folder') } });
  seed(w, 'E_FellowA.mp4', 'Fellow A', 'fellowA-folder', 's7');
  w.api.processPending_(w.api.cfg_(), w.sheet, Date.now() - 1);
  show(w, 'after run 1');
  console.log(`  Logger: ${w.logs.join(' / ')}`);
  console.log(`  RUN_BUDGET_MS=${w.api.RUN_BUDGET_MS} (${w.api.RUN_BUDGET_MS / 60000} min), MAX_ATTEMPTS=${w.api.MAX_ATTEMPTS}`);
}
