# BUILD-PROMPT — Built, Finished, Never Plugged In

Paste-ready prompt that rebuilds this reel end to end. Run from `~/dev/`.
Free, local, no keys. **Never publishes.**

---

Rebuild the reel at `research/youtube/claude-hai-built-never-plugged-in/`. It is an
**ai-explainer** in *finding* form — not a tour, not a war story — on the default
fidelity brand, **claude-hai**, **@HumanitariansAI**, narrated by **Bella**
(`af_bella`). Read `brutalist/skills/make/ai-explainer/SKILL.md` in full first.

Environment: Remotion needs Node ≥ 20 — `export
PATH="$HOME/.nvm/versions/node/v20.20.2/bin:$PATH"`. Python deps live in
`brutalist/.venv`; call `brutalist/.venv/bin/python`.

```bash
cd ~/dev
export PATH="$HOME/.nvm/versions/node/v20.20.2/bin:$PATH"
B=brutalist; R=research/youtube/claude-hai-built-never-plugged-in
H=~/medhavi-hub

# 0. RE-TRACE THE FINDING FIRST. This video asserts that nothing calls a
#    subsystem. That claim has a shelf life — half the original script's
#    finding expired in two months. Do this BEFORE anything else.
cd $H && git fetch origin main -q
T=$(mktemp -d) && git archive origin/main | tar -x -C "$T" && cd "$T"
rg -t ts "concept-maps/verified"     # expect 1 — the write, s3.ts:166
rg -t ts "writeVerifiedMap"          # expect 3 — def, import, call at route.ts:81
rg -n "^export (async )?function" lib/concept-map/s3.ts   # expect NO readVerifiedMap
#    If a reader now exists, the finding is dead and the video must not ship
#    as cut. Re-check `medhavy-2.0/07-full-scope-and-feature-roadmap.md` too —
#    that is where the memory finding's death was recorded.
cd ~/dev

# 1. GATE P
grep -q "VERDICT: PASS" $R/PEDAGOGY.md || { echo "GATE P unsigned"; exit 1; }

# 2. AUDIO
$B/.venv/bin/python $B/runtime/scripts/generate_audio_kokoro.py $R

# 3. *** RE-PAD B05. *** See the hero-hold note below — this step is not optional.
cd $R && ffmpeg -v error -i mp3/beat-B05.mp3 -af "apad=pad_dur=1.80" \
  -c:a libmp3lame -q:a 4 -y /tmp/b05.mp3 && mv /tmp/b05.mp3 mp3/beat-B05.mp3
#    then set B05's actual_duration_s to the new length in beat_sheet.json
cd ~/dev

# 4. CONFORM COMPOSITIONS to the measured clock (B05 = padded length).
# 5. VISUALS
$B/.venv/bin/python $B/runtime/scripts/remotion_scenes.py $R --now "$(date -u +%FT%TZ)"
# 6. THE 4K MASTER
$B/.venv/bin/python $B/runtime/scripts/compile.py $R --height 2160 --fps 30
# 7. SUBTITLES
$B/.venv/bin/python $B/runtime/scripts/align.py $R && python3 $R/make_srt.py
# 8. QC — see sampling note
# 9. THE SHORT
$B/.venv/bin/python $B/runtime/scripts/shorts.py $R --drop B07 B11 B12 --keep B05 B08 B10 --handle @HumanitariansAI
$B/.venv/bin/python $B/runtime/scripts/generate_audio_kokoro.py $R/short
#    *** AND RE-PAD B05 AGAIN *** — see below.
```

## THE HERO HOLD — the thing most likely to be destroyed silently

B05 is the author's "whole video in one image": the pipeline works, the file lands, and
the next arrow is absent. The author asked that **the silence sit for a full second**.

Kokoro emits only the 1.15s of narration, so the hold is **padded into the mp3** and
`actual_duration_s` updated to match. That puts it in the master clock, where
`compile.py`'s conform cannot trim it back to the words.

**Two ways this gets destroyed, both silent:**

1. **Re-running `generate_audio_kokoro.py` on the parent** overwrites the padded file
   with a flat one. The sheet still says 2.95s, the file is 1.15s, and the hold is gone.
2. **Re-running it on `short/`** does the same thing *to the parent* — `short/mp3/` are
   **symlinks**, so the write passes straight through. This happened during this build
   and flattened both cuts at once.

So: **after any audio generation on either folder, re-pad B05 and re-check both sheets.**
Verify with:

```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 $R/mp3/beat-B05.mp3        # ~2.95
ffprobe -v error -show_entries format=duration -of csv=p=0 $R/short/mp3/beat-B05.mp3  # ~2.95
```

And verify the hold actually holds in the master by sampling several frames across B05's
second half — nothing but the cursor may change (this build measured ≤0.04% pixel change).

## QC sampling

Use **output-side seek** (`-i file -ss T -frames:v 1`). Input-side `-ss` snaps to
keyframes, and a batched `select='eq(n\,A)+eq(n\,B)+…'` does not reliably return frames
in the order requested — both have mislabelled contact sheets on this series before.
Sample **t≈0 for every beat**; nothing may open on an empty frame.

## Things this reel will bite you on

1. **`--keep B05 B08 B10` is not optional.** B05 and B08 are the author's named hero
   shots; B10 is the de-escalation the author said must not be cut for time, because it
   is what stops the video reading as a gotcha.
2. **The terminal in B06 must stay a terminal.** The author's note: showing the method
   is more persuasive than any diagram. Do not stylise it into a graphic, and keep the
   commands **code-scoped** (`rg -t ts`) so the on-screen count is literally true — an
   unscoped search of the other subsystem's header returns 4, not 1, and stating that as
   "one result" is exactly the error that produced the stale finding.
3. **Only the zero is a counted figure in B02.** Boxes that have callers render a tick,
   not a number. Do not add numbers you have not counted.
4. **`shorts.py` hardcodes a dark endcard** — regenerate with `dark=False` and verify
   the ground pixel is `(243,235,221)`.
5. **SKIN LINT warns on B00/B13** — expected, they're `haiKit` wrappers.

## Tone — the author's most emphatic note

> *"The script should sound like someone reporting a useful measurement, not someone
> catching people out. If it sounds like a gotcha, it won't get shared."*

Enforced structurally, not just lexically: B03 establishes the build quality and ends on
the system working, B04 is a success beat, every absence is predicated of the *result*
rather than a person, B08's accent lands on the good news, B09 strikes out "delete it" on
screen, and B10 answers "was the work wasted?" with an unqualified "No."

Re-verify before shipping: blame-coded vocabulary must appear **only** inside B10, and
person-blaming constructions ("whoever", "they forgot") must be **zero**.

## Sources

Script: `built-but-never-plugged-in-script.md`. Re-traced 2026-12-13 against
`origin/main` @ `8774ac7`. The script's second finding (the memory API) was **dropped**
because it no longer holds — full evidence, and why the original method could not settle
it, in `SOURCES.md`.

**Never publish.** The masters stay in this folder.
