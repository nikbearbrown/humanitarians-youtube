# FRICTIONAL — The Word Clock

Append-only. Newest entry at the bottom.

Built 3–4 October 2026 alongside `hai-voice-assistant`. This reel explains the
workflow I built for the previous pair, so several entries are about that workflow
explaining itself.

---

## 2026-10-03 — The best example in the script was inaudible

**Tried / expected.** "Ours heard Aardvark as art vark" — a real mishearing from the
last build, on screen and in the narration.

**Where it resisted.** Spoken, the two are the same sound. The recogniser's mistake
was a *spelling*, not a sound, so saying it aloud made no sense.

**What I did next.** "Ours misspelled Aardvark", with the wrong spelling shown on
screen in red. The example now works in both channels instead of neither.

**Understood now.** A script for narration is checked by listening, not reading. Every
risky line was re-transcribed with a larger model before any scene was built.

---

## 2026-10-03 — Building the lessons in first

Every beat's first cue sits on the sentence's first words (the previous pair opened
some scenes on an empty frame for up to two seconds). The script generator now refuses
a beat whose first anchor is not among its first three words.

A pre-check script (`tools/precheck.sh`) runs everything a 4K build would reject —
Gates A, W, B, a fast render, the sync log, Gate V's own fill and edge analysis, and a
blank-opening check — across all 44 scene renders, in under an hour at low resolution. In both reels it found
problems before any 4K render started: labels on lines, labels past the edges, a scene Gate A
read as static, one cue 0.125 s late, a title overlapped by chips. All fixed at source.

---

## 2026-10-04 — The crashes were the compile step, not the renders

**What happened.** 4K builds kept dying mid-render with `OSError: [Errno 22]` — Manim's
pipe to ffmpeg breaking — on a different scene each time.

**Where it resisted.** It looked like too many parallel renders. Cutting from three to
two did not stop it.

**What it was.** Watching memory during a crash: free RAM 0.3 GB, and one ffmpeg holding
6.3 GB — the assembly step inside `compile.py`, stitching a reel at 4K. Whenever a
compile overlapped other renders, the machine ran out and the next ffmpeg was killed.

**What I did next.** A strictly sequential pipeline (`tools/pipeline_seq.sh`): one build
at a time, each resuming after a crash, each master verified the moment it is written.
Every crash cost at most one scene, because finished scenes stay slotted.

**Also mine.** The first version of that script split its arguments at the first colon,
and `C:/Users/...` has one after the drive letter. Every build got the path "C" and
nothing ran. Split at the last colon instead.
