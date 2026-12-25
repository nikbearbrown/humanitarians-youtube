# VISUAL QC — The Workflow Is the Lesson

| Cut | Resolution | Duration | Slots |
|---|---|---|---|
| review cut | 3840×2160 @30 | 175.21 s (2:55) | 13/13, no slates |

**GATE V (final compile):** 26 frames sampled · BLOCKER 0 · MAJOR 0.
History: 0 MAJOR.

Frames were also read by eye at 15 / 50 / 85% of every beat (B01 at 50 / 70 / 90%) —
`qc-contact-sheet.png`. That review found defects the gate passed.

## Defects found and fixed

| Log # | What broke | How noticed | Change | Checked |
|---|---|---|---|---|
| 12 | corrections landed at ~85% of B01; film 6 B01 was 8.7 s (skill minimum 9 s) | a person, frames at 75% and 90% (GATE V passed film 6) | one sentence added to each B01's narration; B01 audio regenerated (13.0 s / 12.0 s) | frames at 50/70/90% — correction on screen by 70% |

Remaining: 0 BLOCKER, 0 MAJOR. One SKIN LINT warning stands deliberately: the outro is a
`ShowTellCard` layout, because `ClaudeTitleOutro` hardcodes another channel's handle.

## 2026-12-14 — B07 eyebrow corrected

B07's eyebrow read "FILM 1 BUILD", a label hardcoded in `build_films.py`. This film's
B07 shows the films 2–4 build loop, so it now reads "FILMS 2–4 BUILD". B07 re-rendered and the review cut recompiled:
GATE V 0 BLOCKER / 0 MAJOR, and B07 checked by eye. Films 2–4 keep "FILM 1 BUILD":
their B07 really is film 1's build.
