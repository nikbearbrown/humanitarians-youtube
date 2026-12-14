// Debug.js — explain() says why a shortcut was or wasn't picked up. It changes nothing.
// Put the file name below, pick "explain" in the function list, click Run, read the Execution log.

const EXPLAIN_NAME = 'MCPProtocol_LikhithR.mp4';

function explain() {
  const c = cfg_();
  const logged = new Set(readLog_(logSheet_(c)).map(function (r) { return String(r[COL.shortcutId]); }));
  const res = Drive.Files.list({
    q: "mimeType='" + SHORTCUT_MIME + "' and name=" + quote_(EXPLAIN_NAME) + ' and trashed=false',
    fields: 'files(' + FILE_FIELDS + ')',
    supportsAllDrives: true, includeItemsFromAllDrives: true,
  });
  const found = res.files || [];
  Logger.log('%s shortcut(s) named "%s". Setup was at %s.', found.length, EXPLAIN_NAME, new Date(c.setupAt).toISOString());
  found.forEach(function (f) {
    const chain = chainToRoot_(f, c.passFolderId);
    Logger.log([
      'id: ' + f.id,
      'created: ' + f.createdTime + (Date.parse(f.createdTime) < c.setupAt ? '  <- before setup, ignored' : ''),
      'folder: ' + (chain ? (chain.names.slice().reverse().join(' / ') || '(directly in Pass, no Fellow)') : 'NOT under PASS_FOLDER_ID'),
      'own output: ' + (f.appProperties && f.appProperties.haiUpload ? 'yes, ignored' : 'no'),
      'in the log: ' + (logged.has(f.id) ? 'yes' : 'no'),
    ].join('\n   '));
  });

  // Look at the changes waiting for the next run, without moving the saved position.
  const ch = listChanges_(props_().getProperty('PAGE_TOKEN'), {
    pageSize: 100, includeItemsFromAllDrives: true, supportsAllDrives: true,
    fields: 'changes(fileId,file(name,mimeType))',
  });
  const list = (ch.changes || []).map(function (x) { return (x.file && x.file.name) || x.fileId; });
  Logger.log('Changes waiting for the next run: %s', list.length ? list.join(', ') : 'none');
}
