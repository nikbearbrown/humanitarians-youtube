# FRICTIONAL — The Middle Gets Lost

Append-only. Newest entry at the bottom.

Built 13 October 2026 alongside `hai-strawberry-tokens`, on the machinery from the last
round (word clock, pre-check, sequential 4K pipeline). Shared build friction is logged here.

---

## 2026-10-13 — The numbers come from the paper's own tables

**Tried / expected.** The famous figure for this study is a U-shaped chart. I wanted the
on-screen chart to be the paper's data, not a sketch of a U.

**What I did.** Read the values from Liu et al.'s appendix tables (Table 6, 20 documents):
75.8 / 57.2 / 53.8 / 55.4 / 63.2 for GPT-3.5-Turbo, plus the closed-book 56.1% from Table 1.
The strongest beat — the model does *worse* with the answer in the middle than with no
documents at all — is in the paper's own introduction, so the reel can say it plainly.

**Kept honest.** The study tested 2023 models. The reel says so and makes no claim about
newer ones; `FACTCHECK.md` lists what was cut for the same reason.

---

## 2026-10-13 — The pre-check earned its keep again

Before any 4K render, `tools/precheck.sh` found, across both ratios:

- source lines 0.05–0.2 units below the safe area (bottom gap must be at least 0.6);
- a value label touching the chart's axis line, and two labels past the 9:16 side edge;
- a title overlapping a label in the 9:16 list scene;
- the "In practice" scene too empty at its halfway point (Gate V samples there);
- two scenes Gate A could not run at all: its stub has no `np`, and a `max()` on positions
  fails because the stub returns objects, not numbers.

All fixed at source; every scene then passed every gate in both ratios.

**Also mine.** Dimming the 19 distractor documents with `set_opacity` also filled them, so
they became solid grey blocks — and in 9:16 the paler outline then fell just under Gate V's
contrast line. The fix was to change only the outline colour. Only looking at frames caught
the grey blocks; the contrast fail came from the gate.

---

## 2026-10-13 — My own tool, two bugs

The pre-check's lead-in test built a Windows path by pasting a Git Bash path (`/c/Users/...`)
into Python, which read it as `C:\c\Users\...`. My first fix broke the quoting instead. Second
fix: convert with `cygpath -m` and keep single quotes. I also made the pre-check safe to run on
both reels at once (it shared temp files between runs).

---

## 2026-10-13 — The laptop went into standby mid-build

**What happened.** The 9:16 build of this reel stalled from 19:58 to 22:30. The power log shows
Modern Standby from 19:58, a brief wake at 21:32, and power-source changes — the session's
keep-awake lets go once the session has been idle a few minutes, which a long build looks like.

**What I did next.** A small helper asks Windows not to idle-sleep while the build runs (the
same request a video renderer makes; no settings changed) and releases when the build log says
it is done. Finished scenes stay slotted, so the resumed build lost nothing.
