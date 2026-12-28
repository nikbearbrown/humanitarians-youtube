# PEDAGOGY — From 50,000 Insider Buys to 518 Strong Signals (claude-hai, 12 beats / ~65.5 s)

Verdict: PASS — reviewed and approved by Gomathy. Self-check written by the builder after the review cuts; author reviewed and accepted the known weaknesses listed below. Applies to both cuts.
`vertical/` carries the same narration and audio; on-screen
text is shortened only where portrait width required it (see `vertical/BUILD-LOG.md`).

Thesis: the Mycroft SIGNALS stage turns 50,446 eligible insider buys (after
excluding 508 fund issuers) into 4,341 clusters, of which 518 are labelled
STRONG under pre-registered Rule 13. STRONG is **a label, not a result**: the
Rule 14 backtest has not been run, so nothing here says how these stocks did.
Primary source: Gomathy's committed Mycroft files at 9a21a37, 838dde3, 78872e5,
2c52d54 (see `SOURCES.md`).

Audience (`claude-hai`): students getting started with AI and with financial
data. Spine question (when to lean on a tool, when not to) lands in B05, B08–B10:
fix the scoring rules and threshold without looking at outcomes, check the code
against the registered rules, and when you ask an AI to score a cluster, check
it used dollar value, not share count.

## Act structure

| Beat | Role | Self-check |
|---|---|---|
| B00 | Cold open; required intro line (FELLOWS-SUBMISSION.md) | ✓ starts exactly "Hi, I am Gomathy, and this video is about …". The AI-voice disclosure is not on B00: the compile caption was removed (it sat below title-safe and failed 9:16 GATE V); the disclosure now appears inside the safe area on B01 and B11 |
| B01 | BLUF via hesitant writer | ✓ correction is the misconception the reel dismantles: "is a sign the stock will rise." → "is a pattern I can score."; the deleted line is never asserted; "Narration: AI voice (Kokoro)" in soft ink inside the safe area for the whole beat, so the AI voice is not passed off as Gomathy's recording. ✗ ~5.9 s, short of the ≥ 9 s the law asks for (same trade as insider-buying-noise and p-value) |
| B02 | Framework: what is eligible | ✓ 78,495 → 63,046 → 50,446 with exact counts; 508 of 4,005 issuers are funds. ~ "earlier filters" compresses Rules 1–4 and 10 into one row (covered by the previous reel) |
| B03 | Mechanism: the cluster window | ✓ 30-day window, second insider = signal date, joint filers once. ~ an illustration, not a real cluster (labelled) |
| B04 | Mechanism: the score | ✓ Rule 13 role weights and size factors on screen; MathTex formula; worked example 3×2 + 2×1 = 8 (labelled illustration). Ink only; CEO/CFO emphasised by bold + ink box |
| B05 | Mechanism: the threshold | ✓ ⌈0.9 × 4,341⌉ = 3,907 → T_strong = 12; "from scores only, never returns"; Rule 13's own limitation stated. No score distribution drawn (not in the source files) |
| B06 | The other STRONG conditions | ✓ three conditions from Rule 13 (score > 0 implied by ≥ 12, not shown) |
| B07 | Result of the labelling (counts only) | ✓ 518 STRONG + 3,823 WATCH = 4,341; SKIP 23,303 (46.19%); by period 160 / 358 |
| B08 | Falsifiability / checks | ✓ G4 28 of 28 registered values match the code; G5 25 of 25 sampled links resolve; no returns read. ~ G6 attestation still pending and not claimed |
| B09 | Verdict | ✓ "STRONG is a label, not a result. The backtest hasn't been run." No return result stated or implied |
| B10 | Handoff (scaffolded task) | ✓ prompt read aloud; check line "dollars, not shares?" names the most likely scoring mistake (size factor is purchase value). ~ the prompt was shortened for runtime (dropped "and show the math") |
| B11 | Title-restate outro | ✓ title restated; "@HumanitariansAI" on the card; AI-narration disclosure inside title-safe. ~ the spoken "At Humanitarians AI" was cut for runtime |

## Teaching-arc checklist

FRAMEWORK ✓ (B02) | WORKED EXAMPLE ✓ (B04, illustration) | FALSIFIABILITY ✓ (B05 scores-only threshold, B08 gates, B09 backtest not run) |
SCAFFOLDED TASK ✓ (B10) | BOOKENDS ✓ (B00/B01, B10/B11) | NO-SOURCE-NO-VERDICT ✓ (no verdict on returns)

## Known weaknesses (for the reviewer)

- B01 shorter than the ≥ 9 s hesitant-writer guideline.
- The title says "Strong Signals"; the body consistently says "STRONG" is a label. A viewer who only reads the title could take "signals" as predictive.
- The worked example (B04) and the timeline (B03) are illustrations; no real cluster is shown because `clusters.json` is not in the cited commits.
- The AI-narration caption appears in B00 only, and it sits below the title-safe area in both orientations (placed by `compile.py`; see BUILD-LOG.md, "Open"). GATE V did not check it in landscape.

PM review gates (FELLOWS-SUBMISSION.md) and the YouTube 4K check: pending.
