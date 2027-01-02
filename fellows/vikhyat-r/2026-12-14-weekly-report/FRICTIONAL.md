# FRICTIONAL — Weekly report, week of December 14, 2026

Append-only. Newest entry at the bottom.

---

## 2026-12-18 — New role, same pipeline

Sanjana left on December 11, and I am now project manager of the YouTube Agents project. Prof. Brown asked us to start from the preflight branch in the YouTube SEO repository and keep what already works from our own pipeline, so the first step was to run his starter on real files rather than plan in the abstract. It ran cleanly on Windows: 8/8 tests, and the five probes behaved as expected.

The main difference I found is where the work runs. Our existing intake and upload run as Google Apps Script inside Drive, which can't run ffprobe or Whisper. The probe and transcript stages need a machine that can download the file. Deciding how the two fit together is the first design decision for next week.

All of this week's checks used local files only, which is what the plan asks for at this stage.

---

## 2026-12-20 — Videos and the plan to January 4

This week's two explainers were finished and verified on December 15, so they are added to this report. The new work in the YouTube SEO repository starts with three things before the January 4 demo: the preflight checks, the Whisper transcript check, and a careful look at what our earlier pipeline already does that the new one can reuse.

---

## 2026-12-20 — Old fixes cleared, scope moves to the new plan

Platform access is now in place. The two remaining fixes to the old Apps Script pipeline are cleared, and the playlist step Likhith R. was testing is superseded: the YouTube SEO plan redesigns the upload stage (private, resumable, 2160p check), so we will build there rather than patch the old step. The preflight branch and plan are a starting point we can refine as we go.
