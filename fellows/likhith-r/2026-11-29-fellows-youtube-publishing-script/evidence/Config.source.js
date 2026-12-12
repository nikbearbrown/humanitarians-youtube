// Config.js — settings live in Project Settings -> Script properties, so the same code
// runs unchanged in a test project and in the real HAI publish project.
//
// You set:   PASS_FOLDER_ID   Part 1's Pass folder id (its PASS_ID script property value)
//            PLAYLIST_ID      the target YouTube private playlist id
// Optional:  MAX_UPLOAD_MB    files larger than this are routed to TooLargeForUpload
//                             instead of being uploaded (default 45; stays under Apps
//                             Script's ~50MB fetch/blob ceiling)
//            INTERVAL_MIN     1, 5, 10, 15 or 30 (default 10)
//            COLLECT          'changes' (default) or 'query' (fallback, see README)
// setup() writes: LOG_SHEET_ID, PAGE_TOKEN, SETUP_AT, LAST_RUN

const TOO_LARGE_NAME = 'TooLargeForUpload';
const SHORTCUT_MIME = 'application/vnd.google-apps.shortcut';
const FOLDER_MIME = 'application/vnd.google-apps.folder';
const RUN_BUDGET_MS = 4.5 * 60 * 1000;   // Apps Script stops a run at 6 minutes
const MAX_ATTEMPTS = 5;

function props_() {
  return PropertiesService.getScriptProperties();
}

function cfg_() {
  const p = props_().getProperties();
  if (!p.PASS_FOLDER_ID) throw new Error('Set PASS_FOLDER_ID in Project Settings -> Script properties first.');
  if (!p.PLAYLIST_ID) throw new Error('Set PLAYLIST_ID in Project Settings -> Script properties first.');
  const maxUploadMB = Number(p.MAX_UPLOAD_MB || 45);
  if (!Number.isFinite(maxUploadMB) || maxUploadMB <= 0) {
    throw new Error('MAX_UPLOAD_MB must be a positive number, got: ' + p.MAX_UPLOAD_MB);
  }
  return {
    passFolderId: p.PASS_FOLDER_ID.trim(),
    playlistId: p.PLAYLIST_ID.trim(),
    maxUploadMB: maxUploadMB,
    intervalMin: Number(p.INTERVAL_MIN || 10),
    collect: p.COLLECT || 'changes',
    logSheetId: p.LOG_SHEET_ID,
    setupAt: p.SETUP_AT ? Number(p.SETUP_AT) : 0,
  };
}
