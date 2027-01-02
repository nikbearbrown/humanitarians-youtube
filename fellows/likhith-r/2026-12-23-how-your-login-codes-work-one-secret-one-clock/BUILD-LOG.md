# BUILD-LOG — claude-hai-totp

> **Paths in this file:** `renders/`, `_qc/`, `mp3/`, `media/` and `runtime/` refer to the brutalist.art toolkit and the reel folder, not this repository. The masters are on Drive (links in [README.md](README.md)), the scene code is copied in [`scenes/`](scenes/), and the runs, logs and gate results are in [`evidence/`](evidence/).

First build, 2026-12-23 to 2026-12-24. Review cuts, then final masters on 2026-12-24 at Likhith's request. Nothing published, nothing committed.

## Decisions
- **Pacing (Likhith):** 60 s, one idea per beat. RFC numbers, worked-example values, backup codes and "codes elsewhere" are on screen, not narrated.
- **Three wordings differ from the brief** (FACTCHECK rows 4, 12, 14), approved by Likhith 2026-12-24:
  - "the only time it travels" → "has to travel": cloud backup can copy the secret again.
  - servers "usually" accept neighbouring windows → "may": no source read supports "usually".
  - "a few tries per window" → on screen, NIST's lockout after 100 wrong tries in a row (0.01 %). Three tries per window all day still adds up to 0.86 %.
- Greeting "Namaskaram, Likhith" (16:9), "Hey, Likhith" (9:16). Disclosure: "Narrated by an AI voice."

## Timing (24 fps)
Beat frames B00–B11: 105 87 138 130 89 151 108 141 131 157 136 67 = 1440 = 60.000 s. Voice: Kokoro am_onyx. Every beat read back with Whisper (`evidence/whisper.log`).

## Scenes
B00/B10 ClaudeComposerAsk, B01 HesitantWriter, B11 HaiOutro (existing). B02–B09 are new: `runtime/remotion/src/TOTP.tsx`, each with its own 9:16 layout. Numbers come from `totpData.ts`, generated from `evidence/totp.json`.
Shared toolkit files also changed: `Root.tsx`, `scenes.json`, `SCENE-DOC-TODO.md`, `TEMPLATE-MISSES.md`.

## Evidence run (`evidence/run.log`, standard library only)
RFC 6238 Appendix B 18/18 PASS. RFC 4226 Appendix D 10/10 PASS. RFC 4226 §5.4 example PASS.

## Fixed after reading frames
- Stills, before the first full render: B01 past the safe edge, B04 needle over digits, overlaps in B02/B06/B07, duplicate label in B03.
- Six frames per beat from the full renders: B05 showed the first hash byte faintly before its turn (both aspects); 9:16 B03 had "…" after a complete secret. Both fixed, those beats re-rendered.

## Gates
| cut | size | length | GATE V | GATE T |
|---|---|---|---|---|
| 16:9 | 3840×2160 | 60.000 s, 1440 frames | 0 BLOCKER, 0 MAJOR | PASS |
| 9:16 | 2160×3840 | 60.000 s, 1440 frames | 0 BLOCKER, 0 MAJOR without the review label (24 BLOCKER with it) | PASS |

9:16 `./art run` exits 2: the review label burned into the bottom edge trips GATE V on all 24 frames. The same clips without the label pass (`vertical/_qc/REPORT.nolabel.md`; labelled result in `REPORT.labelled.md`).
SKIN LINT asks for ClaudeTitleOutro; HaiOutro is this channel's outro, so it stays.

## Final masters (2026-12-24)
- `renders/H-TOTPHowYourLoginCodesWork_LikhithR.mp4`, 3840×2160
- `renders/V-TOTPHowYourLoginCodesWork_LikhithR.mp4`, 2160×3840 (`--height 3840`)
- GATE V run on each master: see `_qc/REPORT.master.md` and `vertical/_qc/REPORT.master.md`.
- Both 60.000 s, 1440 frames, full decode clean, receipt "ready" with matching sha256. Receipts keep the pre-rename output path. Logs: `evidence/final16x9.log`, `final9x16.log`.

## Sign-off
- FACTCHECK.md signed off by Likhith as-is, after the export; reworded rows 4, 12 and 14 kept as approved. vertical/FACTCHECK.md synced.
