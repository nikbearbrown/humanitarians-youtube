# FRICTIONAL — The Answer Key

Append-only. Newest entry at the bottom.

Built 26–27 September 2026 alongside its companion-in-time, `hai-ai-weather`
(a separate, unrelated topic built on the same machinery). Build friction that
hit both reels is recorded here in full and only summarised there.

---

## 2026-09-26 — Picking the topic: the first recommendation was the wrong one

**Tried / expected.** For "an agentic-AI breakthrough nobody is talking about",
I first recommended the arithmetic of compounding agent errors, and ranked
METR's task-length curve second.

**Where it resisted.** Challenged on it, the honest assessment changed. The
METR curve is one of the most-circulated AI charts of the last two years — it
fails the brief — and the three sources in hand gave three different doubling
times. The compounding-error numbers traced to vendor blog posts, not papers.

**What I did next.** Switched to verification asymmetry: the claim that recent
AI progress concentrates where answers can be checked automatically. It
explains both earlier candidates, it rests on peer-reviewed sources, and it
does not go stale.

**Understood now.** "Not talked about" has to be checked against where the
audience actually reads, not against general news.

---

## 2026-09-26 — Fact-check first, script second

**Tried / expected.** Write `FACTCHECK.md` before any narration, so nothing
unsourced gets drafted.

**What happened.** It changed the script four times before a word was spoken:
the IMO result is "systems", plural (AlphaProof solved three problems,
AlphaGeometry the fourth); DeepSeek-R1's rule-based rewards apply "for maths",
not to everything; the 2022 reward-model paper is a controlled experiment and
is described as one; and the page carries no lab affiliation, so the reel
names none.

**Rejected.** "Superhuman at code" — no source supports it.

---

## 2026-09-26 — "Frames must fit exactly what the voice is saying"

**Tried / expected.** The toolkit's audio-first clock times each *beat*. The
requirement was tighter: each visual on the word it illustrates.

**Where it resisted.** On the last two reels, Manim scenes came out shorter than
their narration and `compile.py` slowed them ~1.6× to fit. A uniform stretch
keeps the beat in sync and moves every internal cue off its word.

**What I did next.** A word clock inside each scene. `align.py` (already in the
toolkit) writes the frame each word is spoken; each animation waits for its
anchor word, and the scene pads itself to the beat's frame-rounded length, so
`compile.py` has nothing to stretch. Every cue's scheduled and actual start is
written to `_sync/`, so sync is measured, not asserted. Every cue in all 42
scenes (both reels, both ratios) fires on its word to the frame.

**Also caught.** Two cues fired late (0.17 s and 0.46 s) because the previous
animation overran the next word. Fixed by capping an animation to end before
the next anchor.

---

## 2026-09-26 — The voice files disagree about the voice

**Where it resisted.** Asked for "the three voices", the toolkit gave more than
three answers. `CLAUDE-BRAND.md` lists `am_onyx`, `af_kore`, `am_puck` for its
channels; the HAI voice is `am_onyx` in `brands/hai.md`, `af_bella` in
`HOW-TO.md` and `README.md`, and `af_kore` in `skills/make/hai/SKILL.md`.
`HOW-TO.md` says any other voice is rejected by the audio script; it is not —
my last three reels used `am_michael`.

**What I did next.** Rendered one sentence in five voices so the choice was made
by ear. Chosen: `am_onyx`.

---

## 2026-09-26 — Gate A's stub disagrees with Manim

**Where it resisted.** The render-free Gate A executes scenes against a stub.
It returns plain lists for positions and itself for unknown methods, so
`point_at_angle`, `get_y` and `Underline` crash it; it doubles an `Ellipse`'s
declared height, so a globe's labels "fell off the frame"; and it treats a
`SurroundingRectangle` drawn around text as text, so a scene whose only shapes
arrived in one cue read as static.

**What I did next.** Computed geometry from known values instead of asking the
object, and moved one shape change to where the narration earns it.

---

## 2026-09-26 — Fixing a layout by script corrupted it — twice

**Where it resisted.** A `\n` written through a shell heredoc arrived in the
file as a real newline, leaving an unterminated string. It happened on the
first reel's pair too.

**What I did next.** A parse check on every generated edit, and edits with
backslashes go through the editor, not the shell.

---

## 2026-09-27 — Gate L: the kicker is fixed, not chosen

