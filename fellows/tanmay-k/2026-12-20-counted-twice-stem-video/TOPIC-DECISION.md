# Week 36 topic selection (2026-12-24)

**Rule:** the topic comes from a `claude-for-<topic>/<topic>` folder in `humanitarians-youtube` and is available only if no fellow (including us) has covered it. A library film that is already built is a starting point, not a reason to drop the topic.

**Pick (chosen by Tanmay):** `claude-for-finance/nbb-behavioral-debiaser` (library title "Reference Class Forecasting: Replacing Hope with Base Rates").

## What the library already says (read before forming an angle)
Source reel `claude-for-finance/behavioral-debiaser`, plus `nbb-behavioral-debiaser` and `claude/claude-youtube/claude-liam-behavioral-debiaser`. Sibling: `ma-synergy-haircut` (and its `nbb-` / `claude-liam-` variants). Listed as taken in our Week 18 sweep.

- Claim: M&A synergy estimates run 20 to 40 percent above realizations; reference class forecasting swaps the inside view for base rates.
- Case: revenue synergies 120 -> 54 million, integration costs 40 -> 52 million, adjusted max price 920 million against a 1.1 billion deal; breakeven needs 91 percent revenue realization against a historical p75 of 60 percent. (Sibling: 972 million cap, 45 percent base rate.)
- Frame: planning fallacy, overconfidence, inside view versus outside view.

Taken, do not reuse: the synergy numbers, the inside/outside-view frame, the three-bias haircut.

## Sweep result (read-only)
- **Fellows:** no folder or ref name matches debiaser, behavioral, synergy, reference-class, planning, optimism or forecast (112 refs, local checkout). Nearest: `sanjana-r/09-19-2026 ai-effort-estimation` teaches reference-class forecasting for sprint estimates (four steps, ranges, velocity). Mechanism covered there; do not repeat it.
- **Our own films, Weeks 15 to 35:** nothing in Weeks 21 to 35. Library siblings only appear in the Week 18 taken lists.
- **Correction (2026-12-24):** the first pass above searched the local checkout, which is 1,607 commits behind `origin/main`. Re-run on `origin/main`: the debiaser topic is still untouched by fellows, but **winner's curse is taken**.
  - `sudhanva-d/2026-11-29-rl-environments/winners-curse`: "The Winner's Curse", pick the best of several noisy scores, simulated toy, re-test on fresh seeds; cites Capen/Clapp/Campbell 1971, Thaler 1988, Cawley and Talbot 2010.
  - `jainil-s/2026-11-06-ai-significant-on-tuesday`: winner's curse as one step in a sequential-testing film.
  - Our rule: a new instance of an old claim fails. **Winner's curse is dropped as the angle.**
- **Other idea hits on `origin/main` fellows:** `sanjana-r/09-19-2026 ai-effort-estimation` (reference class, planning fallacy, inside/outside view); `kehinde-o/2026-09-24-the-number-that-shrank` (shrinkage); calibration films by pranavi-j, ushasvi-r, ameya-p (overconfidence as a confidence-vs-accuracy gap); no fellow folder on debiasing, synergy or M&A.

## What this check did not cover
- Fellow branches other than `origin/main` were checked by diffing each against main for "winner's curse" / "optimizer's curse" / "common value auction": no further hits.
- Local checkout only; unpushed fellow work is invisible. **Re-run immediately before staging.**

## Angle: stacked haircuts (chosen by Tanmay 2026-12-24; sweep clear)
**Question:** when you correct an estimate for several biases one after another, how large is the correction in total, and when does it stop being the product of the separate ones? Our own simulation, built from scratch: several error sources with a chosen correlation between them, corrections applied separately and then together, measured against the true value.

**Sweep on `origin/main` (2026-12-24), then branch diffs:**
- Phrases searched: haircut, stacked/stacking corrections|adjustments|discounts|biases, corrections compounding|multiplying|overlapping|double counting, correlated or independent biases, bias correction. **No fellow hit.** The only "haircut" hits are the library's own `ma-synergy-haircut` reel (taken, not reused) and two library files unrelated to this idea.
- Neighbours read and cleared: `vikhyat-r/2026-11-12-copies-of-copies` (errors compounding over model generations: a different object, models trained on their own output) and `supriya-k/2026-12-14-what-makes-an-ai-agent-different-from-a-chatbot` (a tool loop). Neither corrects an estimate for several biases.
- Branch diffs against main (every other remote ref): no hit.
- Our own Weeks 15 to 35: only topic-pool lists that name the library reels; no film.

**Keep clear of:** Sanjana R.'s reference-class method for sprint estimates; Kehinde O.'s shrinkage film; the calibration films (confidence versus accuracy); Sudhanva D.'s winner's curse; the library reel's synergy numbers and its inside/outside-view frame.

