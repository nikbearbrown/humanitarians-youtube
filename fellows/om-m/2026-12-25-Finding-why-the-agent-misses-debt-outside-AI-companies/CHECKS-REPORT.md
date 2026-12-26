# CHECKS-REPORT — finding-why-the-agent-misses-debt-outside-ai-companies

AI Debt Tracker, week 11 (2026-12-25). Every check run on this reel and what it returned.

## Delivered

| | File | Spec | GATE T | GATE V |
|---|---|---|---|---|
| 16:9 | `mp4/Mycroft_OmMali_25_12_2026.mp4` | 3840×2160, 24fps, 136.0s, 10.5 MB | **PASS** | **0 / 0** |
| 9:16 | `vertical/mp4/Mycroft_OmMali_25_12_2026.mp4` | 2160×3840, 24fps, 136.0s, 11.1 MB | **PASS** | **0 / 0** |

Both masters carry the same delivery name, taken from this week's README. Both sit in `mp4/`
folders confirmed ignored by the repo's `.gitignore` **before** anything was rendered.

## Stage by stage

| Stage | Result |
|---|---|
| figdata assertions vs. the source documents | **47 / 47 pass**, incl. 2 recomputed (−16.6, −0.1) and 4 partitions |
| W11 composition ids free in `Root.tsx` | all 6 free (726 before) |
| Compositions after registration | 726 → **738**; all 12 ids present exactly once |
| `npx tsc --noEmit` | **0 errors in `FindingWhyItMisses.tsx`**; 4 pre-existing elsewhere |
| `build_beat_sheet.py --check` | **pass** — 10 beats, 448 words |
| `validate_project` / `validate_approvals` | **OK** / **OK** (no approvals block needed at `voice_policy: persistent`) |
| Kokoro audio | **10 beats, $0.00**, 135.89s = **2:15.9** |
| `lock_durations.py` / `make_vertical.py` | pass; `missing durationInSeconds: none` in BOTH sheets, re-verified after every rebuild |
| Preflight GATE V #1 | LS 0 BLOCKER / 6 MAJOR · VT 0 / 5 |
| Preflight GATE V #2 (after retiming 18 reveals) | LS 0 / 4 · VT 0 / 5 — all on `-25` frames only |
| Full 4K render, 20 beats | **all `ok:`**, exit 0, no skips, no slates |
| GATE T #1 | LS **FAIL — 1** · VT **FAIL — 2** (§8.9, §8.2, §8.3) |
| GATE T #2 (after the two real fixes) | LS **FAIL — 1** · VT **FAIL — 2** (§8.3 only) |
| GATE T #3 (after the approved exemption) | LS **PASS** · VT **PASS**; re-run inside each `./art final`: **PASS** both |
| `./art final` ×2 | exit 0; 10 beats compiled each |
| GATE V on delivered 16:9 | frames=20 **BLOCKER=0 MAJOR=0** |
| GATE V on delivered 9:16 | frames=20 **BLOCKER=0 MAJOR=0** |
| Frame read, both orientations | all 10 beats read by eye from the **delivered** masters |
| Repo `.gitignore` audit | 89 of 116 files ignored; the 27 git would take are all source or documents |

## Defects found and fixed

| # | Found by | What | Fix |
|---|---|---|---|
| 1 | render crash | `ClaudeComposerAsk.output` is `z.array(z.string())`; a string made it call `.map` and killed the Chrome target with only `ProtocolError: Target closed` | passed a list; the build's prop guard now checks **types**, not just names |
| 2 | GATE T §8.2 | portrait content sat at y=3433 against a 9:16 safe floor of 3303 — **under the platform UI** | portrait bottom padding `U*0.095` → `U*0.27`; landscape untouched |
| 3 | GATE T §8.9 | B01 title ended in a preposition, read as truncated | rewritten, verified against `_looks_truncated()` directly |
| 4 | preflight GATE V | 11 underfill flags at the quarter mark | 18 reveals pulled earlier; LS 6 → 4 |
| 5 | **frame read** | B06's gate box drew **CLEARED twice** — once as the display token, once at the head of the note | note now carries only who and when; the date reached the frame as a result |

Defect 5 is the one no gate caught. Nothing counts a word that appears correctly in two places.
This is the second week running that a frame read caught something the gates passed — week 10's
was a duplicated clause on the verdict card.

## §8.3 — cleared by exemption, with the measurement

GATE T read terracotta on cream at 2.74:1 on one landscape and two portrait beats. Measured on
the rendered 4K frames, every flagged blob is a solid **bar fill** with no glyph inside:

```
ls-B04  3840x2160  accent px=223559  blobs=73  text-run blobs=1
    bbox w=752  h=64  aspect=11.8      (split-bar segment)
vt-B03  2160x3840  accent px=141556  blobs=67  text-run blobs=1
    bbox w=612  h=56  aspect=10.9      (the '86' cause bar)
vt-B04  2160x3840  accent px=127061  blobs=72  text-run blobs=3
    bbox w=850 h=64 aspect=13.3        (split-bar segments)
    bbox w=622 h=64 aspect=9.7
    bbox w=416 h=64 aspect=6.5
```

Every label beside them is INK. The gate's flat-bar filter only excludes bars wider than 15:1,
so a **short** accent bar is classified as a text run — identical to the week 9 (`W9Groups`) and
week 10 (`W10Replay`) cases already in `STRUCTURAL_TERRACOTTA_PATTERNS`. Cleared by adding
`W11Misses`, `W11Misses916`, `W11Kinds`, `W11Kinds916` with explicit approval. The entry is
scoped to those four names, so no other reel is affected.

## Deliberately not changed

- **The italic terracotta pull-quote** under each subtitle measures 2.74:1 on cream, below WCAG.
  GATE T does not reach it (italic serif letters do not form text-run blobs), and weeks 9 and 10
  carry the identical treatment on every body beat. Changing it here alone would break the
  series, so it is recorded rather than altered.
- **Preflight underfill on the `-25` frames.** Inherent to progressive reveal: a quarter through
  a beat, only the part that has been spoken is drawn. GATE V samples 50% and 85% and flags none.
- **Remotion 4.0.535, not 4.0.551.** See BUILD-LOG.md.

## Cost

`$0.00`. Kokoro, Remotion and ffmpeg all run locally. No key was required at any step.
