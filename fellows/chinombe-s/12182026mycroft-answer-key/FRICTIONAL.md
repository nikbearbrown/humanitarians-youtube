# Friction log — Sprint 17

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 17 of 17
**Commit:** [`2aca682`](https://github.com/nikbearbrown/mycroft/commit/2aca68240d415f8961d6f966261300716183938a) — *Gateway Sprint 17: an answer key for the only task type without one*
**Pull request:** [#118](https://github.com/nikbearbrown/mycroft/pull/118), merged 20 December 2026
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)
**Drive:** [weekly progress folder](https://drive.google.com/drive/folders/1Gig_HgMelckW8ichDe1VqoIYL-Wi52Kb?usp=sharing) · [STEM topic folder](https://drive.google.com/drive/folders/1q8qv5bCCKaIOVN7ZZCgt50Ro04D7y9Ns?usp=sharing)
**STEM topic:** [REPORT.md](../12182026sparse-attention/REPORT.md) · [FRICTIONAL.md](../12182026sparse-attention/FRICTIONAL.md)

---

## 1. I was one command away from measuring the wrong thing three more times

Sprint 16's closing line was that the tier question now waits on repeats. The plan for this week was to buy them: 66 calls, about three cents, done in an afternoon.

What stopped me was a sentence I had written myself in Sprint 16's own report — that `required_keys` is a shape check and a wrong report with four correct keys passes. I had written it as a caveat. It was actually a reason not to proceed.

**The lesson that generalises.** A limitation you can state fluently is not a limitation you have acted on. I had the right words in the right document a week early and still planned the wrong sprint.

## 2. The exemption was already written down, and had been ignored twice

`tests/test_fixtures.py` carried this, in writing:

> `contradiction_report` was added in policy 0.4.0 from a live run (FINDINGS section 17); **its fixtures are owed before any result quotes it.**

Sprints 14 and 16 both quoted results from it.

Worse — and better — the exemption was built to dismantle itself: the test asserts the exempt type has *zero* fixtures, so it fails the moment someone adds one, forcing the exemption to be deleted rather than left to rot. It worked exactly as designed. It just could not make anyone read it.

**Status.** The exemption's condition is now met and the note was accurate the whole time.

## 3. My first fix for the deadlock was the dangerous one

Dropping a new fixture file into `fixtures/` registers as drift. All three benchmark runners exit on drift. The gate that would clear it, `freeze()`, refuses while labels are unreviewed. So drafting fixtures stopped the benchmark with no way out.

I started writing a change to `check_manifest` to tolerate an all-unreviewed new file. Then I checked what would happen if it worked: `load()` would hand the eleven drafts to `run.py`, which scores routing agreement as `routed_tier == expected_tier` — and an unreviewed fixture's `expected_tier` is null. Eleven drafts, eleven silent disagreements, and a quietly lowered agreement rate in the next benchmark.

**What I did instead.** Put the drafts in `fixtures/pending/`, which `load()`'s top-level glob cannot see, and wrote a test that fails if the glob ever goes recursive.

**What I did not do.** Fix the underlying gap. `fixtures.py` says an unreviewed fixture "loads and tests"; the manifest makes one halt every runner. Those two statements disagree, which under P6 is a logged defect rather than something for me to quietly resolve while doing something else.

## 4. Writing a test to keep a hole open, rather than closing it

`grading.value_matches` passes when any accepted value appears. For the two requests carrying two flags, that means the key can confirm one flag and cannot require both — and dropping a flag is the likeliest real failure on this task.

The honest options were to fix the grader, which is a change to shared machinery I did not need this week, or to write the limitation down. I did a third thing: wrote a test asserting the hole exists, with a message saying that if it ever fails, the grader has gained all-of matching and the test should be deleted and these two fixtures tightened.

It is a strange thing to assert in a test suite. It means the limitation cannot be forgotten and cannot be half-fixed.

## 5. An encoding slip would have been permanent

Reading the handoff files without pinning UTF-8 turns every em-dash into mojibake on this machine — the default codepage is not UTF-8. I hit it on my first exploratory command and assumed for a minute that the source data was corrupt. It was not; my reader was.

It matters more here than usual because a fixture set is **frozen**. A mojibake em-dash introduced at generation time gets hashed into the manifest and becomes the answer key.

**Fixed.** The generator pins `encoding="utf-8"` with a comment saying why, and a test asserts all eleven inputs still contain a real em-dash and no mojibake sequence.

## 6. No model was called, and that was the point

This sprint spent nothing. Every claim in the report is a property of the code — provable by running the test suite — or a count of files. The finding that justifies the whole week is a test that constructs a report by hand and grades it.

Worth recording because the instinct on a measurement project is that a week without a measurement is a week without a result.

---

## Open at the close

| Item | Since |
|---|---|
| Rotate the Groq API key | 10 Sep 2026 |
| Label the 11 fixtures — the gate this sprint stops at | 20 Dec 2026 |
| `check_manifest` cannot express "being drafted" (§3) | 20 Dec 2026 |
| `value_matches` is any-of, so two-flag requests are under-checked (§4) | 20 Dec 2026 |
| `FINDINGS.md` carries section 16 twice, with conflicting prices | 14 Dec 2026 |
| The two disputed fixtures (`contra-003`, `extract-004`) | 10 Sep 2026 |
| Sprint 5 and Sprint 7 run-log backfill | Sep / Oct 2026 |
