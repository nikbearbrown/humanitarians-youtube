# FRICTIONAL — How Passwords Are Stored

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it
resisted, what was done about it and what was learned, appended as the work goes and never rewritten. What an
entry contains, and why: <https://www.humanitarians.ai/fellows#frictional-logs>.

## 2026-12-04 — A pretend site, a guessing list, and the field that had to be rebuilt to be drawn

> Written during the build (3–4 Dec, for the week of 30 Nov–4 Dec).

**Working on.** One of this week's STEM explainers: how websites store passwords. I asked for variety this week,
audio topics included, picked this topic, asked for HyperFrames + three.js again, and asked to skip the slides for
now. Hours: 20 for the week (Rohan's own figure, given 2026-12-03). The evidence is a made-up site with 1,000 made-up accounts, stored unsalted
and salted, four hashes timed on my laptop, and a guessing list run against each storage. Nothing real: every
account and password is invented by the program.

**Tried, and expected.**
- No prediction was written down before the build.
- What was tried: hashing the same 1,000 accounts with and without salt and counting shared fingerprints (516
  distinct unsalted, 611 accounts sharing one; 1,000 distinct salted, none sharing); timing MD5, SHA-256,
  PBKDF2-HMAC-SHA256 × 600,000 and scrypt on one core (870,589 SHA-256 guesses a second against 2.24 for PBKDF2,
  389,341 times slower); and running a 1,296-pattern list against each storage: 877 of 1,000 cracked in 2 ms
  unsalted and in 705 ms salted with SHA-256; the same 681,480 guesses with PBKDF2 projected at 3.5 days; the 123
  random 16-character passwords never on the list.

**Where it resisted, and what I did next.**
- The run's `scene.json` held only a 40-account sample and the top 12 fingerprint groups, not enough to draw the
  whole site. So `build_hf.py` re-derives all 1,000 accounts with `passwords.py`'s
  own `make_users` and seed 20261204, and asserts the counts against `results.json` (516 distinct, 611 shared, 877
  on the list) before drawing anything, so the field can't drift from the numbers (BUILD-LOG §4).
- The fact check held six lines, all honest-sounding but each able to mislead: "half the fingerprint changes" (the
  hex changes in 60 of 64 places), "cracked them all" (only the accounts sharing that fingerprint), a list not said
  to be the users' own, a projected 3.5 days that sounded measured, "never fell" for passwords that were simply not
  on the list, and an on-screen lede ("backed up") that read as advice the video never gives. All six were re-worded
  as proposed (BUILD-LOG §2).
- Two cue anchors were not found after the audio: "The random sixteen" (the aligner hears "sixteen-character" as one
  word) and "LinkedIn" (heard as "LinkedIn's"). The first became "The random", the second moved to "twenty twelve",
  in `cues.json`, and `sync_cues.py` was run again; all 45 cues now resolve (BUILD-LOG §3).
- Snapshot review found the 1,000-tile field cropped by the stage's soft mask in landscape (the camera now stands
  back ×1.22), phone B01's login line running outside its panel and the bits-flipped number past the safe band
  (line shortened to "WRONG · NO", count moved into the panel), B04's "389,341× slower" counter not finished at the
  97% sample (it now starts earlier and counts faster), B06's towers with no labels (labels that track each tower),
  phone B02, B05 and B06 text too long (trimmed; B05 last needed 0.003 of the height, so its row padding was
  tightened), and B03's close-up on the one stored account missing its target (re-aimed). Each was fixed before the
  renders (BUILD-LOG §5).

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude researched hashing, salt, slow hashes, the LinkedIn breach and NIST's current guidance (the graded fact
  sheet), wrote the pretend site and the timing and attack program, the three.js scenes, the HUD and the docs, and
  ran an independent fact-check pass. I asked for variety, picked the topic, asked for HyperFrames + three.js again,
  asked to skip the slides, kept my week-11 phone rule, and kept the fellows-repo rule that no surnames appear, so
  no person is named. Review of the 4K finals was pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: a good site keeps a fingerprint, not the password, and logging in is hashing again and comparing; without
  salt one cracked fingerprint opens every account that shares it; salt stops the sharing but not the speed; a slow
  hash makes every guess cost, which is what turns milliseconds into days; and a long random password that isn't on
  anybody's list doesn't fall to a list at all.
- Still don't: how fast a real attacker's hardware is today beyond one published benchmark (graded MED); how
  Argon2id, OWASP's first choice, would compare (only PBKDF2 and scrypt were timed); and how real people's passwords
  are spread, since the pretend site's popularity curve is invented. Whether "on my laptop" is enough to stop the 3.5
  days sounding safe is open in FEEDBACK.

Evidence: [`evidence/run.log`](./evidence/run.log), [BUILD-LOG](./BUILD-LOG.md).
