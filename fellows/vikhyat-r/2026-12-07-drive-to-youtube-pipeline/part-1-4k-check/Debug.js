// Debug.js — explain() says why a video was or wasn't picked up. It changes nothing.
// Put the file name below, pick "explain" in the function list, click Run, read the Execution log.

const EXPLAIN_NAME = 'new-PASS-4k-16x9.mp4';

function explain() {
  const c = cfg_();
  const logged = new Set(readLog_(logSheet_(c)).map(function (r) { return String(r[COL.fileId]); }));
  const res = Drive.Files.list({
    q: 'name=' + quote_(EXPLAIN_NAME) + ' and trashed=false',
    fields: 'files(' + FILE_FIELDS + ',videoMediaMetadata)',
    supportsAllDrives: true, includeItemsFromAllDrives: true,
  });
  const found = res.files || [];
  Logger.log('%s file(s) named "%s". Setup was at %s.', found.length, EXPLAIN_NAME, new Date(c.setupAt).toISOString());
  found.forEach(function (f) {
    const chain = chainToRoot_(f, c.rootId);
    const v = f.videoMediaMetadata || {};
    Logger.log([
      'id: ' + f.id,
      'type: ' + f.mimeType + (isVideo(f.mimeType) ? '' : '  <- not a video, ignored'),
      'created: ' + f.createdTime + (Date.parse(f.createdTime) < c.setupAt ? '  <- before setup, ignored' : ''),
      'folder: ' + (chain ? (chain.names.slice().reverse().join(' / ') || '(directly in the root)') : 'NOT under ROOT_FOLDER_ID'),
      'size: ' + (v.width ? v.width + '×' + v.height : 'not read by Drive yet'),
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
