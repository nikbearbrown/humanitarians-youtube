# FACTCHECK — Shadow Mode: Testing an AI Feature Before Anyone Sees It

**Lightweight pass** (per `metadata.source`): this reel describes a widely
used, well-established software/ML engineering testing practice ("shadow
mode" / "shadow testing" / "dark launch" comparison), without naming any
specific real company, product, or incident. No statistic is cited.

## Claims audited

1. **"Before a new AI feature ever reaches a real user, it can run
   silently in the background on real traffic, comparing its answers to
   whatever's already live, with nobody seeing the new version yet"** —
   this describes the standard "shadow mode" / "shadow deployment"
   pattern used broadly across software and ML engineering (running a new
   version against production traffic without serving its output to
   users, for comparison purposes). This is a well-documented, widely
   practiced technique, not a claim about any specific company's
   implementation.
2. **"This lets teams catch bad behavior at scale, on real messy data,
   before a single person is ever affected"** — a straightforward logical
   consequence of the shadow-mode pattern described above (if the new
   version never serves a real user, no real user can be affected by its
   output during that phase). Not a cited statistic — a description of
   the mechanism's own logic.
3. **"The opposite of 'ship it and see what breaks'"** — a rhetorical
   contrast the reel draws for clarity, not an empirical claim about any
   specific company's actual practice.
4. **"The safest place to find out if an AI feature works is before
   anyone's actually using it"** — the reel's takeaway thesis, a design/
   engineering-practice recommendation, not a factual claim requiring a
   citation.

## Verdict

**PASS.** No real company, product, or incident is named or implied
anywhere in the script. The described testing pattern (shadow mode) is a
standard, widely documented practice, not attributed to any specific real
implementation. DOUBLE-CHECK LAW and NO-SOURCE-NO-VERDICT are satisfied —
nothing in the script requires external sourcing.
