// Config.js — settings live in Project Settings → Script properties, so the same code
// runs unchanged in the test account and in the YouTube HAI account.
//
// You set:   ROOT_FOLDER_ID   the shared folder (the test folder first, HAI Brutalist Videos later)
// Optional:  RESULTS_FOLDER_ID  where Pass and Fail live (default: inside ROOT_FOLDER_ID).
//                             A separate folder keeps results private to whoever it is shared with.
//            SKIP_FOLDERS     comma-separated top-level folder names that are not Fellows
//            INTERVAL_MIN     1, 5, 10, 15 or 30 (default 10)
//            WAIT_HOURS       how long to wait for Drive to read a video's size (default 24)
//            COLLECT          'changes' (default) or 'query' (fallback, see README)
// setup() writes: PASS_ID, FAIL_ID, LOG_SHEET_ID, PAGE_TOKEN, SETUP_AT, LAST_RUN

const PASS_NAME = 'Pass';
const FAIL_NAME = 'Fail';
const SHORTCUT_MIME = 'application/vnd.google-apps.shortcut';
const FOLDER_MIME = 'application/vnd.google-apps.folder';
const RUN_BUDGET_MS = 4.5 * 60 * 1000;   // Apps Script stops a run at 6 minutes

function props_() {
  return PropertiesService.getScriptProperties();
}

function cfg_() {
  const p = props_().getProperties();
  if (!p.ROOT_FOLDER_ID) {
    throw new Error('Set ROOT_FOLDER_ID in Project Settings → Script properties first.');
  }
  return {
    rootId: p.ROOT_FOLDER_ID.trim(),
    resultsId: (p.RESULTS_FOLDER_ID || p.ROOT_FOLDER_ID).trim(),
    skip: parseList(p.SKIP_FOLDERS),
    intervalMin: Number(p.INTERVAL_MIN || 10),
    waitHours: Number(p.WAIT_HOURS || 24),
    collect: p.COLLECT || 'changes',
    passId: p.PASS_ID,
    failId: p.FAIL_ID,
    logSheetId: p.LOG_SHEET_ID,
    setupAt: p.SETUP_AT ? Number(p.SETUP_AT) : 0,
  };
}
