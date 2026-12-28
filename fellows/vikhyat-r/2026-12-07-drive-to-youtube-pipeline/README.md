# Drive-to-YouTube publishing pipeline

**Team:** YouTube team · **Project manager:** Sanjana R.
**Built by:** Part 1 — Vikhyat R. (with Claude Code) · Part 2 — Likhith R. and Vikhyat R. · Deployed in the HAI YouTube Google account by Sanjana R.

Fellows upload their weekly videos to a shared Google Drive folder. Before this pipeline, the content lead found out whether a video was really 4K only by uploading it to YouTube, and every upload to the channel's private playlist was done by hand. The pipeline does both automatically.

```text
Fellow uploads a video to the shared Drive folder
        │
        ▼
Part 1 — 4K check (every 10 min)
  reads the file's real resolution
        ├── exactly 3840×2160 or 2160×3840 ──► Pass/<Fellow>/   (shortcut)
        └── anything else ───────────────────► Fail/<Fellow>/   (shortcut, reason in the log)
        │
        ▼
Part 2 — upload (watches Pass)
  size check ──► upload to YouTube as Private ──► add to the private playlist
        │
        ▼
Uploaded/<Fellow>/   (planned: shortcut moves here after upload, so nothing is uploaded twice)
```

## Status

| Part | What it does | Status |
|---|---|---|
| Part 1 — 4K check | Sorts every new video into Pass or Fail | **Live** in the HAI YouTube account; validated by the project manager |
| Part 2 — upload | Uploads Pass videos to YouTube as Private and adds them to the playlist | **Working end to end**; fixes in progress |
| Fix: editable uploads | Channel owner can change an upload from Private to Public | in progress |
| Fix: "Uploaded" subfolder | Deduplication: shortcut moves Pass → Uploaded after upload | in progress |

## Part 1 — 4K check

Code: [part-1-4k-check/](part-1-4k-check/) · test results: [evidence/test-output.txt](evidence/test-output.txt)

- **Runs every 10 minutes** (Apps Script time trigger). It reads Drive's change list since the last run, keeps new videos inside the root folder, and logs each one.
- **Rule:** PASS only at exactly 3840×2160 or 2160×3840. Anything else is FAIL with a reason (e.g. "1920×1080 is 16:9 but not 4K"). If Drive hasn't read a video's size yet, it waits and retries for up to 24 hours.
- **Shortcuts, not copies:** results are shortcuts in `Pass/<Fellow>` or `Fail/<Fellow>`, so they use no storage and the original never moves.
- **Log sheet:** one row per video (file, Fellow, size, result, reason), which also stops a video being checked twice.
- **Settings live in Script properties** (root folder, results folder, skip list, interval), so the same code runs in a test account and the real one. No folder IDs, sheet IDs or account details are in the code.
- **Tests:** `node test/rules.test.js` (16 tests of the pass/fail rules) and `node test/sim.test.js` (the whole flow against a fake Drive) both pass.

## Part 2 — upload to the private playlist

Built by Likhith R. and Vikhyat R.

- **Watches the Pass folder** for new shortcuts, using the same change-list approach as Part 1.
- **Size check first:** files over the upload limit (45 MB by default, under Apps Script's ~50 MB limit for one file) are routed to a `TooLargeForUpload` folder for a person to handle.
- **Uploads to YouTube as Private** with the YouTube Data API, saves the returned video ID, then adds the video to the target private playlist.
- **Never uploads twice:** the upload and the playlist step are tracked separately in its own log sheet, so if the playlist step fails, only that step is retried. Each row records its result: pending, uploaded, playlisted, too large, or failed, with the number of attempts.
- Settings (Pass folder, playlist, size limit, interval) live in Script properties.

## Notes

- Videos are always uploaded as **Private**; making them public is done by a person in YouTube Studio.
- Nothing in either script moves, renames or edits a Fellow's original file.
