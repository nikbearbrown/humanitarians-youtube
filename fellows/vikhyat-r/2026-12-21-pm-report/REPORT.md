# PM Report — Week of December 21, 2026

**Project manager:** Vikhyat R.
**Projects supervised:** 1 — YouTube Agents (video intake, quality checks and publishing automation)
**Owner:** Vikhyat R. (PM, owns intake, quality checks and upload) · **Team:** Likhith R. · coordinating with Heet K. and Varun N. (shared analytics) and Akshay C. and Jainil S. (post-review notification)

| Project | Progress this week | Evidence reviewed | Blocker or gap | Next action, owner and date |
| --- | --- | --- | --- | --- |
| [YouTube Agents](https://github.com/nikbearbrown/youtube-seo) | Pipeline flow agreed with Likhith R.; recommended moving the whole pipeline to Python, keeping the Apps Script intake running until the switch after the pilot. Whisper check and draft revision email started. Shared analytics agreed with Heet K. and Varun N.; 90-day channel exports (five breakdowns) sent privately to Varun N. Coordination started with Akshay C. and Jainil S. on Fellow notifications. | [My weekly report](../2026-12-21-weekly-report/REPORT.md) · Likhith R.'s weekly report (his pull request for this week is to follow) · [youtube-seo PR #2](https://github.com/nikbearbrown/youtube-seo/pull/2) (Varun N., open) · [progress video folder](../2026-12-23-drive-to-data/) | **Blocker:** the earlier pipeline is failing for some videos: some reach the private playlist, others do not, with errors in the log Sheet; nobody on the team has access to its Apps Script project since Sanjana left. **Blocker:** beat sheets reach GitHub only when a Fellow's pull request is merged, so they cannot be matched reliably to published videos. **Gaps:** the Python version needs a machine to run on (shared HAI machine or a small paid cloud service; Prof. Brown to decide); no write access to youtube-seo for Likhith R. and me (requested from Prof. Brown on Dec 24). | Test files for every case — Likhith R., Dec 27 · Read the log Sheet errors for the failed uploads — Vikhyat R. and Likhith R., Dec 26 · Follow up on access requests sent to Prof. Brown on Dec 24 — Vikhyat R., Dec 28 · Python version of intake and checks — Vikhyat R., Dec 28 · Draft revision email template — Vikhyat R. and Likhith R., Dec 28 · Confirm the exports load into the analytics marts and list any missing data points — Varun N., Dec 28 · Dry run — team, Dec 28 |

## Plan to the first demo

| Week | Milestone | Status |
|---|---|---|
| Dec 21 | Reuse (M1) | Done: Apps Script intake kept; preflight starter tested; pipeline split agreed |
| Dec 28 | Dry run (M2) | In progress: test files, Python check script, draft revision email |
| Jan 4 | First demo, then one private pilot upload (M3) | Planned |
| Jan 11 | Approved automation and shared analytics (M4) | Planned, with Heet K. and Varun N. |
