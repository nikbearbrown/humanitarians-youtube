# PEDAGOGY — "How Passwords Are Stored"

How the reel is built to teach someone who types passwords every day but has never been told what a site keeps.

## The register

*No assumed knowledge* and *the viewer has to learn something*: one pretend site and one field of its 1,000
accounts carried through the middle of the video; every number measured on that site and introduced as mine; each
idea answering the weakness the last one left (a hash, then salt, then a slow hash); one guessing attack run
against all three; then what real sites learned; and an ending on three things to do.

## The shape

| Beat | Job | What the viewer can do after it |
|---|---|---|
| B00 ASK | the question: how does a site check my password without keeping it? | expect a pretend site, built and tested |
| B01 FINGERPRINT | a site keeps a fingerprint (a hash) that can't be run backwards; logging in hashes what you type and compares; one character changed, about half the bits flip | explain why a good site never needs your password itself |
| B02 SAME PASSWORD | the same password makes the same fingerprint; on my pretend site 61.1% of accounts shared one; crack one, crack every account that shares it | say why reused, common passwords are a shared risk |
| B03 SALT | a random value per account, stored beside the hash; 1,000 accounts, 1,000 fingerprints | explain what salt is and what it fixes |
| B04 SLOW | a fast hash is built for speed (870,589 guesses a second on my laptop); password hashes are slow on purpose (2.24 a second at 600,000 rounds) | say why "slow" is a feature for passwords |
| B05 THE ATTACK | the same list against all three: 2 ms, under a second, 3.5 days (projected); the random passwords weren't on the list | see what salt and a slow hash each buy, and what a password that isn't on any list buys |
| B06 LESSONS | LinkedIn, 2012: fast hashes, no salt; US government guidance: length beats complexity, 15+ characters, no forced resets | place the idea in the real world and in today's rules |
| B07 WHAT TO DO | long passphrase or a manager; never reuse; two-step login | protect their own accounts tonight |
| B08 OUTRO | sign-off: a fingerprint, a pinch of salt, and a slow hash | — |

## Choices worth defending

- **One field for the middle of the video.** B02, B03, B05 and B06 draw the same 1,000 accounts on the same 32 × 32
  grid, with fingerprint always blue, salt always peach, the slow hash always violet, cracked always red and safe
  always mint, so each new idea lands on a picture the viewer already knows. The tiles are `passwords.py`'s own
  accounts, re-derived and checked against the run, not a decoration: the 82 that light red in B02 are the 82 that
  share one fingerprint.
- **Each fix answers the last weakness.** A hash hides the password but repeats for repeated passwords; salt stops
  the repeats but a fast hash still lets the attacker guess quickly; a slow hash makes every guess cost. B05 then
  runs one list against all three, so the viewer sees each fix's effect in the same units.
- **The demo says how it was rigged.** The attacker's list is the same 1,296 patterns the pretend users chose from,
  so every pattern account was always going to fall; the narration says so ("the same ones my pretend users chose
  from"), and says the random passwords survived because they "weren't on the list", not because they resisted any
  attack. That keeps the lesson honest: what saves a password is not being guessable, and what saves the rest of
  the site is salt and a slow hash.
- **Measured, then projected, and said which.** The 2 ms and the under-a-second are measured; the 3.5 days is the
  same 681,480 guesses at the measured 2.24 a second, and the narration says "would take". All of it is "on my
  laptop", one core, Python: an attacker's graphics card is far faster (FACTCHECK's arithmetic puts the 3.5 days at
  about a minute on one card), so the lesson that survives is the ratio, 389,341 times slower per guess, not the
  days.
- **"Fingerprint", and its limit.** The beginner metaphor carries B01–B05, and B01 says what it is called ("a
  hash"). The fact check made B01 say "the whole fingerprint looks different: about half of its bits flip", because
  the hex a viewer sees changes in 60 of 64 places while the bits change in 127 of 256; both halves of that are true,
  and the picture shows both: the 256 bits in 3D, the start of each hex fingerprint in the HUD.
- **Organisations, not people.** OWASP, LinkedIn and US government guidance are named for what they published or
  what happened to them; no person is named.
- **Defensive only.** Nothing real is attacked or shown: the accounts are invented, the list is the program's own,
  and the tool is Python's `hashlib`. The video teaches why storage choices matter and what a user can do, not how
  to crack anything.
