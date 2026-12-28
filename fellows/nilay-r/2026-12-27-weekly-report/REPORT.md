# Weekly Report: week of 2026-12-21

**Project:** Brutalist (source-grounded hallucination verification)
**PM:** Tanmay Sangam
**Fellow:** Nilay R. ([@NilayRaut](https://github.com/NilayRaut))
**Week:** December 21 – December 27, 2026
**Total hours:** 21.68 ([hours file](../weekly-hours/2026-12-21-weekly-hours.md))

---

## Summary

This week turned the train-split results into a paper draft and made the test-split audit ready to start.

- **New finding (train, suggestive):** of RAGTruth's "true but not in the source" spans, checkers seem to go easy on the ones the source actually states, not the ones judged true. On the 180 spans judged in the label pilots, all four checkers flag in-source spans less often than AI-judged-true spans (by 5–23 points), and AI-judged-true spans are flagged about as often as other unsupported content. The samples are small and the verdicts are AI-judged.
- **New finding (train):** scoring these spans as hallucinations, as supported, or leaving them out moves sentence-level AUROC by at most 0.036.
- **Paper:** a full preliminary draft, revised once after a CRITIQ review (the critical finding and 7 of 8 major ones repaired, 1 partly). It is now centred on how often the flag is right: of 180 checked labels, 31% are confirmed right, 33% wrong and 36% undetermined.
- **Test audit:** counts, codebook, audit tool and how-to are done; the codebook was fixed, and AI-assisted predictions were committed, before any test span was judged. The 10-span pilot hasn't been run yet.

---

## Work Completed

### Research

#### 1. Lenient-Rule Analysis and Verdict Cross-Tab on RAGTruth Train
*Research · Experiment*
- Sentence-level AUROC for LettuceDetect, HHEM-2.1-Open, MiniCheck-FT5 and FactCG under three scoring rules (strict / relabel as supported / leave out), from existing checker scores. Plan and predictions committed before the run.
- The rule moves AUROC by at most 0.036 (MiniCheck, QA). Checker order is unchanged in QA and Data2txt; in Summary two checkers are too close to call. 2 of 4 predictions held.
- Cross-tab of checker flags against the 180 label-pilot verdicts, also pre-registered: in-source spans are flagged less than AI-judged-true spans by every checker; the CIs overlap.
- **Deliverable:** results write-ups, tables, scripts, pre-registrations
- **Links:** [cross-tab results](https://github.com/NilayRaut/humanitarians-fellowship/blob/8dffa0218c6f64537bbfc76574185d94391bcb57/research/claimcheck-explore/flag-by-verdict-results.md), [cross-tab plan](https://github.com/NilayRaut/humanitarians-fellowship/blob/6e9b7b22abf06674c13a68ac2ea209329c208471/research/claimcheck-explore/flag-by-verdict-plan.md), [lenient results](https://github.com/NilayRaut/humanitarians-fellowship/blob/48c41744e7b75a4f4a151fea009ad2c2f42b9e86/research/claimcheck-explore/lenient-auroc-results.md), [plan and predictions](https://github.com/NilayRaut/humanitarians-fellowship/blob/d5a6f7810be5491b0eb26ba0359195e0fe7ff90b/research/claimcheck-explore/lenient-auroc-plan.md), [work folder](../2026-12-23-test-audit-prep-and-lenient-rule/README.md)
- **Status:** Complete; not yet independently verified

#### 2. Test-Split Audit: Counts, Codebook and Audit Tool
*Research · Data Audit*
- Test counts (counts only, no text): 101 `implicit_true` spans (Data2txt 44, QA 46, Summary 11).
- Codebook fixed before any judging: six verdicts, truth as of the article's date, a reference required for TRUE/FALSE.
- AI-assisted predictions committed before judging (P1: 28% judged true and not in source, range 20–38%). One codebook amendment, also before judging: GENERIC is asked before TRUE/FALSE.
- Read about 50 training spans to prepare for judging.
- Terminal audit tool with timing, resume and a 30-span self-agreement recheck; 13 tests pass.
- **Deliverable:** counts script and output, codebook, audit tool, how-to
- **Links:** [counts](https://github.com/NilayRaut/humanitarians-fellowship/blob/94831de1dc88d06dae58ef1e6b3ff2d9b0387e23/research/test-audit/test-counts.txt), [codebook](https://github.com/NilayRaut/humanitarians-fellowship/blob/e9c94bfedd5d76f3eab3df3e6e0a2857dc3308ce/research/test-audit/codebook.md), [audit tool](https://github.com/NilayRaut/humanitarians-fellowship/blob/e9c94bfedd5d76f3eab3df3e6e0a2857dc3308ce/scripts/audit_test.py), [how-to](https://github.com/NilayRaut/humanitarians-fellowship/blob/e9c94bfedd5d76f3eab3df3e6e0a2857dc3308ce/research/test-audit/README.md), [predictions and disclosure](https://github.com/NilayRaut/humanitarians-fellowship/blob/e9c94bfedd5d76f3eab3df3e6e0a2857dc3308ce/research/test-audit/predictions.md)
- **Status:** Ready; no test span judged yet, the 10-span timed pilot is next

#### 3. Paper Draft
*Research · Writing*
- Full preliminary draft with Prof. Brown's Research Paper Recipe: abstract, methods, results tables, limitations, an evidence ledger tying every number to its file and commit.
- Separate CRITIQ review (verdict: major revision), then one revision: the critical finding and seven of the eight major ones repaired, the length-confound one only partly; the review record lists each finding and its status.
- Nine cited papers checked against their full text; a pair of figures from earlier notes was not in the cited paper and was removed.
- **Deliverable:** draft, evidence ledger, review record
- **Links:** [draft](https://github.com/NilayRaut/humanitarians-fellowship/blob/549157cdf67530400d48559377e197fc3cf4dd1f/paper/draft.md), [evidence ledger](https://github.com/NilayRaut/humanitarians-fellowship/blob/549157cdf67530400d48559377e197fc3cf4dd1f/paper/evidence.md), [review record](https://github.com/NilayRaut/humanitarians-fellowship/blob/549157cdf67530400d48559377e197fc3cf4dd1f/paper/review.md), [CRITIQ review](https://github.com/NilayRaut/humanitarians-fellowship/blob/549157cdf67530400d48559377e197fc3cf4dd1f/critiq-output/true-but-unsupported-review.md), [work folder](../2026-12-23-paper-draft/README.md)
- **Status:** Preliminary draft, under my review; test-audit sections waiting on data

#### 4. Review Backlog and Citation Checks
*Research · Verification*
- Blind re-check packets for 20 + 20 AI label verdicts and the 9 open WiCE hand-check items; the label viewer now hides AI verdicts unless asked.
- Citations checked against the papers' full text: Cao et al. 2022, Gómez García 2026, Qi et al. 2025, Peisakhovsky et al. 2026, VeriGray, MiniCheck, FactCG, FaithBench, Dubanowska et al. 2025; McKenna et al. 2023 confirmed from its arXiv page.
- **Deliverable:** review packets, citation notes
- **Links:** [v1 packet](https://github.com/NilayRaut/humanitarians-fellowship/blob/1a435f42eeea84486219d899ddefcc0df0289c10/research/claimcheck-explore/label-check/nilay-recheck-packet.md), [WiCE packet commit](https://github.com/NilayRaut/humanitarians-fellowship/commit/33a645c17edda6f001f28f330e410a2bd7d1ab95), [McKenna check](https://github.com/NilayRaut/humanitarians-fellowship/commit/780ffc046ce270cd0221d961946d2c4847565459), [evidence ledger](https://github.com/NilayRaut/humanitarians-fellowship/blob/549157cdf67530400d48559377e197fc3cf4dd1f/paper/evidence.md)
- **Status:** Packets ready; re-checks not started

### Reporting

#### 5. Weekly Report, Deck and PM Update
*Documentation · Reporting*
- Sent last week's update to my PM.
- **Deliverable:** this report, the deck, frictional logs
- **Links:** [Deck](../2026-12-27-weekly-presentation/slides.html), [Frictional log](FRICTIONAL.md)
- **Status:** Complete; posted on the [PR #485](https://github.com/nikbearbrown/humanitarians-youtube/pull/485) branch (still no direct-post access)

### Video

#### 6. Videos: Weekly Progress Update and "Why Write Your Predictions Down First?"
*Documentation · Video Production*
- Two videos in 16:9 and native 9:16 (1:01 and 0:50). Scripts drafted with Claude Code and checked against the result files.
- **Links:**
  - [Videos on Drive (16:9 and 9:16)](https://drive.google.com/drive/folders/1PI3kt5d-WGOL5S8uiHjM-RvK0oyOubZc?usp=sharing)
  - [Progress update folder](../2026-12-27-progress-week-of-12-21/README.md), [STEM video folder](../2026-12-27-predictions-first/README.md)
- **Status:** Complete; PM review pending

---

**Presentation:** not presented. The Friday office hours fall on 12/25 this week.

**Challenges:**
- Christmas week, so progress was slower than usual.
- Reading training spans to prepare for the audit takes a lot of time, because I sometimes need to understand the context first.
- The test audit has to be done by hand, and it hasn't started.
- The label checks are still AI-only; none of the 40 packet verdicts has been re-checked by hand yet.
- The cross-tab and lenient-rule results are AI-run and not yet independently verified; the label verdicts behind the cross-tab are AI-judged.

**Goals for next week:** run the 10-span timed pilot and set the time limit; start on the other 91 test spans; read the paper draft and decide its main claim.

**AI use:** I set the direction, read training spans, and reviewed the branches and the audit plan. Claude Code was used for the analysis and tool code, the two train analyses, and drafts of the codebook, paper, report and deck. Claude agents were used for the review packets, citation checks and the CRITIQ review. The test-audit predictions are AI-assisted.
