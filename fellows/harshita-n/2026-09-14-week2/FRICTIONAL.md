# FRICTIONAL — Week 2 (Sep 14–18, 2026)

> Written retrospectively on 2026-12-04, not written live that week.

## 2026-09-14 — 4 videos, continuing from Week 1's setup

**What was worked on:** 4 videos this week (`3-rules-ai-design.mp4`,
`human-in-the-loop.mp4`, `right-input-for-ai.mp4`,
`will-ai-replace-designers.mp4`), continuing from Week 1's toolkit setup.

**What was tried / expected:** Rendering a batch of 15 Remotion beats for
`human-in-the-loop`, expecting a normal multi-minute render.

**Where it resisted:**
- The render hung for 4+ hours with no output — diagnosed as a wrong-tool
  mixup (`./art vertical` was being used on content that didn't need it).
- Separately discovered the `./art final` gate kept failing on an
  "underfill" density defect across shared components used by every reel,
  not just this one.
- Also found `./art vertical` is meant for deriving a 9:16 companion from
  an existing 16:9 reel, not for natively-portrait reels, after creating a
  broken double-suffixed scaffold by using it incorrectly on one reel.

**What Claude contributed:** Diagnosed the stuck render, identified and
cleaned up the wrong-tool scaffold, confirmed the underfill issue was
systemic across shared components (not a one-off), and built out each
video's beat sheet, narration, audio, and compiled previz.

**What's understood now / still open:** The underfill defect was still
unresolved at the end of this week — review cuts were used in place of
strict final exports; a proper fix wasn't done until a later week.
