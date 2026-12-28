# Frictional log: progress week 2 (2026-11-06 to 2026-11-12)

Entries are appended, never rewritten. This week is a backfill. Each entry was written on 2026-12-07 from the project work log, not at the time.

## 2026-11-07, Part 1 (backfill entry, written 2026-12-07)

**What I tried and expected.** I expected to calibrate three toy domains to a usable difficulty, freeze the method, and then measure how injected verifier error changes learning. I expected a clean dose-response curve.

**Where it resisted and what I did next.**

- Calibration failed in all three domains at the default settings. ADD n=3 was too hard (final accuracy 0.023). NIM m=4 was too hard and its fallback m=3 was too easy (final 0.982). SAT was too hard at both difficulties. Zero included domains would have meant no testbed.
- The fix was a pre-registered budget pass, amended into the method before any budget-pass run. An independent reviewer said the first version had a cliff: a domain could fail only because the budget grid was coarse. The method was amended again to traverse the whole grid. A third amendment fixed what "settled" means, after an audit.
- An audit-trail claim in the failure log was not accurate (a data rewrite had changed the last digit of 8 of 11 values). It was corrected, with no decision affected.
- Three real-judge arms collapsed into one judge, because the selection rule picked the same judge for all three roles in every domain. I recorded it as a change with a reason instead of editing the frozen text.
- An independent attack found a real defect: the pre-registered difficulty sweep for the ladder was never run. The logged decision was not to run it afterwards, because a post-hoc run cannot restore pre-registration status, and it is listed as a limit.
- One sentence in the report later turned out to state a B3 interaction direction backwards. It was found by independent review on 2026-11-21 (see week 4).

**What AI tools or other people contributed.** AI agents ran the calibration, the controls, the ladder, the dose-response runs and the analysis. Separate agents audited the metric definitions, reimplemented the gate and the headline numbers from the method text alone, and attacked the results. I accepted their pass results where they were checked against raw files. The log shows amendment "decisions" and a declined suggestion (an optional stronger margin rule was declined to keep calibration bounded) under the coordinating agent's name. I reviewed the output by hand before pushing: the frozen method hash matched the log, nothing changed outside the project folder, and the new files had no em-dashes or en-dashes.

**What is understood and what is open.** Understood: in the toy testbed, more injected verifier error means less learning, in all three domains. Open: whether the result holds at other difficulties (not run), whether judges of different quality behave differently (one judge only), and whether any of it carries to real systems. The test is underpowered by its own pre-registered measure.

## 2026-11-07, Part 2 (backfill entry, written 2026-12-07)

**What I tried and expected.** I expected to collect public benchmark progress series for several domains, score each domain's verifier cost and soundness, and see whether cheaper or sounder verifiers go with faster progress.

**Where it resisted and what I did next.**

- No public series could fill the "model-judged" slot at first. Chatbot Arena is judged by crowds, not models. A fourth collection job added AlpacaEval 2.0 (4 points, the minimum).
- Summarization and agentic tasks were dropped: only automatic-checker series existed for the first, and the second fails the "no cheap verifier" criterion. I recorded the drop as a finding.
- The Elo-based improvement rate had a sign problem: the written formula contradicted its own rationale. I applied the frozen formula literally, reported the sign-flipped reading beside it, and recorded the issue for the next part.
- Soundness had no variation (all 9 known domains are exact), so its correlation is undefined. I reported it as undefined and did not impute.
- A timing re-measure for one checker (ImageNet) failed the 50% tolerance on the first pass. A diagnosis called it timer noise at the nanosecond scale. One protocol-conformant re-measure was done, and the result is unchanged under either value.

**What AI tools or other people contributed.** AI agents collected and sourced the series, ran the analysis, attacked it and reimplemented it. A fresh agent tested SKILL.md on a domain outside the study. Another agent wrote REPORT.md. I accepted the reports after reading the pass records. I did not accept Part 1 as support for the real-world claim, and I wrote that into my review note.

**What is understood and what is open.** Understood: the cross-domain cost correlation is negative but not significant. Open: soundness could not be tested at all in real domains. That is the main reason Part 3 exists.

## How I used AI in this week

I used AI coding assistants and independent review agents to draft and check code and analysis. I made the design decisions I describe above, reviewed the output before pushing it, and confirmed the pre-registered decisions. The work log records many of the 2026-11-07 amendment decisions under the coordinating agent's name.
