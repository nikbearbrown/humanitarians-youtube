# SHOTLIST — fixing-the-agents-mistakes-and-testing-it-again

AI Debt Tracker, week 9. The typed work order: what each beat draws, which composition
draws it, and how long the measured narration gives it. Generated from `beat_sheet.json`
after the audio lock, so it cannot drift from what actually renders.

**12 beats · 8 body · 0 slates · 3:18.6 · 24 fps · 3840×2160 and 2160×3840.**

Every body beat is a native animated Remotion scene (REBUILD LAW). The Claude UI appears
at B00, B09, B10 and B11 only. The four source PNGs in this folder are reference and are
never slotted as media.

| Beat | In | Dur | Act | Lane | Composition | Origin | Motion |
|---|---|---|---|---|---|---|---|
| B00 | 0:00.0 | 16.85s | COLD OPEN | BOOKEND | `ClaudeComposerAsk` | proven-core | type-on |
| B01 | 0:16.9 | 17.51s | FIVE CAUSES | BODY | `W9Fixes` | reel-local | stagger |
| B02 | 0:34.4 | 18.15s | PRACTICE DATA | BODY | `W9Dev` | reel-local | grow |
| B03 | 0:52.5 | 16.13s | OPENED ONCE | BODY | `W9Freeze` | reel-local | fill |
| B04 | 1:08.6 | 17.24s | UNSEEN DATA | BODY | `W9Test` | reel-local | diverge |
| B05 | 1:25.9 | 18.37s | WHERE IT HOLDS | BODY | `W9Groups` | reel-local | stagger |
| B06 | 1:44.2 | 16.38s | WHERE THE GAIN CAME FROM | BODY | `W9Gains` | reel-local | grow |
| B07 | 2:00.6 | 18.88s | WHAT IT COST | BODY | `W9Scope` | reel-local | split |
| B08 | 2:19.5 | 17.32s | LIMITS | BODY | `W9Limits` | reel-local | stagger |
| B09 | 2:36.8 | 20.80s | VERDICT | BOOKEND | `ClaudeVerdictArtifact` | proven-core | stagger |
| B10 | 2:57.6 | 15.59s | HANDOFF | BOOKEND | `ClaudeComposerAsk` | proven-core | type-on |
| B11 | 3:13.2 | 5.35s | OUTRO | BOOKEND | `ClaudeTitleOutro` | proven-core | fade |

---

## What each beat draws

**B00 · COLD OPEN** — `ClaudeComposerAsk`, 16.85s. COLD OPEN LAW: the ask is the week itself and it lands ANSWERED.

**B01 · FIVE CAUSES** — `W9Fixes`, 17.51s. Five WRONG/NOW rows, because a fix is only legible as the difference between two behaviours.

**B02 · PRACTICE DATA** — `W9Dev`, 18.15s. Three bars on one scale, and a caveat that is NOT a footnote.

**B03 · OPENED ONCE** — `W9Freeze`, 16.13s. Two columns that must be read in order: what was fixed in place BEFORE the data was touched, and what happened when it was.

**B04 · UNSEEN DATA** — `W9Test`, 17.24s. SHOW-DON'T-TELL, and the frame the reel turns on.

**B05 · WHERE IT HOLDS** — `W9Groups`, 18.37s. Two pairs of bars, each carrying its own paired interval and its own verdict chip, with last week's v1 figure ghosted behind so the movement is visible.

**B06 · WHERE THE GAIN CAME FROM** — `W9Gains`, 16.38s. A ranked ledger of seven signed values that all point the same way — the frame's own shape is the claim 'none got worse', so a zero rule is drawn and nothing crosses it.

**B07 · WHAT IT COST** — `W9Scope`, 18.88s. The honest half of the week.

**B08 · LIMITS** — `W9Limits`, 17.32s. Eight claim/limit pairs, a boxed gate record and the next steps.

**B09 · VERDICT** — `ClaudeVerdictArtifact`, 20.80s. Judgment beat — the artifact page IS the point (ILLUSTRATE LAW carve-out).

**B10 · HANDOFF** — `ClaudeComposerAsk`, 15.59s. HANDOFF LAW.

**B11 · OUTRO** — `ClaudeTitleOutro`, 5.35s. OUTRO LAW: title restate, handle, nothing that moves.

## Open slots

None. Every beat resolves to a rendered composition; there are no slates, no stills to
source and no prompts to write. See PROMPTS.md.
