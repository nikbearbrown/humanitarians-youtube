# Frictional Log – Real-Source BIE Validation

**Contributor:** Sanjana Alapati  
**Project:** Personal Job-Search Tool  
**Project Manager:** Tanmay Sangam  
**Reporting Period:** December 10–16, 2026

## What I Tried

This week I moved the Personal Job-Search Tool beyond synthetic examples and tested it against a small set of real Business Intelligence Engineer postings from official employer sources.

I used a 3-posting mini validation set so I could test the workflow while keeping the larger 10-posting dataset separate.

## Friction 1: Incomplete Evidence Was Being Described as a Fetch Failure

One posting was correctly classified as `unverifiable`, but the reason text said:

> “The official page could not be read.”

That did not accurately represent the recorded evidence.

The page had been observed, but several verification fields were missing, including HTTP status, the on-page posting ID, and exact closed wording.

### What Changed

I first added a regression test reproducing the case.

The test confirmed that the classification was already correct but the explanation was not.

I then added a new reason code:

`EVIDENCE_INCOMPLETE`

The revised explanation now distinguishes incomplete verification evidence from a real fetch failure.

The posting remained `unverifiable`.

I also added a separate guard test so actual fetch errors such as timeouts still use `CHECK_FAILED`.

## Friction 2: The Full Validation Dataset Was Too Large for a Small Weekly Test

The original validation structure contained 10 posting shells.

Because several records were still empty, the loader could not run only the completed records from the same files.

### What Changed

I created a separate mini validation dataset containing only three postings.

This allowed the existing CLI and comparison workflow to run without changing Milestone 1 code or fabricating data for the unfinished records.

## Friction 3: Legal Entity Did Not Fit Cleanly at Employer Level

During real evidence collection, different Amazon postings showed different legal entities.

One posting showed Amazon.com Services LLC while another showed Amazon Advertising LLC.

The current schema stores legal entity at the shared employer-board level.

### What Changed

I did not force one entity across every Amazon posting.

I kept the verified entity evidence at the posting level and documented the schema limitation for future work.

## Validation Result

Human labels were committed before the validation run.

Final comparison:

- 3 postings evaluated
- 3/3 human labels matched
- 0 false positives
- 0 false negatives
- 2 open
- 1 unverifiable
- 51 tests passed
- 0 tests failed

The same validation run reproduced the committed result files consistently.

## Key Lesson

Real data exposed issues that were not visible in the synthetic example.

The main issue was not the classification itself, but the explanation attached to it.

This reinforced that an explainable decision-support tool needs accurate reason text as well as accurate status labels.

## Next Step

Review the mini validation with the project manager, keep the validation branch separate from `main` until reviewed, and expand the real-source dataset after feedback.
