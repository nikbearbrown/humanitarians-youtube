# PROMPT — "How Passwords Are Stored"

The brief, and how each constraint was resolved.

## Constraints given

Rohan V., for the week of 30 Nov–4 Dec: asked for variety in this week's explainers, audio topics included, and
picked this one, how passwords are stored. It pairs with this week's other explainer, "How Vinyl Records Store
Sound". He asked for HyperFrames with three.js again, and to skip the slides for now.

Hours for the week: 20 for the week (Rohan's own figure, given 2026-12-03). Built 3–4 Dec; dated 2026-12-04, on time.

## How each constraint was resolved

| Constraint | Resolution |
|---|---|
| A STEM topic, plain and for beginners | how a site checks a password without keeping it (a hash, a fingerprint that can't be run backwards), why the same password makes the same fingerprint, what salt fixes, why password hashes are slow on purpose, what a guessing attack does against each, and what real sites and US government guidance learned |
| Required opening line, AI disclosure | B00, verbatim; disclosure on screen ("Narration: AI voice (Kokoro af_bella), script by Rohan V.") |
| Executable evidence | `passwords.py` builds a made-up site with 1,000 made-up accounts, stores them unsalted and salted, times MD5, SHA-256, PBKDF2-HMAC-SHA256 × 600,000 and scrypt on this laptop, and runs a guessing list against each storage; every measured number in B01–B06 is the run's |
| Defensive and educational only; nothing real | every account and password is invented by `passwords.py` (word + number patterns from a 52-word built-in list, and 12% random 16-character passwords); no real passwords, password lists or breach data were downloaded or used; the only "attack" is the run's own list against the run's own accounts, with Python's `hashlib`, no cracking tool |
| Honest numbers | all timings are measured on this laptop, one core, Python `hashlib`, and said as "my laptop"; the 3.5 days for the slow salted attack is a projection from the measured time per guess, and the narration says "would take"; the attacker's list is said aloud to be "the same ones my pretend users chose from", so "every pattern account fell" is not heard as a real-world rate |
| No person named (fellows-repo rule) | organisations only: OWASP (narration), LinkedIn (narration and B06), US government guidance (NIST SP 800-63B-4; B06 says "US government guidance"); one research source whose web address carries an individual's handle is left out of the docs |
| HyperFrames + three.js | B01–B06 are HyperFrames compositions with three.js stages; B00, B07, B08 stay on the channel's Remotion cards (`ClaudeComposerAsk`, `HaiApplyCard`, `HaiTitleOutro`); three.js 0.187.0 (MIT, the version Rohan approved in week 12) is vendored in `week-15/_vendor` and ships in `hyperframes/assets/` with its licence |
| No person drawn | the site's accounts are tiles in a field; a fingerprint is a 16 × 16 grid of bits; nobody is shown |
| Nothing on C: (standing rule) | HyperFrames' temporary frames go to `D:/Rohan/Claude/HyperFrames/tmp` (`hfkit.py`, `snap.sh`) |
| Typeset math | none on screen: numbers only; the arithmetic is in FACTCHECK |
| 4K, both aspects, native 9:16 | 3840×2160 and 2160×3840; every HyperFrames beat has its own portrait composition |
| Phone layout (Rohan's week-11 rule) | no overlapping panels or text on the phone; where it didn't fit, text was trimmed (B01's login line, B02, B05 and B06 labels) and B05's rows were packed tighter so the column ends inside the safe band |
| LOGO LAW | LinkedIn is named on screen (B06) without its mark: no LinkedIn logo is in the toolkit, and downloading one needs Rohan's OK (FEEDBACK) |
| Slides | skipped this week, as Rohan asked |
| No surname | "Row-Haan" in narration, "Rohan V." on screen; no other person is named |
