# VISUAL QC — Why Generators Recycle

| Cut | Resolution | Duration | Slots |
|---|---|---|---|
| review cut | 3840×2160 @30 | 164.5 s (2:44) | 13/13, no slates |

**GATE V (final compile):** 26 frames sampled · BLOCKER 0 · MAJOR 0.
History: 1 BLOCKER → 0.

I also read frames by eye at 15 / 50 / 85% of every beat, and B01 at 50 / 70 / 90%
(`qc-contact-sheet.png`). The gate caught one defect; frame review found two more that
the gate passed.

## Defects found and fixed — 2026-12-04

| What broke | How noticed | Change | Checked |
|---|---|---|---|
| B01 correction "means nothing about the prompt" ran past the right edge | GATE V BLOCKER `edge-bleed` at 85% | correction shortened: "it read every prompt" → "nothing" | B01 at 50/70/90%; correction on screen by 70%; gate clean |
| B00 terminal read "234 figures · 33 drawings". 33 is the number of repeat groups; the library has 83 distinct drawings counting singletons | frame review, B00 at 50% | line changed to "234 figures compared · 184 share 33 drawings"; narration was already right | B00 re-rendered |
| B07 eyebrow read "FILM 1 BUILD", hardcoded in `build_films.py` | frame review, B07 | eyebrow set to "WORKED EXAMPLE" in the sheet and in `build_films_7_8.py`; B07 prompt "pixel by pixel" changed to "shrunk to 64 px" to match the method | B07 re-rendered |

Remaining: 0 BLOCKER, 0 MAJOR. One SKIN LINT warning stands deliberately: the outro is a
`ShowTellCard` layout, because `ClaudeTitleOutro` hardcodes another channel's handle.
Films 2–6 carry the same "FILM 1 BUILD" eyebrow on B07. Not yet fixed there.
