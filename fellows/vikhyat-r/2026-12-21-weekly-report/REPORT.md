# Weekly Report — Week of December 21, 2026

**Name:** Vikhyat R.
**Role:** Project Manager, YouTube Agents · AI Engineer
**Project:** [YouTube Agents](https://github.com/nikbearbrown/youtube-seo) — video intake, quality checks and publishing automation
**Project manager:** Self (Vikhyat R.) for YouTube Agents
**Hours:** 22 · [weekly-hours/2026-12-21-weekly-hours.md](../weekly-hours/2026-12-21-weekly-hours.md)
**Presentation:** No slides this week; the first demo is planned for January 4.
**Blockers:** (1) the earlier pipeline is failing for some videos (summary item 6), and I do not have access to the Apps Script project that runs it, which is owned by the channel's YouTube account; (2) tracing evidence from a Fellow's beat sheet to their published video (section 1).
**Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
**PM report:** [2026-12-21-pm-report/REPORT.md](../2026-12-21-pm-report/REPORT.md)

## Summary

1. **Agreed the pipeline flow with Likhith R.** over several meetings, starting December 21.
2. **Met Heet K. and Varun N.** and agreed to work together on shared analytics and shared data exports, so that what our pipeline uploads feeds the channel review, and their insights come back to us for YouTube SEO. I sent Varun N. the channel's 90-day YouTube Studio exports (five breakdowns), shared privately and kept out of GitHub.
3. **Recommended moving the whole pipeline to Python**, in the youtube-seo repository, without Apps Script's limits on file size and run time. The current Apps Script intake (which watches the submissions folder and logs every submission in a Sheet) keeps running while the Python version is built alongside it; we switch over after the pilot. The Python version watches the folder, runs ffprobe and Whisper locally, writes PASS, FAIL or HOLD to the log and handles the private upload. It needs a machine to run on, but not one that is always on: whenever it starts, it picks up any submissions that arrived while it was off.
4. **Started the Whisper transcript check and the draft revision email** for videos that fail the checks (in progress).
5. **Coordinated with Akshay C. and Jainil S.**, who are building the post-review notification that emails Fellows when their videos are live. They have a list linking each Fellow to their Drive folder, which can help our email step.
6. **Checked the earlier pipeline's uploads** with Likhith R. on December 24: some videos reach the private playlist, but others do not, and the log Sheet shows errors for them. Fixing it needs access to the Apps Script project.
7. **Sent an update to Prof. Brown** (December 24) covering all of the above, the blocker below, and access requests: Apps Script editor access, write access to youtube-seo for Likhith R. and me, and write access to the fellows repository so I can merge my own pull requests.
8. **Two videos:** *Test, Don't Guess* (an explainer of YouTube's official title and thumbnail A/B testing guidance) and *From Drive to Data* (this week's progress update on the YouTube Agents project).

## 1. Blocker: tracing the evidence

We can match each video to the Fellow who uploaded it, from their Drive folder. A Fellow's beat sheet, however, only reaches GitHub when their pull request is merged, and we cannot know when that will happen. This makes it hard to match beat sheets with published videos reliably, which the transcript check needs. It is included in my update to Prof. Brown.

## 2. Pipeline design

| Stage | Where it runs | Status |
|---|---|---|
| Intake: watch the submissions folder, log each submission | Apps Script today; Python after the pilot | Working; Python version to be built alongside |
| Probe: ffprobe on the real file | Python | Preflight starter tested; to be connected |
| Transcript: Whisper, compared with the script | Python | In progress; blocked by evidence tracing |
| Route: PASS / FAIL / HOLD; draft revision email | Python | Draft email in progress |
| Upload: private, then verify 2160p | Python (YouTube API) | Planned (pilot after the demo); needs the account owner's approval for API access |
| Analytics: shared catalog and data exports | With Heet K. and Varun N. | Agreed this week |

The Python version needs a machine to run on. For the long term that may be a shared machine at HAI, or alternatively a small paid cloud service; this is a decision for Prof. Brown.

## 3. Two videos

| Video | Source | Folder | Video |
|---|---|---|---|
| Test, Don't Guess (1:44) | YouTube Help, [*A/B test titles & thumbnails*](https://support.google.com/youtube/answer/16391400) (official guidance) | [2026-12-22-test-dont-guess/](../2026-12-22-test-dont-guess/) | [Drive folder](https://drive.google.com/drive/folders/1uELafW7cAdm-vEVPATJHV5FHagkYffl5) |
| From Drive to Data (1:55) | The [youtube-seo repository](https://github.com/nikbearbrown/youtube-seo): README at `7325c52`, pipeline plan and preflight starter at `82c88d9`, open PR #2 | [2026-12-23-drive-to-data/](../2026-12-23-drive-to-data/) | [Drive folder](https://drive.google.com/drive/folders/1uELafW7cAdm-vEVPATJHV5FHagkYffl5) |

Both are 12 beats, delivered at 3840×2160 and 2160×3840, built with the Brutalist toolkit (Codex for the build, Kokoro `am_onyx` narration). *From Drive to Data* is this week's progress-update video:
- It shows only what is real. The preflight starter's 8 tests pass, and our synthetic 4K test file passes while the 1080p, 4096-wide and no-audio files fail.
- The channel review runs on the repository's own fictional data.
- Everything not yet built is labelled as planned, and the dates are labelled as targets.

I checked every claim in its `FACTCHECK.md` against the pinned repository files, and reviewed frames from both ratios.

## Next steps (first demo by January 4)

- **Dry run by December 28:** test files for every case (good 4K, 1080p, no audio, silent, wrong orientation, no manifest), each routed to PASS, FAIL or HOLD.
- **Python version:** watch the submissions folder, run ffprobe and Whisper, write the result to the log; built alongside the current Apps Script.
- **Follow up with Prof. Brown** on the access requests and his decisions (machine, Python migration, the Fellows email idea).
- **Fix the failing uploads** once I have access to the Apps Script project: read the errors in the log Sheet and the run history.
- **Draft revision email:** finish the template for FAIL results; drafts only, no live emails.
- **Shared analytics:** Varun N. confirms the exports load into the analytics marts and lists any missing data points.
- **Demo on January 4:** one pass, one failure with a draft revision email, and one video held for review.
