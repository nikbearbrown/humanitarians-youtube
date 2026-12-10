# PEDAGOGY — Why You Decide the Rules Before You See the Results (claude-hai, 12 beats / ~65 s)

Verdict: PASS — reviewed and approved by Gomathy. Self-check written by the builder after the review cuts; author reviewed and accepted the known weaknesses listed below. Applies to both cuts.

Thesis: deciding your analysis before you see the results is what keeps one
lucky analysis out of a set of many from passing as a finding. Pre-registration
writes the plan down first and puts it in a registry (COS). It makes changes
visible; it doesn't stop them, forbid exploring, or guarantee a true result.
Worked case: Gomathy's Mycroft insider-signals project registered its first
rules before any price or return existed and locked in its backtest plan (Rule 14,
commit 9a21a37) before any return was viewed. The backtest has not run.

Audience (`claude-hai`): students starting out with research and with AI. Spine
question (when to lean on a tool and when not to) lands in B10: ask the AI to
find the choices your plan leaves open, then check whether it found one you missed.

## Act structure

| Beat | Role | Self-check |
|---|---|---|
| B00 | Cold open, required intro line, ask lands answered | ✓ "Hi, I am Gomathy, and this video is about …" are the first words. ~ The AI-voice disclosure is on B01, not B00 (no caption prop on `ClaudeComposerAsk`) |
| B01 | BLUF via hesitant writer | ✓ correction "extra paperwork" → "writing your plan down before you see the data"; disclosure footer. ✗ 4.1 s, short of the ≥ 9 s the law asks for (same trade as insider-buying-noise and p-value) |
| B02 | The problem: forking paths | ✓ 12 analyses from 3 × 2 × 2 choices, one boxed p < 0.05. Constructed tree (labelled in SOURCES.md, not on screen) |
| B03 | The arithmetic | ✓ 1 − 0.95²⁰ ≈ 0.64 typeset; assumptions on screen; computed in `evidence/` |
| B04 | What it is | ✓ COS definition (plan in advance, submitted to a registry) |
| B05 | Simple example | ✓ labelled "Constructed example"; unplanned work labelled exploratory (COS) |
| B06 | My project | ✓ timeline separates "no prices or returns" (Nov 4) from "returns computed, not viewed" (Nov 9) and 9a21a37 (Dec 5) |
| B07 | The backtest rule | ✓ Rule 14 primary outcome, test, freeze. ~ "one test" simplifies 3 groups × 3 periods with Holm families (SOURCES.md) |
| B08 | Limits (Plain register's "where it fails") | ✓ does / doesn't; the real amendment as evidence |
| B09 | Summary (verdict bookend) | ✓ "Result: not yet tested" on screen and spoken |
| B10 | Your turn: prompt + one check | ✓ prompt read aloud; check "did it find one you missed?" |
| B11 | Title-restate outro | ✓ title, "At Humanitarians AI — Gomathy." |

## Known weaknesses (for the author to accept or fix)

1. B01 is under the 9 s hesitant-writer floor.
2. The AI-narration disclosure first appears ~5 s in (B01), after the AI voice has said "I am Gomathy".
3. B02's tree and B05's plan are constructed; only B05 says so on screen.
4. B03's 64% assumes independent tests; real forks on one data set are correlated (stated on screen, not spoken).
5. B07 "one test" is a simplification of Rule 14.
6. "Doesn't guarantee a true result" is an inference, not a COS statement.
7. No source beyond COS for the general claims (Nosek et al. 2018 not used: unverifiable this session).
8. Vertical only: B07's labels differ from landscape ("Abnormal return, 21 days", "Test in both directions") to avoid hyphen runs that fail GATE T; the first one wraps awkwardly ("21 / days").

## Register (Plain)

- One idea per beat; numbers on screen; Mycroft's result neither stated nor implied.
- Hedges only where labelled: "about" (64%), the constructed example, the inferences in SOURCES.md.
- UI chip reads "Claude"; no model versions in narration.
