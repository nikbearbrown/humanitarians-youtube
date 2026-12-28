# Weekly presentation — 2026-12-16

**Project:** Mycroft  
**Project Manager:** Durga Sai Tanmay Sangam  
**Fellow:** Uday S. ([@Udaydsmls](https://github.com/Udaydsmls))  
**Reporting period:** 9 – 16 Dec 2026

- **Deck:** [slides.html](slides.html) (arrow keys, space or click to move; prints one slide per page)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Week of 9 – 16 Dec

- **Mycroft: built step 2 (ingest) of the Retail Investor Anxiety Index.**
  Commit [`fc94c49`](https://github.com/Udaydsmls/mycroft/commit/fc94c49308364f2fb506fb4bebd121084cf0aaa5)
  on branch `feat/retail-anxiety-index-step2`. The branch is stacked on last week's step-1 branch, which
  isn't merged yet.
  - **The step's whole job is to change nothing.** It carries every listing into the raw layer exactly as
    received. The 15 planted defects have to arrive still broken, because steps 3–5, which must catch
    them, don't exist yet.
  - **The step records what it didn't do.** The output has `recount_performed: false`, with a note
    beside it saying that recounting belongs to step 3.
  - **Transport checked three ways.**
    - All 5 readable listings are carried identical to the fixtures.
    - The truncated file has the same SHA-256 at both ends.
    - The planted defect D15 (a listing that declares 8 posts but contains 7) arrives still wrong,
      with the declared 8 carried as written.
  - **Outside-connection ledger.** The original makes 7 outside connections:
    - 3 are Reddit fetches, marked available because fixtures stand in for them.
    - 4 are marked approval-required and are not made: the model calls, the Supabase write, the chart
      URLs and the webhook replies.
    - For each credential, the ledger records only whether its environment variable is set, never the
      value (`credential values read: false`).
  - **Finding.** The original workflow types its Supabase key straight into the node instead of reading
    it from the environment. The run doesn't stop, and the reason is written in the output: the value
    is a placeholder, and that node is never called in sample mode (`applies-now: false`).
  - **Testing.** The self-test now runs 51 checks (21 new) and passes 51/51. A rerun produces
    byte-identical files, because output timestamps come from the frozen clock in the run envelope.
    All six planted bugs are caught by name, and the recipe text is untouched.
  - **Recount.** The commit says "six deliberate breaks"; the source numbers five, and one of them is
    asserted two ways. This is the same counting convention as last week, so I noted it rather than
    calling it wrong. The `--input` and `--output` flags aren't reported by the checker, because they
    are in its explicit exemption for those two flags. That was a deliberate decision, not a defect.
  - Frictional log: [`../frictional-logs/2026-12-15-retail-anxiety-step2.md`](../frictional-logs/2026-12-15-retail-anxiety-step2.md)
- **Progress video, Mycroft episode 17: *It Arrives Still Wrong*.**
  [2026-12-15-mycroft-weekly-it-arrives-still-wrong/](../2026-12-15-mycroft-weekly-it-arrives-still-wrong/).
  12 beats, ~4:11 (250.57 s measured), voiced by Onyx. It is a direct sequel to episode 16.
- **STEM/AI video: *Faster At What, Exactly?*** (AI coding and game development).
  [2026-12-15-faster-at-what-exactly/](../2026-12-15-faster-at-what-exactly/).
  12 beats, ~5:11 (310.89 s measured). Three randomised trials:
  - **Freelancers writing a server from an empty file:** 55.8% faster.
  - **Google engineers inside an existing 474-line changelist:** about 21% faster, which is not
    statistically significant.
  - **Experienced maintainers on their own long-running repositories:** 19% more time. These developers
    estimated afterwards that AI had saved them 20%.
- **Pull request for this work:** [nikbearbrown/humanitarians-youtube#628](https://github.com/nikbearbrown/humanitarians-youtube/pull/628)

## Open items

- Steps 3–6 are not built. Step 3 has to do the recount that step 2 deliberately skips, and catch D15.
- The step-1 and step-2 branches are stacked and neither is merged yet.
- The original's hardcoded Supabase key needs a decision before any non-sample run.
- The recipe documents only `--sample`, so step 2 ingests every dataset the run envelope names instead of
  taking a flag. Adding a flag would mean editing another author's recipe text.

## Video masters

- [Google Drive: this week's rendered videos](https://drive.google.com/drive/folders/1B4XJHv2bhd4iu8EhjfONRFgzm4UkVqOj)
