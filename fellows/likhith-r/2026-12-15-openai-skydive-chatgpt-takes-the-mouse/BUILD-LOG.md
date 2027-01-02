# BUILD-LOG: OpenAI Skydive (claude-hai-openai-skydive)

> **Paths in this file:** `renders/`, `_qc/`, `mp3/`, `media/` and `runtime/` refer to the brutalist.art toolkit and the reel folder, not this repository. The masters are on Drive (links in [README.md](README.md)), the scene code is copied in [`scenes/`](scenes/), and the runs, logs and gate results are in [`evidence/`](evidence/).

Skill: `skills/make/ai-explainer`. Review cuts built 2026-12-15; masters exported 2026-12-18 on request.

## Scope decisions (Likhith, 2026-12-15)
- 60 s, one idea per beat. 12 beats, Kokoro `am_onyx` at speed 1.25.
- Advocates: say only what the sources say. **Finding:** OpenAI's post does not describe the advocates' video. CNBC (Ashley Capoot, Dec 14 2026) does say both "disability advocates" and "editing a video", so B07 credits CNBC on screen.
- Prompt injection: kept, labelled "a risk for any screen agent". OpenAI's post does not mention it.
- No OpenAI logo and no demo footage, per the brief. The brief overrides LOGO LAW (CLAUDE.md rule 11). The desktop, cursor, mouse and Esc keys are all drawn.

## Evidence (`evidence/`)
- `skydive_run.py` (numpy, seed 2026) → `skydive.json`, `amdahl_chart.png`, `run.log`.
  - Toy model: loop 3.5 s/step × 30 = 105 s; streaming 1.1 s × 30 = 33 s; 3.18×. Jittered runs: median 3.18× (2.94–3.45). All timings are assumed.
  - Amdahl solve from OpenAI's numbers (S = 11/2 = 5.5, s = 17): p = 0.869, wait = 13.1 % (1.44 min), ceiling 7.7×. With s = 26: ceiling 6.7×.
- `make_scene_data.py` → `scenes/skydiveData.ts`. Every on-screen number is read from here.
- `build_sheets.py` writes both beat sheets, one per aspect (9:16 is its own sheet, not a crop).

## Audio
- Several word-cut passes to fit 60 s; TAIL 0.09 s; `balance_audio.py` makes the frames sum to 1440.
- Whisper (`whisper.log`): every beat OK.
  - B09 opener reworded to "Skydive never saves…" because base and small both swallowed "It".
  - In B02, base.en hears "in" for "and", but small.en hears it correctly. Left as is.
- B01 typed straight, no trigger words (`hw_sim.log`): 9:16 done at 2.77 s, 16:9 at 2.37 s, of 3.607 s.

## Fixes found by looking at frames
- 16:9:
  - B01 font size 150 → 128.
  - B03 timeline moved down.
  - B04 re-laid out.
  - B05 and B06 now show only final values (no mid-shrink "11 min" or "2.2 min").
  - B07 CNBC pill kept inside the safe area.
- 9:16:
  - Full portrait pass with bigger type.
  - B05 "26×" moved off its bar.
  - B07 and B08 pill collisions fixed.
  - **B04 toy chip crossed the right edge** (label-free GATE V, frame B04_85). Moved above the bars and re-rendered.

## Gates
| Check | 16:9 | 9:16 |
|---|---|---|
| `./art run` | 60.0 s, 12/12, GATE V 0/0 | 60.0 s, 12/12 (labelled cut trips GATE V on the review label, as always) |
| Label-free GATE V (concat of `vertical/media`) | n/a | BLOCKER 0, MAJOR 0 (`evidence/gatev9x16_labelfree.log`) |
| GATE T (`type_check.py`) | PASS | PASS |
| ffprobe | 3840×2160, 60.000 s, 1440 frames, audio 60.000 s | 2160×3840, 60.000 s, 1440 frames, audio 60.000 s |
| Frames looked at | every beat | final frames of every beat, plus a 35 %/65 % sweep of all 12 beats |

## Shared runtime touched
- New: `scenes/Skydive.tsx` and `skydiveData.ts`.
- Edited: `Root.tsx` (16 compositions in the `claude-hai-openai-skydive` folder).
- Regenerated: `scenes.json` (`./art scene-index`).
- Remotion not upgraded (4.0.535 installed; 4.0.550 is out).

## Masters (2026-12-18)
- `./art final <reel>` and `./art final <reel>/vertical --height 3840`. Both runs passed GATE T and both receipts say `ready`.
- Renamed to the channel convention, with the `output` path in each receipt updated. The sha256 values still match.
  - `renders/H-OpenAISkydiveChatGPTTakesTheMouse_LikhithR.mp4`: 3840×2160, 60.000 s, 1440 frames, audio 60.000 s.
  - `renders/V-OpenAISkydiveChatGPTTakesTheMouse_LikhithR.mp4`: 2160×3840, 60.000 s, 1440 frames, audio 60.000 s.
- `./art final` does not run GATE V, so I ran `final_frame_check.py --mp4 <master>` on each master: BLOCKER 0, MAJOR 0 for both (`evidence/gatev_master16x9.log`, `evidence/gatev_master9x16.log`). A sample frame from each shows no review labels.
- SKIN LINT warnings for HaiOutro and ClaudeComposerAsk916 are expected for claude-hai reels, the same as earlier reels on this channel.
- FACTCHECK.md signed off by Likhith (16:9 and 9:16 watched, every claim checked against the sources); flagged rows kept as worded; handoff/closing rows stay EXEMPT. vertical/FACTCHECK.md synced.
