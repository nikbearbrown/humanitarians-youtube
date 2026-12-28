# Optimus Week 7: closing Part 5's caveats

- **Week:** 15–21 Dec 2026
- **Project:** Known Unknowns — Iacon Optimus Program
- **Project manager:** Shilpa V.
- **Code:** [Nenyax-AI/team-work → cognitive-architectures/known-unknowns](https://github.com/Nenyax-AI/team-work/blob/main/projects/cognitive-architectures/known-unknowns/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Summary

No new result this week, by choice. Part 5 shipped with two figures I had marked indicative and a
set of videos I could not publish, and both were cheaper to close than to carry. The control arm is
finished, the numbers held, and the explainers are clear to go out.

The part worth reading is what finishing the arm turned up. Part 5's finding was that publishing
model responses is useless if the task files are not published too. Reopening those committed files
this week showed the next layer of the same mistake: **the files were committed and my own tools
could not read them back.**

## 1. The claude control arm is finished, and nothing moved

Part 5 reported the `k = 0` sufficiency control for `claude-sonnet-5` on 14 answered tasks against
the other model's 56, and said to read its specificity and AUC as indicative. I ran the remaining
42 calls on the same task file with the same flags: 42 answered, 0 skipped, 0 errors, $4.25.

| figure | on 14 control tasks | on 56 control tasks |
|---|---:|---:|
| AUC on confidence alone | 0.532 | **0.533** |
| specificity | 0.643 | **0.643** |
| balanced accuracy | 0.558 | 0.558 |

Specificity is identical because 36 of 56 is exactly 9 of 14. The confidence scalar is at chance on
four times the data, so Result 4 of Part 5 stands without its caveat.

One number did change, and it is the useful one. Pooled across both arms, this model's mean
confidence was 0.844 when right against 0.859 when wrong — the anti-calibration almost disappearing.
On the full arm it is **0.860 when right against 0.839 when wrong**, which reads as a mildly
well-calibrated model. The pooled figure crossed from "no effect" to "the opposite effect" without
one answer changing, purely on how large each arm was. The split table is the result. The pooled
one is an artifact, and I have said so in the write-up rather than quietly picking the better view.

## 2. Two defects, both the same defect as Part 5's

- **`verify.py` could not read its own committed definitions file.** It opened `--defs` with a
  plain `open()`, the file is committed gzipped, and the reproduction command published in Part 5
  passes it as `.gz`. So the command I published for anyone checking my work fails on the first
  byte. I found it by running that command.
- **`ask.py` could not resume into a committed arm.** It read and appended responses with plain
  `open()`, so resuming into a gzipped response file either crashed or appended plain text into a
  gzip container. The published arms were written plain and gzipped afterwards, which is why it had
  never shown up.

Both are fixed. Neither would have been found by reading the code, and neither raised a failure in
any run that produced a figure. They were found because the rule in this project is to reproduce a
published number before building on it: I re-ran the oracle gate, which scores 1.000 at every tier
in every repository, and re-scored both headline arms, which return 0 of 55 and 0 of 56 exactly as
published.

## 3. The explainers are clear to publish

Each of the four explainers carried two or three **TEXTBOOK** rows in its FACTCHECK — standard
definitions I had used on screen without quoting a named reference. Those were the only thing
holding the reels. They are now cited, in both the landscape and vertical cut of each reel:

| Definition | Reference |
|---|---|
| Calibration | Dawid (1982), *The Well-Calibrated Bayesian*, JASA 77(379), 605–610 |
| ROC area, 0.5 as chance | Hanley and McNeil (1982), *Radiology* 143(1), 29–36 |
| Aggregation reversing sign | Robinson (1950), *American Sociological Review* 15, 351–357 |
| Simpson's paradox | Simpson (1951), *JRSS Series B* 13(2), 238–241 |
| Precision, false positive | Manning, Raghavan and Schütze (2008), *Introduction to Information Retrieval*, ch. 8 |
| Control, confound | Shadish, Cook and Campbell (2002), *Experimental and Quasi-Experimental Designs* |
| Floor effect | Everitt and Skrondal (2010), *The Cambridge Dictionary of Statistics*, 4th ed. |

Each was checked for author, title, journal, volume and pages before it went in. The verdict for
those rows is now `TEXTBOOK-CITED`, which records that the reference is named and checked but that
the wording on screen is mine rather than a quotation. No row is left uncited.

Two FACTCHECK status lines had their TEXTBOOK and ARGUMENT counts the wrong way round. Corrected.

## 4. The reels are filed here

The eight reels' sources are now in [`known-unknowns-videos/`](../known-unknowns-videos/README.md)
— beat sheets, shot lists, prompts, sources, factchecks and gate reports, for both the landscape
and the vertical build of each. Rendered media and QC contact sheets stay out, per the collection
rule; the sixteen 4K masters are on the shared Drive.

## 5. Part 5 written up for the PM

Part 5 as a document rather than a repo entry, which was item 4 on last week's list: the result,
what was measured, why the zero is readable, the reproducibility failure, the limits, and what it
means for the plan. Sent to Shilpa directly rather than linked here.

## What did not get done

- **The unconstrained `direct` arm is still 24 of 46.** The codex plan's usage limit is still in
  force. One call went through on 20 Dec and the provider stopped the run on the same limit, so
  nothing was gained and I left that arm's file untouched rather than committing an error line.
- **No third model family.** That is the measurement that would say what the occluded task is
  really testing, and it needs the usage limit cleared or a budget for a third vendor.
- This was a short working week. The hours record says so.

## Next week

1. The unconstrained arm as soon as the plan's limit resets.
2. A third family, deliberately a non-frontier model.
3. Vary the prompt wording, the largest untested free parameter left.
4. Step 3 of the project plan still cannot be built on the occluded stratum on two model families.
   The architecture work has to produce the signal rather than elicit it from a prompt, and that is
   the next real piece of work.

## Evidence

- [PR #57 — the finished control arm and the two tool fixes](https://github.com/Nenyax-AI/team-work/pull/57) (open, 20 Dec)
- [PR #52 — Part 5 and the explainer videos](https://github.com/Nenyax-AI/team-work/pull/52) (merged into `main`, 14 Dec)
- The addendum at the end of `PART_5_RESULTS.md` carries the before-and-after table, with the
  published figures left standing and marked rather than edited after the fact.

The `team-work` repo is private to the Nenyax organisation, so I repeat the figures here rather
than leaving them behind a link.