**Not covered:** local refs only (unpushed fellow work not visible); file contents over 400 KB and media not scanned. **Re-run on `origin/main` immediately before staging.**

## The two risks
**1. Channel safety.** Own simulation only; no real deals, companies, people or prices; library title and M&A numbers not used; no personalised investment advice.
**2. Scope.** Claims stay inside the simulated model (chosen error sources, chosen correlations); the film does not claim any real forecaster's biases are correlated by a given amount. One closing statement of what the simulation does and does not show; FACTCHECK marks each sentence "model" or "textbook".

## Sanity check before drafting (2026-12-24, scratch run, not the film's code)
Model: log overstatement = sum of three causes' exposures x effect (0.10 each) + noise; each haircut is the slope of overstatement on that cause alone (how a single-cause haircut is naturally measured from past outcomes); stack = sum of the three slopes. 400,000 simulated deals per setting.

| correlation between causes | true total | stacked haircuts | ratio |
|---|---|---|---|
| 0 | 0.300 | 0.299 | 1.00 |
| 0.25 | 0.300 | 0.450 | 1.50 |
| 0.50 | 0.300 | 0.600 | 2.00 |
| 0.75 | 0.300 | 0.749 | 2.50 |

Matches the closed form 1 + (k-1) x correlation for k equal causes. The effect is real in the model; it is a hypothesis about forecasting practice only to the extent that real haircuts are measured one cause at a time. The film must say that once and not claim it of any real forecaster. (numpy printed matmul warnings on this Mac; results agree with theory.)

## Angle candidates (for Tanmay to choose; none built)
**A. "Counted Twice."** Each haircut, measured on its own, also absorbs the other causes it travels with. Stack three and the correction overshoots by 1 + (k-1) x correlation: 2x at correlation 0.5. Own simulation sweeps correlation and number of causes, and shows the overshoot as a deal that was fairly priced getting rejected. Teachable move: ask of every haircut whether it was measured holding the others fixed. Narrowest and cleanest; the measured table above is its spine.
**B. "Report the Total, Not the Split."** The fix. Fit the causes jointly and the total comes back right even when the split between causes is unknowable: as correlation approaches 1, each cause's share becomes unstable while their sum stays put. Simulation shows the spread of each share versus the spread of the total across repeated samples. Teachable move: quote the total correction with its range, not a list of per-cause haircuts. Risk: reads as A's second half; best as a late act of A rather than its own film.
**C. "Three Haircuts, One Cause."** One hidden driver (call it optimism) shows up as three symptoms; haircutting the symptoms versus correcting the one cause. Widest and most intuitive, but needs a hidden-variable story that is easiest to over-claim about real people; the sweep did not look at psychology-of-optimism films in depth.

**Recommendation:** A, with B's finding as the closing act (two beats). Keeps one claim, one measured figure, and the "model only" boundary clean.

Compute: seconds, single core; no heavy jobs. Sweep to measure: correlation 0 to 0.9, k = 2 to 6, unequal effect sizes, and sample size for B.

## DECISION (2026-12-24): Tanmay chose A with B as the closing act
Working title (not final): "Counted Twice". Library title not used. One claim: separately measured haircuts, stacked, overshoot by 1 + (k-1) x correlation when the causes are correlated. Closing act: fit jointly and report the total with its range, because the split is unstable as correlation approaches 1 while the total is not.
Next: ANGLE.md, then measurement plan, then READ-ALOUD draft (Gate P). Re-run the origin/main sweep before staging.

## Final sweep before staging (2026-12-24, read-only, GitHub API and code search on `nikbearbrown/humanitarians-youtube`)
- **Main tree:** 56,850 paths, 1,822 fellow folders; **no fellow folder name** contains haircut, double count, stack, omitted, counted, correlated, overlap, adjust, collinear, bias correction, reference class, shrink or winner (the library's own `behavioral-debiaser` and `ma-synergy-haircut` reels, our starting point, are the only matches).
- **Code search (default branch):** "stacked haircuts", "omitted-variable bias", "omitted variable bias", "haircuts correlation", "double counting correction": no hits. "counted twice": one hit, a label ("COUNTED TWICE", one bird, three overlapping boxes) in a September object-detection plate script by another fellow; a different topic and not a film title.
- **Moved branches** (17 moved since 2026-12-13): 13 compared against main by folder names; **no keyword hits**. Not read: file contents on those branches; code search covers the default branch only.
- **Result:** no change to the angle. Re-run once more immediately before any push.
- **Staging note:** the folder is dated 2026-12-20 on Tanmay's instruction; the sweep and the final masters are dated 2026-12-24.