The first 4K build stopped before rendering anything: a `claude-hai` reel must
use the kicker "Irreducibly Human". I had set "Humanitarians AI".

---

## 2026-09-27 — Gate B found a real defect I had looked at and not seen

**Where it resisted.** "Label on a curve: MODEL." I gave the loop gaps where the
nodes sit; it still failed.

**What it was.** The travelling dot started at the *centre* of the MODEL node
and parked on the centre of CHECKER — on top of the words. It is visible in my
own earlier contact sheet as "MO●DEL". Every moving dot now travels gap edge to
gap edge. A second bug came out of the same scene: the "+1" label was added
before its cue, at the frame's centre, so it would have flashed over CHECKER
before "earns a reward" was spoken. The word clock gained a way to add an object
exactly at its word.

**Understood now.** Gate B measures a thing I had stopped seeing.

---

## 2026-09-27 — Gate V: word sync and a full frame pull in opposite directions

**Where it resisted.** Eight scenes failed `underfill` — Gate V takes the
bounding box of visible ink at 50% of each beat and wants 55% of the safe area.
A word-synced scene has, by design, not drawn its lower half by then.

**Rejected.** Faint dots in the frame corners would inflate the bounding box and
pass the gate while changing nothing a viewer sees. That is loosening the gate
by other means.

**What I did next.** Built a local copy of Gate V's own frame analysis, checked
it reproduced the gate's numbers exactly (51, 50, 52, 43, 51, 55, 53, 42), then
fixed composition: the structure of each frame is laid out early and its
*contents* still arrive on their words. B04's checker is on screen from "trained
this way", and lights on "simple rule"; B10 now opens where B09 ended.

---

## 2026-09-27 — The portrait review cut fails Gate V on every frame, by design

**What happened.** Every frame of both portrait review cuts, including the
Remotion opener, reported `edge-bleed` at the bottom.

**Cause.** The review cut burns a per-beat label into the lower left. At
2160 px wide the label is wider than `BURN_IN_EXCLUDE` (the left 60% of the
bottom 6%), so Gate V reads the toolkit's own label as content bleeding off the
frame. `ART_NO_DRAWTEXT=1` removes only the running timecode, not these labels.

**What I did next.** Nothing to the gate. The authoritative check is the one
`./art final` runs on the clean master, which carries no labels and must pass at
full strictness before the file is written. That is the gate each master passed.

**Still open.** A toolkit fix — scale the label to the canvas, or the mask to the
label — belongs in a proposal to the repo owner.

---

## 2026-09-27 — A finished master had empty frames while the narrator spoke

**Where it resisted.** My own 4K check sampled a blank frame. In ten scenes the
first anchor word came a few words into the sentence, so the screen sat on empty
cream for up to 2.0 s while the voice was already talking. Every gate had passed:
none of them samples the opening of a beat.

**What I did next.** Re-anchored each opening cue on the sentence's first words
("In 2025", not "National Hurricane Center") and added a check of my own — how
much is on screen 0.35 s into every beat of each master. No beat now opens on a
hold; the lowest readings are fades already under way.

**Understood now.** "Frames fit the voice" has a failure mode the gates cannot
see: the frame being right about *which* word, and wrong about the silence before
it.

---

## 2026-09-27 — The dot on the words, again, in motion

**Where it resisted.** Looking at the finished master, a frame from "millions of
times" showed the spinning dot on "CHECKER". Fixed statically earlier; this was
the spinner, which rides the full circle and so crosses both boxes four times.

**What I did next.** The two boxes get a background-coloured fill and are kept in
front, so the dot passes behind them. Re-rendered that one scene in both ratios.

---

## 2026-09-27 — Stopping a job on Windows does not stop what it started

**What happened.** Two 4K builds died with broken pipes to ffmpeg. Free memory:
zero. Four parallel 4K renders had exhausted 16 GB once; the second time the cause
was mine — two master builds I had stopped left their ffmpeg encoders running as
orphans, about 2.2 GB, and the next renders starved.

**What I did next.** Identified the orphans by command line, confirmed they were
mine, killed exactly those four processes. Nothing already rendered was lost: every
finished scene had been gated and slotted before the crash, and `run.sh` resumes
from the first missing slot.

**Understood now.** Three 4K renders at a time on this machine, and after stopping
any job, check for what it left behind.
