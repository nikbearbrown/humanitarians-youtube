# Weekly presentation — 2026-12-23

**Project:** Mycroft  
**Project Manager:** Durga Sai Tanmay Sangam  
**Fellow:** Uday S. ([@Udaydsmls](https://github.com/Udaydsmls))  
**Reporting period:** 17 – 23 Dec 2026

- **Deck:** [slides.html](slides.html) (arrow keys, space or click to move; prints one slide per page)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Week of 17 – 23 Dec

- **Mycroft: built step 3 (validate data shape) of the Retail Investor Anxiety Index.**
  Commit [`5cbdda6`](https://github.com/Udaydsmls/mycroft/commit/5cbdda6d5606e7426a440697d0d28ce119a77c3e)
  on branch `feat/retail-anxiety-index-step3`, rebased on `main` now that step 2 is merged.
  - **It catches exactly its own five defects.** The corpus assigned 5 of its 15 planted defects to
    step 3, and step 3 caught those same five and nothing else:
    - the unparseable file, in parse errors
    - the post with no data object, in shape errors
    - the blank title and the missing id, in missing fields
    - the listing that declares 8 posts but holds 7, in record count
  - **The key decision is what it keeps.** Of the 15 posts in the defective set, 13 are promoted and 2
    are withheld: the post with no data object and the post with a blank title. Nothing downstream can
    use those two.
    - The two posts with no id are reported but kept. They are duplicates of each other, which is
      defect D06, graded at step 4.
    - Withholding them, as the market-sentiment rule does, would have hidden D06 behind the
      missing-id defect.
  - **It judges without editing.** All 24 promoted clean posts are identical, field for field, to what
    step 2 carried in. The string `1.2k` (defect D07) reaches the verified layer still a string, for
    step 4 to catch.
  - **A clean result isn't a "pass".** The output lists what this step did not check (duplicates,
    types, timestamps, ranges, slang tickers, empty subreddits). On the clean set (24 posts in,
    24 promoted, no findings), the audit still declines to say "pass" and leaves that decision to the
    human at gate 3.
  - **Testing.** The self-test runs 80 checks (29 new), graded against the manifest's own defect
    catalogue, and passes 80/80. The repository is unchanged afterwards and a rerun is byte-identical.
    On the defective set, the run halts after reporting everything, not before.
  - **Recount.**
    - A word count for "pass" found one occurrence per file. It's the sentence saying the audit
      doesn't say pass, so counting would have reported a defect that doesn't exist.
    - I guessed two output field names wrong before reading the schema, which produced empty results.
    - The mutation run (7/7 planted bugs caught by name) is the commit's claim; I didn't reproduce it.
  - Frictional log: [`../frictional-logs/2026-12-23-retail-anxiety-step3.md`](../frictional-logs/2026-12-23-retail-anxiety-step3.md)
- **Progress video, Mycroft episode 18: *One Defect Behind Another*.**
  [2026-12-23-mycroft-weekly-one-defect-behind-another/](../2026-12-23-mycroft-weekly-one-defect-behind-another/).
  12 beats, ~4:17 (256.52 s measured), voiced by Onyx. It is the third episode of the recipe arc.
- **STEM/AI video: *The Coach Was A Person*** (AI and personal spending).
  [2026-12-23-the-coach-was-a-person/](../2026-12-23-the-coach-was-a-person/).
  10 beats, ~4:06 (245.55 s measured).
  - **The randomised evidence is for human financial coaching.** At The Financial Clinic, those offered
    coaching ended with savings $1,187 higher, past-due debt $633 lower and credit scores 21 points
    higher. At Branches, total debt fell by $10,644.
  - **I found no published results for AI coaching.** The only matching paper is a study design with no
    results, in a journal I couldn't verify.
- **Pull request for this work:** [nikbearbrown/humanitarians-youtube#667](https://github.com/nikbearbrown/humanitarians-youtube/pull/667)

## Open items

- Steps 4–6 are not built. Step 4 has to catch D06 (the duplicate id-less posts) and D07 (`1.2k`).
- Step 3 correctly halts on the defective set's unparseable file. That means a completed full sample
  run for promotion needs an envelope that names only the clean set. This decision is still to be made.
- The step-3 mutation run (7/7) hasn't been reproduced independently.

## Video masters

- [Google Drive: this week's rendered videos](https://drive.google.com/drive/folders/14vILemGp0xkT_v-ZFHfHTPNakX-mPwaY)
