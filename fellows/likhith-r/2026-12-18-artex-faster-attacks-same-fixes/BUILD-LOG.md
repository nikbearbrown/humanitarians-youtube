# BUILD-LOG: ARTEX: Faster Attacks, Same Fixes (claude-hai-artex)

> **Paths in this file:** `renders/`, `_qc/`, `mp3/`, `media/` and `runtime/` refer to the brutalist.art toolkit and the reel folder, not this repository. The masters are on Drive (links in [README.md](README.md)), the scene code is copied in [`scenes/`](scenes/), and the runs, logs and gate results are in [`evidence/`](evidence/).

Skill: `skills/make/ai-explainer` (claude-hai channel). Review cuts built 2026-12-18. Template: claude-hai-openai-skydive.

## Scope
- 60 s, 12 beats, Kokoro `am_onyx` at speed 1.25, calm and protective, about half on defence, ends on what to do + "Your turn."
- No attack technique shown beyond stage names; no exploit, tool or command anywhere; no victims named.
- LOGO LAW: Microsoft and GitHub marks copied from icons/logos into runtime/remotion/public/logos. **No CrowdStrike, FBI or CISA logo exists in the library**; those are shown as text pills rather than drawing a company's mark from memory. Flag for a follow-up if the logos are wanted.

## Research (all read live 2026-12-18)
FBI PSA I-120526-PSA, FBI FLASH 13 Nov 2026 (PDF), CISA AOF alert, Microsoft (21 Oct, 25 Nov), CrowdStrike (29 Oct, 10 Dec), Mandiant (30 Oct), CISA KEV page. Brief vs sources, see FACTCHECK.md "Where the brief's attributions changed".

## Evidence (`evidence/`)
- `artex_run.py` → `artex.json`, `run.log`: (a) pace 96 h vs 2.5 h; (b) chain odds 35 % → 0.09 %, Monte Carlo check; (c) spray 12,771 / 480 / 240 per account per day. Inputs are labelled ASSUMED or REPORTED.
- `make_scene_data.py` → `scenes/artexData.ts`. `build_sheets.py` writes both sheets (9:16 is its own sheet).

## Audio
- Three word-cut passes from 227 words / 71.9 s raw. `balance_audio.py` → 1440 frames.
- Whisper (`whisper.log`): B02 "that AI agents" was heard as "eye agents" by base and small → reworded "some attacks are now run by AI agents". "Rate"→"Great" (base only) and "old"→"all" (base only) read correctly in small.en; left. "ARTEX is" is heard as "ARTEX's" (contraction); left.
- `metadata.pronounce`: ARTEX → ˈɑːɹtɛks.

## Fixes found by looking at frames / gates
- 16:9: B02 "runs by itself" over the PSA card; B03 lower loop labels collided; B06 labels wrapped badly; B05 toy chip crossed the right safe edge (GATE V BLOCKER).
- 9:16: B03 "read the results" past the right edge; B08 toy chip touched the log card and title descenders touched the source pill (GATE T §8.6b); B09 envelope icon interior + serif "now" sub-floor (GATE T §8.1) → filled icon, pill text; B04 "copies keep spreading" crossed the right edge (label-free GATE V BLOCKER); **B01 typing did not finish before the cut** (each line break pauses 400 ms) → B01 lengthened 3.6 → 3.95 s, taken from the outro tail.

## Gates
| Check | 16:9 | 9:16 |
|---|---|---|
| `./art run` | 60.0 s, GATE V 0/0 | compiled (labelled cut trips GATE V on the review label, as always) |
| Label-free GATE V | n/a | BLOCKER 0, MAJOR 0 (`evidence/gatev9x16_labelfree.log`) |
| GATE T | PASS | PASS |
| ffprobe | 3840×2160, 1440 frames, 60.000 s, audio 60.000 s | 2160×3840, 1440 frames, 60.000 s, audio 60.000 s |
| Frames looked at | 35/65/97 % of all 12 beats (`_qc/sweep_h.png`) | 35/65/97 % of all 12 beats (`_qc/sweep_v.png`) |

## Shared runtime touched
- New: `scenes/Artex.tsx`, `artexData.ts`, `public/logos/microsoft/`, `public/logos/github/`.
- Edited: `Root.tsx` (16 compositions in the `claude-hai-artex` folder). Regenerated: `scenes.json`.
- Remotion not upgraded (4.0.535 installed; 4.0.550 is out). No masters exported (review cut only).

## 2026-12-20 — ARTEX hidden-instructions card (Likhith: "Add it, labelled")
- B09 gains a light card (on screen from 78 % of the beat): "ARTEX itself followed hidden instructions on web pages." + "one researcher's finding · Endor Labs blog · fixed in v0.7.1 · not in FBI or CISA reports". FBI rule caption moved up to make room. Narration and audio unchanged (still 1440 frames).
- Endor Labs page read live: quote, affected ≤ v0.7.0, fixed v0.7.1, "CVE: None assigned". The CVE number from a third-party tracker is not used (FACTCHECK row 24a).
- Re-rendered B09 in both aspects and recompiled both cuts. GATE V 16:9 0/0; label-free 9:16 GATE V 0/0; GATE T PASS both; ffprobe 1440 frames, 60.000 s video and audio, both aspects.

## No country or group names (2026-12-20)
- Likhith asked to drop every country and group name. B04 narration "…in real attacks by China-linked groups." → "Built for authorised testing, it soon turned up in real attacks." B04 cards lose "Storm-0940 · China-state aligned" and "VAPOR PANDA · China-nexus"; they keep logo/source, date and scale. Card height reduced to fit.
- B04 regenerated (Kokoro am_onyx 1.25, 3.67 s raw); balance_audio: B04 106 → 80 frames, B11 outro 50 → 76 frames (3.17 s); all other beats unchanged; sum 1440. Whisper base.en: "Built for authorized testing, it soon turned up in real attacks."
- Re-rendered B04 and B11 in both aspects, recompiled both cuts. GATE V 16:9 0/0; label-free 9:16 0/0; GATE T PASS both. Frames of B04 looked at in both aspects (`_qc/b04_h.png`, `_qc/b04_v.png`).

## Masters (2026-12-20, re-exported after the name removal)
- `./art final <reel>` and `./art final <reel>/vertical --height 3840` (`evidence/final_h.log`, `evidence/final_v.log`). GATE T PASS both; receipts `ready`; renamed to channel names, receipt `output` updated, sha256 matches.
  - `renders/H-ARTEXFasterAttacksSameFixes_LikhithR.mp4`: 3840×2160, 1440 frames, video and audio 60.000 s.
  - `renders/V-ARTEXFasterAttacksSameFixes_LikhithR.mp4`: 2160×3840, 1440 frames, video and audio 60.000 s.
- GATE V on each master: BLOCKER 0, MAJOR 0 (`evidence/gatev_master_h.log`, `evidence/gatev_master_v.log`). B04 frame from each master (`_qc/master_b04.png`) shows no names and no review label.
