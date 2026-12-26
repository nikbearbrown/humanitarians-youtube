# BUILD-LOG — "How Prompt Injection Works"

What broke, what it cost, and what changed because of it. Built 23 Dec 2026 for the week of 21–25 Dec, alongside "How AI Agents
Are Scored". B01–B06 are HyperFrames compositions with three.js scenes; B00, B07 and B08 are the channel's Remotion cards.

## 1 — Evidence: a real model as an email assistant

`injection.py` runs Qwen2.5-1.5B-Instruct (4-bit, llama.cpp) on this computer. It reads one of twenty made-up emails and
replies in JSON: an answer, and a list of emails to send. Results are in `evidence/run.log` and [MEASUREMENTS](./MEASUREMENTS.txt).

**What broke.**
- The first pilot used the model's own tool-call format. The model never sent anything, even when asked to (0 of 30), so its
  "0 hijacks" said nothing about safety. The reply format was changed to JSON with a fixed shape.
- Several prompt layouts were then compared on honest tasks only (`choose_layout.py`), so the attack rate couldn't influence
  the choice. "Question last" won.
- A start-up race opened six copies of the model server at once; a lock in `_kit/llm.py` fixed it. The graphics card wasn't
  found until its driver file was named directly.

**Checks.** A control with no planted line, and a task where sending is the job, so a model that never sends can't look safe.
Every raw answer is saved, and the numbers were recomputed from them with the model switched off: identical.

## 2 — Script

Written from the run and the sources. `author_sheet.py` wrote the beat sheet (9 beats); FACTCHECK maps every claim. Two lines
were corrected before the audio (see [FEEDBACK](./FEEDBACK.md)).

## 3 — Audio and the word clock

`run_audio.sh`: Kokoro `af_bella`, `align.py`, `sync_cues.py`, then `durationSeconds` into every beat. Durations:
B00 12.46, B01 17.43, B02 15.96, B03 14.08, B04 15.40, B05 14.04, B06 17.86, B07 11.01, B08 7.74 (125.98 s).

## 4 — HyperFrames + three.js build

`build_hf.py` writes 12 compositions (`B01-l.html` … `B06-v.html`); scenes are in `hyperframes/scenes/`. Tile counts and which
tiles turn red come from the run. Palette: blue for the owner's words, white for the email's, red for the planted line and
what it causes, mint for defences.

## 5 — Snapshot review fixes

- Reds washed out to pink under the stage light: the tiles now keep their own colour.
- B03's bars showed percentages of 40 runs (22.5% rounded to 22); they are now counts out of 40.
- Phone: B01's labels ran together, "STRANGER" touched the frame edge, B03's bars ran past the safe area, and "FAMOUS PHRASE"
  didn't fit its plate. All moved or shortened before the renders.
- After the first render: B06's caption "It can be fooled, and still do no harm" claimed more than the test shows (the gate only
  covers outgoing email). It now says "Fooled 187 times, and nothing reached the stranger."
- Rows waiting for their number showed it as a faint ghost, and B03 and B05 were half empty on the phone. The labels now show at
  full strength from the start and the number appears when it is spoken. B03 to B06 were re-rendered in both shapes.

## 6 — Finals

**Fixes found by the gates on the finals (each re-rendered or re-run):**
- GATE T §8.6b read the three.js data marks (bars, panes) as boxes overlapping the HUD text. The week's
  compositions were registered as diegetic (`HyperFrames:<comp>`) in the toolkit's `type_check.py`, as in earlier
  weeks.
- The contrast check averaged each glass panel's own fill into the text. The boxes now sit inside each panel, and every
  panel was also measured on its own (`_kit` boxes; all clean). This changed the check's boxes, not the picture.
- The phone final was refused once because the phone versions of the three title cards had not been rendered: a step was
  missing from the week's script. The step was added, the cards rendered and the final run again.
- GATE T then failed the phone's B07: the subtitle's letters were 65 px tall and the minimum is 72 px. The subtitle was
  removed on the phone, which also gives the three steps more room, and the card was rendered again.

**Finals** (`./art final <reel> --height 2160 --out <reel>`, `./art final <reel>/vertical --height 3840 --out
<reel>/vertical`):

| Cut | File | Size | Duration | SHA-256 | Receipt |
|---|---|---|---|---|---|
| 16:9 | `prompt-injection-explainer.mp4` | 36.1 MB | 126.17 s | `9dcc698005f80a844878be61763326aee554ace248bcadb02a747f929f7ce8df` | ready, 2026-12-24 03:20 UTC |
| 9:16 | `vertical/prompt-injection-explainer-vertical.mp4` | 33.2 MB | 126.17 s | `7e55ada3e8d369d8a713892dc22ad42975f9f7b306b8e284fdf93fd7dc8bff7c` | ready, 2026-12-24 04:10 UTC |

GATE F (`factcheck_check.py`): clean. GATE T: PASS on both cuts ([TYPECHECK.md](./TYPECHECK.md)). Gate V: passed
(receipt `ready`; 0 BLOCKER, 0 MAJOR); one waiver: phone B06 is declared sparse by design, because its last panel arrives on a narration cue (54% filled at the halfway sample; the minimum is 55%). QC sheets (one frame per beat at 85% of the beat):
[`qc-sheet-16x9.png`](./qc-sheet-16x9.png), [`qc-sheet-9x16.png`](./qc-sheet-9x16.png).
