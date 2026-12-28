# README-RUN-THIS — hai-confidently-wrong

Everything below runs from the toolkit root, the same way the week 1–3 reels were built.

## 0. Every new terminal session starts here

```bash
cd <path-to>/brutalist.art
source .venv/bin/activate
```

Skip this and Kokoro is not on the path, and step 1 fails in a confusing way.

## 1. Generate the narration — this is the master clock

```bash
python3 runtime/scripts/generate_audio_kokoro.py <reel-dir>
```

Every beat's final length is however long its own mp3 runs. The planning numbers in
`estimated_duration_s` auto-retime to the real figure in `actual_duration_s`. They were
set at roughly 3.6 words per second, which is the rate the week 1 reel actually came in at.

This reel uses voice `am_onyx`. Keep it — the series is voice-locked.

## 2. Render, QC and review cut

```bash
./art run <reel-dir>
```

11 beats at 3840x2160. Every beat renders from an existing Remotion pattern. There is no
`scenes.py` and no Manim in this reel, so nothing needs authoring first.

Patterns used, all of which already exist in the toolkit:
`ClaudeComposerAsk`, `BrutalistHesitantWriter`, `ClaudeTldrWhat`, `ClaudeTldrWhy`,
`ClaudeDefinitions`, `ClaudeCodeBeat`, `ClaudeVerdictArtifact`, `ClaudeTitleOutro`.

```bash
./art scenes ClaudeVerdictArtifact   # confirm the pattern is present before the first run
```

## 3. Type gate before the clean master

```bash
pip install pillow numpy scipy
./art final <reel-dir>
```

**Read the output, do not assume it.** `art final` prints
`GATE T skipped — missing deps` and carries on with a zero exit when Pillow, numpy or scipy
are missing. A skipped gate is not a passing gate. Install the three first.

TYPECHECK.md FAILs block the final cut with exit 2. That is the behaviour you want.

B06 is the beat to watch: four lines of figures with inline verdict words. If any line
overflows, shorten the label rather than the number.

## 4. Vertical cut

```bash
./art vertical <reel-dir>
```

2160x3840. Re-run the type gate against the vertical build separately — it is its own
design, not a crop, and the landscape pass does not cover it.

## Before publishing

Clear the two TEXTBOOK rows in [FACTCHECK.md](FACTCHECK.md) against a named reference.
Everything else in that file is VERIFIED-LOCAL and reproducible from the committed run data.
