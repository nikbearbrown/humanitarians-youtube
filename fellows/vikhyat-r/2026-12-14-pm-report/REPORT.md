# PM Report — Week of December 14, 2026

**Project manager:** Vikhyat R.
**Projects supervised:** 1 — YouTube Agents (video intake, quality checks and publishing automation)
**Owner:** Vikhyat R. (PM, owns intake, quality checks and upload) · **Team:** Likhith R. · coordinating with Heet K. and Varun on shared analytics

| Project | Progress this week | Evidence reviewed | Blocker or gap | Next action, owner and date |
| --- | --- | --- | --- | --- |
| [YouTube Agents](https://github.com/nikbearbrown/youtube-seo/tree/humanitarians-video-preflight) | Handover from Sanjana completed; I became PM. Preflight starter run offline: 8/8 tests pass; real 4K masters pass in both orientations; 1080p, 4096×2160 and wrong-orientation files fail. Existing pipeline mapped against the implementation plan. | [My weekly report](../2026-12-14-weekly-report/REPORT.md) · [Likhith R.'s weekly report](../../likhith-r/weekly-reports/2026-12-14-weekly-report/REPORT.md) (pull request [#660](https://github.com/nikbearbrown/humanitarians-youtube/pull/660)) · [preflight run](../2026-12-14-weekly-report/evidence/preflight-offline-run.txt) · [existing pipeline](../2026-12-07-drive-to-youtube-pipeline/README.md) | None. Platform access is in place (new account, submissions folder, YouTube Manager invite). The old Apps Script playlist issue Likhith R. reported is superseded by the redesigned upload stage in the plan. | Team meeting on scope and first tasks — Vikhyat R. and Likhith R., Dec 21 · Assign this sprint's tasks — Vikhyat R., Dec 22 · Agree catalog and metrics format — Heet K., Varun, Vikhyat R., Dec 23 |

## Plan to the first demo

The first demo shows one pass, one failure with a draft correction email, and one uncertain submission held for review. No live uploads or emails until the dry run has been reviewed.

| Week | Milestone | Done when |
|---|---|---|
| Dec 21 | Reuse (M1) | Preflight, Drive intake and upload code reconciled; fixtures ready |
| Dec 28 | Dry run on the approved folder (M2) | Each fixture routes correctly to PASS, FAIL or HOLD; Whisper report and draft emails produced; duplicate retry does nothing twice |
| Jan 4 | First demo, then one private pilot upload (M3) | Demo reviewed; one private upload; YouTube offers 2160p |
| Jan 11 | Approved automation and analytics handoff (M4) | Routine passes upload on the approved schedule; one shared catalog with Humanitarians and Medhavy reported separately |
