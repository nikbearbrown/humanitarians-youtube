# FEEDBACK — "How Passwords Are Stored"

Reviewer notes. No reviews yet; the open questions below are for Rohan V.'s review.

## Open questions for Rohan V.

1. **Does "on my laptop" carry enough weight?** The 3.5 days in B05 is the same 681,480 guesses at my laptop's
   measured 2.24 a second, on one core in Python. On one gaming graphics card it would be about a minute (FACTCHECK,
   arithmetic, not in the video). The narration keeps "on my laptop" and B05's HUD says "PROJECTED · ON MY LAPTOP".
   Could a viewer still hear "three and a half days" as "safe enough"? If so, does it need a line such as "an
   attacker's hardware is far faster", at the cost of re-voicing B05?
2. **Is it clear the attack is a model, not a real-world rate?** "Every pattern account fell" is true by
   construction: the attacker's list is the same 1,296 patterns the pretend users chose from. B05 now says so, and
   the 61.1% sharing in B02 is "on my pretend site". Does that read clearly, or does the demo still feel rigged?
3. **B02's on-screen "CRACK IT ONCE · ALL OF THEM OPEN".** The fact check changed the narration's "you've cracked
   them all" to "every account that shares it". On screen the line sits under "82 ACCOUNTS, ONE FINGERPRINT", so
   "all of them" means the 82. Is that clear, or should it read "ALL 82 OPEN"?
4. **The B01–B06 on-screen strings were not in the fact-check pass.** The visuals were not built when FACTCHECK was
   run, so it checked their narration only (and the strings of B00, B07, B08). Every number on screen comes from
   `results.json` through `build_hf.py`, including two that are never spoken: B06's "8 ANY KEYBOARD KEY 241 years"
   and "12 LOWERCASE 3,473 years" (the time to try every random password of that shape at my laptop's SHA-256 speed),
   and B04's MD5 and scrypt rates. Should these strings get their own check before the finals?
5. **B04's coil is drawn, not to scale.** The slow lane is a coil whose turns stand for many thousands of rounds,
   and its one guess never gets through before the beat ends; the ratio on screen (389,341×) is the run's. Does the
   drawing read as "slow", or does it need a caption?
6. **LOGO LAW.** LinkedIn is named on screen in B06 ("LINKEDIN'S STOLEN PASSWORDS", phone "LINKEDIN, STOLEN")
   without its mark: no LinkedIn logo was in the toolkit, and downloading one needs your OK. Should one be downloaded
   and added?
7. **Chapter times in the description** come from the beat durations (131.91 s in all); check them against the
   final cut.
8. **Hours** for the week: 20 for the week (Rohan's own figure, given 2026-12-03).

## Settled before review (2026-12-04)

Raised by the fact check (an independent Claude agent; FACTCHECK), six rows held and re-worded as proposed (now
CORRECTED; BUILD-LOG §2):

- **B01.** "half the fingerprint changes" → "the whole fingerprint looks different: about half of its bits flip"
  (127 of 256 bits flip, but 60 of the 64 hex characters change).
- **B02.** "Crack one, and you've cracked them all" → "Crack one, and you've cracked every account that shares it"
  (the site had 516 different fingerprints).
- **B05.** "a list of thirteen hundred common patterns" → "a list of thirteen hundred patterns, the same ones my
  pretend users chose from" (why every pattern account fell).
- **B05.** "about three and a half days, on my laptop" → "the same guesses would take about three and a half days on
  my laptop" (a projection, not a run).
- **B05.** "The random sixteen-character passwords never fell" → "weren't on the list, so none of them fell".
- **B07 lede (on screen).** "Long, unique, and backed up." → "Long, unique, plus a second step."

Snapshot review fixes (BUILD-LOG §5): the field cropped by the stage's soft mask in landscape, phone B01's login
line and bit count, B04's counter, B06's unlabelled towers, phone text trims on B02, B05 and B06, B03's close-up.

## How to leave feedback

Point at a beat by its ID. Narration durations are the master clock, so a note that changes narration forces
regenerating that beat's audio and re-running `bash ../run_audio.sh <reel>` (Kokoro, `align.py`, `sync_cues.py`,
then `props.durationSeconds`), checking that every cue anchor in `cues.json` still resolves, rebuilding and
re-rendering the scene (`python build_hf.py B0x --render` for a HyperFrames beat, which reads the new cues), and
recompiling both cuts.

| Beat | Act | Component |
|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` |
| B01 | FINGERPRINT | HyperFrames `hash` (`hyperframes/B01-l.html`, `B01-v.html`, `scenes/B01.js`) |
| B02 | SAME PASSWORD | HyperFrames `same` |
| B03 | SALT | HyperFrames `salt` |
| B04 | SLOW | HyperFrames `slow` |
| B05 | THE ATTACK | HyperFrames `attack` |
| B06 | LESSONS | HyperFrames `lessons` |
| B07 | WHAT TO DO | `HaiApplyCard` |
| B08 | OUTRO | `HaiTitleOutro` |

If a **number** is disputed, check [evidence/run.log](./evidence/run.log). Re-running the evidence is
`python passwords.py`, then `python build_hf.py` to rewrite the compositions. The accounts are seeded (20261204), so
the account counts, the sharing, the guessing list and the cracked counts repeat; the timings, the salts and the
stored record do not (they are measured and drawn from the operating system's randomness each run), so a re-run
gives new speeds and new attack times (the 2 ms, the 705 ms, the 3.5 days), and the spoken and on-screen numbers
would need checking against it. Rendering writes its temporary frames to D:, never C:.
