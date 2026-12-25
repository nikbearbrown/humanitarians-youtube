// Folders.js — reading the folder chain under Pass, and creating the TooLargeForUpload mirror.

const folderMemo_ = {};

function folderInfo_(id) {
  if (folderMemo_[id] !== undefined) return folderMemo_[id];
  let info = null;
  try {
    const f = Drive.Files.get(id, { fields: 'id,name,parents', supportsAllDrives: true });
    info = { id: f.id, name: f.name, parent: (f.parents || [])[0] || null };
  } catch (e) {
    info = null;   // a folder this account cannot see, so it is not under Pass
  }
  folderMemo_[id] = info;
  return info;
}

// Folder names from the file's own folder up to (not including) passFolderId, and the id
// of the top-level folder directly under Pass (the Fellow folder). null if not under Pass.
function chainToRoot_(file, passFolderId) {
  const names = [];
  let topId = null;
  let id = (file.parents || [])[0];
  for (let depth = 0; id && depth < 30; depth++) {
    if (id === passFolderId) return { names: names, topId: topId };
    const f = folderInfo_(id);
    if (!f) return null;
    names.push(f.name);
    topId = f.id;
    id = f.parent;
  }
  return null;
}

function findOne_(q) {
  const res = Drive.Files.list({
    q: q, fields: 'files(id,name)', pageSize: 1,
    supportsAllDrives: true, includeItemsFromAllDrives: true,
  });
  return (res.files || [])[0] || null;
}

function quote_(s) {
  return "'" + String(s).replace(/\\/g, '\\\\').replace(/'/g, "\\'") + "'";
}

function createFolder_(name, parentId, appProperties) {
  return Drive.Files.create(
    { name: name, mimeType: FOLDER_MIME, parents: [parentId], appProperties: appProperties },
    null, { supportsAllDrives: true, fields: 'id,name' });
}

// TooLargeForUpload, directly inside the Pass folder. Reuses one that already exists.
function topFolder_(parentId, name) {
  const found = findOne_(quote_(parentId) + " in parents and mimeType='" + FOLDER_MIME +
    "' and trashed=false and name=" + quote_(name));
  return (found || createFolder_(name, parentId, { haiUpload: 'result' })).id;
}

// TooLargeForUpload/<Fellow folder name>. The mirror remembers which Fellow folder it
// belongs to (appProperties.fellowId), so a renamed Fellow folder is followed.
const mirrorMemo_ = {};

function mirrorFolder_(topName, passFolderId, fellowId, fellowName) {
  const topId = topFolder_(passFolderId, topName);
  const key = topId + '/' + fellowId;
  if (mirrorMemo_[key]) return mirrorMemo_[key];

  const base = quote_(topId) + " in parents and mimeType='" + FOLDER_MIME + "' and trashed=false";
  const tag = { haiUpload: 'mirror', fellowId: fellowId };
  let found = findOne_(base + " and appProperties has { key='fellowId' and value=" + quote_(fellowId) + ' }');
  if (!found) {
    found = findOne_(base + ' and name=' + quote_(fellowName));
    if (found) Drive.Files.update({ appProperties: tag }, found.id, null, { supportsAllDrives: true });
  }
  if (found && found.name !== fellowName) {
    Drive.Files.update({ name: fellowName }, found.id, null, { supportsAllDrives: true });
  }
  if (!found) found = createFolder_(fellowName, topId, tag);
  mirrorMemo_[key] = found.id;
  return found.id;
}

// A shortcut to the original (too-large) video, for a human to see. Takes no storage;
// the original is never touched. If a run died after creating it but before logging it,
// the existing shortcut is reused rather than duplicated.
function createShortcut_(parentId, file, description) {
  const existing = findOne_(quote_(parentId) + " in parents and mimeType='" + SHORTCUT_MIME +
    "' and trashed=false and appProperties has { key='sourceId' and value=" + quote_(file.id) + ' }');
  if (existing) return existing.id;
  return Drive.Files.create({
    name: file.name,
    mimeType: SHORTCUT_MIME,
    shortcutDetails: { targetId: file.id },
    parents: [parentId],
    description: description,
    appProperties: { haiUpload: 'shortcut', sourceId: file.id },
  }, null, { supportsAllDrives: true, fields: 'id' }).id;
}
