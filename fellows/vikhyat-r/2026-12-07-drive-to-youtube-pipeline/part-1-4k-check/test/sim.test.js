// node test/sim.test.js — runs the real script files against a fake Drive, Sheet and
// trigger service, to check the whole flow before touching a real Drive. The fake only
// understands the query patterns this script uses.
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const vm = require('vm');

// ---- fake Drive ----
let seq = 0;
const files = {};
const changes = [];
function touch(id) { changes.push({ fileId: id }); }
function add(f) {
  const id = f.id || 'id' + (++seq);
  files[id] = Object.assign({ id, trashed: false, appProperties: {}, createdTime: new Date().toISOString() }, f, { id });
  touch(id);
  return files[id];
}
function view(f) { return JSON.parse(JSON.stringify(f)); }
function matches(f, q) {
  return q.split(' and ').every(function (raw) {
    const c = raw.trim();
    let m;
    if ((m = c.match(/^'(.+)' in parents$/))) return (f.parents || []).indexOf(m[1]) !== -1;
    if ((m = c.match(/^mimeType='(.+)'$/))) return f.mimeType === m[1];
    if ((m = c.match(/^mimeType contains '(.+)'$/))) return (f.mimeType || '').indexOf(m[1]) !== -1;
    if (c === 'trashed=false') return !f.trashed;
    if ((m = c.match(/^name='(.+)'$/))) return f.name === m[1].replace(/\\'/g, "'");
    if ((m = c.match(/^createdTime > '(.+)'$/))) return f.createdTime > m[1];
    return true;
  }) && appPropOk(f, q);
}
function appPropOk(f, q) {
  const m = q.match(/appProperties has \{ key='(.+?)' and value='(.+?)' \}/);
  return !m || (f.appProperties || {})[m[1]] === m[2];
}
const Drive = {
  Files: {
    get(id) { if (!files[id]) throw new Error('File not found: ' + id); return view(files[id]); },
    list(o) {
      const q = o.q.replace(/ and appProperties has \{ key='.+?' and value='.+?' \}/, '');
      const all = Object.values(files).filter(f => matches(f, q) && appPropOk(f, o.q));
      return { files: all.slice(0, o.pageSize || 100).map(view) };
    },
    create(r) { return view(add(JSON.parse(JSON.stringify(r)))); },
    update(r, id) {
      const f = files[id];
      if (r.appProperties) f.appProperties = Object.assign({}, f.appProperties, r.appProperties);
      if (r.name) f.name = r.name;
      touch(id);
      return view(f);
    },
  },
  Changes: {
    getStartPageToken() { return { startPageToken: String(changes.length) }; },
    list(token) {
      const from = Number(token);
      return {
        changes: changes.slice(from).map(c => ({ fileId: c.fileId, removed: false, file: view(files[c.fileId]) })),
        newStartPageToken: String(changes.length),
      };
    },
  },
};

// ---- fake Sheet, properties, triggers ----
const grid = [];
const sheet = {
  setName() {}, setFrozenRows() {},
  getLastRow() { return grid.length; },
  getRange(r, c, nr, nc) {
    if (typeof r === 'string') return { setNumberFormat() {} };
    return {
      setValues(v) { v.forEach((row, i) => { grid[r - 1 + i] = row.slice(); }); return this; },
      getValues() { return grid.slice(r - 1, r - 1 + nr).map(row => row.slice(0, nc)); },
      setFontWeight() { return this; },
    };
  },
};
const ss = { getSheets: () => [sheet], getSheetByName: () => sheet, getId: () => 'sheet1', getUrl: () => 'https://sheet' };
const store = {};
const triggers = [];
const sandbox = {
  Drive, console, Object, JSON, Date, Math, Number, String, Set, Error,
  SpreadsheetApp: { create: () => ss, openById: () => ss },
  PropertiesService: { getScriptProperties: () => ({
    getProperties: () => Object.assign({}, store),
    getProperty: k => (k in store ? store[k] : null),
    setProperty: (k, v) => { store[k] = String(v); },
  }) },
  LockService: { getScriptLock: () => ({ tryLock: () => true, releaseLock() {} }) },
  ScriptApp: {
    getProjectTriggers: () => triggers.slice(),
    deleteTrigger: t => triggers.splice(triggers.indexOf(t), 1),
    newTrigger: fn => ({ timeBased: () => ({ everyMinutes: m => ({ create: () => triggers.push({ getHandlerFunction: () => fn, m }) }) }) }),
  },
  Logger: { log() {} },
};
vm.createContext(sandbox);
const dir = path.join(__dirname, '..');
['Rules.js', 'Config.js', 'Log.js', 'Folders.js', 'Main.js'].forEach(f => {
  vm.runInContext(fs.readFileSync(path.join(dir, f), 'utf8'), sandbox, { filename: f });
});
const S = sandbox;

// ---- scenario ----
const FOLDER = 'application/vnd.google-apps.folder';
const root = add({ id: 'ROOT', name: 'Test root', mimeType: FOLDER, parents: ['someone'], capabilities: { canAddChildren: true } });
const vik = add({ name: 'Brutalist_Vikhyat_R', mimeType: FOLDER, parents: ['ROOT'] });
const lik = add({ name: 'Brutalist_Likhith', mimeType: FOLDER, parents: ['ROOT'] });
const nbb = add({ name: 'claude-nbb', mimeType: FOLDER, parents: ['ROOT'] });
const sub = add({ name: 'drafts', mimeType: FOLDER, parents: [lik.id] });
const old = add({ name: 'old.mp4', mimeType: 'video/mp4', parents: [vik.id], createdTime: '2020-01-01T00:00:00Z',
  videoMediaMetadata: { width: 1920, height: 1080 } });
store.ROOT_FOLDER_ID = 'ROOT';
store.SKIP_FOLDERS = 'claude-nbb';

S.setup();
assert.strictEqual(triggers.length, 1, 'one timer');
const passId = store.PASS_ID, failId = store.FAIL_ID;
assert.ok(files[passId].name === 'Pass' && files[failId].name === 'Fail');

const later = new Date(Date.now() + 1000).toISOString();
function video(name, parent, w, h) {
  return add({ name, mimeType: 'video/mp4', parents: [parent], createdTime: later,
    videoMediaMetadata: w ? { width: w, height: h, durationMillis: '129750' } : undefined });
}
const good = video('reel.mp4', vik.id, 3840, 2160);
const tall = video('reel-vertical.mp4', vik.id, 2160, 3840);
const low = video('draft.mp4', sub.id, 1920, 1080);
const loose = video('loose.mp4', 'ROOT', 3840, 2160);
const skipped = video('nbb.mp4', nbb.id, 3840, 2160);
const slow = video('processing.mp4', lik.id);              // Drive has not read its size yet
Drive.Files.update({ name: 'old-renamed.mp4' }, old.id);   // an old file changing is not "new"
add({ name: 'notes.txt', mimeType: 'text/plain', parents: [vik.id], createdTime: later });

S.run();
const byName = n => grid.slice(1).find(r => r[1] === n);
const R = vm.runInContext('COL', sandbox);
assert.strictEqual(byName('reel.mp4')[R.result], 'PASS');
assert.strictEqual(byName('reel-vertical.mp4')[R.result], 'PASS');
assert.strictEqual(byName('draft.mp4')[R.result], 'FAIL');
assert.strictEqual(byName('draft.mp4')[R.fellow], 'Brutalist_Likhith', 'sub-subfolder belongs to its Fellow');
assert.strictEqual(byName('loose.mp4')[R.result], 'UNASSIGNED');
assert.strictEqual(byName('nbb.mp4')[R.result], 'SKIPPED');
assert.strictEqual(byName('processing.mp4')[R.result], 'PENDING');
assert.ok(!byName('old-renamed.mp4') && !byName('old.mp4'), 'pre-existing file ignored');
assert.ok(!byName('notes.txt'), 'non-video ignored');

const kids = (parent) => Object.values(files).filter(f => (f.parents || []).indexOf(parent) !== -1 && !f.trashed);
const passVik = kids(passId).find(f => f.name === 'Brutalist_Vikhyat_R');
assert.ok(passVik, 'Pass/Brutalist_Vikhyat_R exists');
const sc = kids(passVik.id);
assert.strictEqual(sc.length, 2, 'two shortcuts in Pass/Brutalist_Vikhyat_R');
assert.ok(sc.every(s => s.mimeType === 'application/vnd.google-apps.shortcut'));
assert.deepStrictEqual(sc.map(s => s.shortcutDetails.targetId).sort(), [good.id, tall.id].sort());
assert.deepStrictEqual(good.parents, [vik.id], 'original not moved');
const failLik = kids(failId).find(f => f.name === 'Brutalist_Likhith');
assert.strictEqual(kids(failLik.id).length, 1);
assert.match(kids(failLik.id)[0].description, /FAIL — 1920×1080 is 16:9 but not 4K/);

// Second run: the shortcuts and mirror folders it created are changes too; none may be logged.
const rowsBefore = grid.length;
S.run();
assert.strictEqual(grid.length, rowsBefore, 'second run adds no rows');
assert.strictEqual(kids(passVik.id).length, 2, 'no duplicate shortcuts');

// A Fellow renames a video that was already checked: a change, but not a new video.
Drive.Files.update({ name: 'reel-final.mp4' }, good.id);
S.run();
assert.strictEqual(grid.length, rowsBefore, 'renaming a checked video adds no row');

// A video deleted while still waiting for Drive is marked GONE, not checked.
const doomed = video('doomed.mp4', lik.id);
S.run();
assert.strictEqual(byName('doomed.mp4')[R.result], 'PENDING');
files[doomed.id].trashed = true;
S.run();
assert.strictEqual(byName('doomed.mp4')[R.result], 'GONE');

// Someone drops a real video straight into Pass/<Fellow>: it is the script's area, never checked.
video('dropped-in-pass.mp4', passVik.id, 3840, 2160);
S.run();
assert.ok(!byName('dropped-in-pass.mp4'), 'videos inside Pass/Fail are ignored');

// A run that died after making a shortcut but before logging it: the row is still PENDING.
byName('reel.mp4')[R.result] = 'PENDING';
S.run();
assert.strictEqual(byName('reel.mp4')[R.result], 'PASS');
assert.strictEqual(kids(passVik.id).filter(f => f.mimeType.indexOf('shortcut') !== -1).length, 2, 'existing shortcut reused');

// Drive finishes processing the slow one; it is 4K portrait.
files[slow.id].videoMediaMetadata = { width: 2160, height: 3840 };
S.run();
assert.strictEqual(byName('processing.mp4')[R.result], 'PASS');
assert.ok(kids(passId).find(f => f.name === 'Brutalist_Likhith'), 'Pass/Brutalist_Likhith created on demand');

// The Fellow renames their folder; the mirror follows on the next result.
Drive.Files.update({ name: 'Brutalist_Vikhyat_R_renamed' }, vik.id);
video('second.mp4', vik.id, 3840, 2160);
vm.runInContext('for (const k in folderMemo_) delete folderMemo_[k]; for (const k in mirrorMemo_) delete mirrorMemo_[k];', sandbox);   // a new run starts with empty memos
S.run();
assert.strictEqual(files[passVik.id].name, 'Brutalist_Vikhyat_R_renamed', 'mirror renamed');
assert.strictEqual(kids(passVik.id).filter(f => f.mimeType.indexOf('shortcut') !== -1).length, 3);
assert.strictEqual(kids(passId).length, 2, 'no second mirror folder');

// Never more than one mirror per Fellow, never a shortcut outside Pass/Fail.
const shortcuts = Object.values(files).filter(f => f.mimeType === 'application/vnd.google-apps.shortcut');
assert.ok(shortcuts.every(s => [passId, failId, store.PASS_ID, store.FAIL_ID].indexOf(files[s.parents[0]].parents[0]) !== -1));

// Results kept outside the shared folder (RESULTS_FOLDER_ID): Pass and Fail are created there.
add({ id: 'RES', name: 'HAI 4K results', mimeType: FOLDER, parents: ['elsewhere'], capabilities: { canAddChildren: true } });
store.RESULTS_FOLDER_ID = 'RES';
S.setup();
assert.strictEqual(files[store.PASS_ID].parents[0], 'RES', 'Pass created in the results folder');
assert.strictEqual(files[store.FAIL_ID].parents[0], 'RES', 'Fail created in the results folder');
assert.strictEqual(triggers.length, 1, 'setup again still leaves one timer');
const outside = add({ name: 'private.mp4', mimeType: 'video/mp4', parents: [lik.id],
  createdTime: new Date(Date.now() + 2000).toISOString(), videoMediaMetadata: { width: 1920, height: 1080 } });
S.run();
assert.strictEqual(byName('private.mp4')[R.result], 'FAIL');
const resFailLik = kids(store.FAIL_ID).find(f => f.name === 'Brutalist_Likhith');
assert.ok(resFailLik && kids(resFailLik.id).some(s => s.shortcutDetails.targetId === outside.id), 'shortcut lands in RES/Fail/Brutalist_Likhith');

S.teardown();
assert.strictEqual(triggers.length, 0);
console.log('simulation passed: ' + (grid.length - 1) + ' log rows, ' + shortcuts.length + ' shortcuts');
