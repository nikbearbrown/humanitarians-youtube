# FRICTIONAL — Drive-to-YouTube publishing pipeline

Append-only. Newest entry at the bottom.

---

## 2026-10-09 — Part 1 designed and built

**Tried and expected.** An Apps Script that checks every new Fellow video for exact 4K and sorts it, so the content lead no longer has to upload a video to YouTube to learn its resolution.

**Where it resisted.** The Fellow folder is a shared folder, not a Shared drive, so copies of every video would have filled the running account's 15 GB. Drive also fills in a video's size only after it has processed the upload.

**What I did next.** Shortcuts instead of copies; a WAIT state that retries for up to 24 hours before failing a video Drive can't read. Settings moved to Script properties so the same code runs in a test account and the HAI account.

**Contributions.** Claude Code wrote the code and the tests from my design decisions (shortcuts, no week folders, Pass/Fail mirroring each Fellow folder, results in a separate folder). Tested with Likhith uploading from his account.

---

## 2026-11-06 — Part 1 deployed in the HAI YouTube account

Sanjana deployed it in the HAI YouTube Google account. She had created Pass and Fail by hand before `setup` ran; the script reuses an existing folder with the exact name, so there were no duplicates. Validated by Sanjana as working well on 2026-11-10.

Checked Google's YouTube Data API documentation before Part 2: since 2026-06-01 uploads have their own quota (100 per day), and since 2026-11-02 uploads from unreviewed projects are no longer locked to Private, but now default to Public unless a privacy setting is sent. So Part 2 must always send Private explicitly.

---

## 2026-12-06 — Part 2 working; fixes and reliability (backfill week)

Part 2, built with Likhith, uploads Pass videos to the HAI channel as Private and adds them to the private playlist. Fixed issues found while running the scripts and checked that the pipeline runs end to end without mistakes.

---

## 2026-12-07 — Fixes in progress, code published

**Still open.**
- Uploaded videos must be editable by the channel owner so they can be made public.
- An "Uploaded" subfolder beside Pass and Fail: the shortcut moves there after upload, so the script (which only reads Pass) never uploads a video twice.

**Published.** Part 1 code and tests in this folder as evidence of the work, with folder IDs and account details kept out of the code (they live in Script properties). One test used my full name as a sample folder name; it now uses a placeholder, and the tests still pass.
