# Weekly Fellows Report – Personal Job-Search Tool

**Contributor:** Sanjana Alapati  
**Project:** Personal Job-Search Tool  
**Project Manager:** Tanmay Sangam  
**Reporting Period:** December 10–16, 2026  
**Target Role Family:** Business Intelligence Engineer

## What I Worked On

This week I extended Milestone 1 from synthetic-only testing to a small real-source validation workflow using official Amazon Jobs postings.

I created a separate 3-posting mini validation set so I could test the existing workflow without having to complete the larger 10-posting dataset first.

The mini validation included:

1. Business Intelligence Engineer, Listing Analytics – Amazon – Job ID 10627467
2. Business Intelligence Engineer, Amazon Fuse – Amazon – Job ID 10611886
3. Business Intelligence Engineer, Advertising Finance – Amazon – Job ID 10593878

## Validation Workflow

Before running the tool, I:

- created independent mini input files
- collected evidence from official Amazon Jobs pages
- preserved unknown values instead of inferring them
- created human labels before running the comparison
- committed the human labels before any validation run

Final human labels:

- Job ID 10627467: **Unverifiable**
- Job ID 10611886: **Open**
- Job ID 10593878: **Open**

## Initial Validation Result

The tool matched the human labels for all three postings:

- 3/3 matches
- 0 false positives
- 0 false negatives
- 1 unverifiable
- 2 open

## Material Error Found

The first validation run revealed an explanation issue.

For the unverifiable Listing Analytics posting, the tool correctly returned `unverifiable`, but the reason text said:

> “The official page could not be read.”

That was misleading because the page had been observed, but the verification evidence was incomplete.

## Fix

I added a regression test reproducing this case and introduced a new reason:

`EVIDENCE_INCOMPLETE`

The revised explanation now states that verification evidence was incomplete instead of incorrectly claiming that the page could not be read.

The underlying classification remained `unverifiable`.

I also added a guard test confirming that true fetch failures such as timeouts continue to use `CHECK_FAILED`.

## Validation After Fix

After the change:

- all three posting statuses remained unchanged
- comparison still matched 3/3
- 51 tests passed
- 0 tests failed
- Milestone 1 reference output remained unchanged
- rerunning the mini validation produced the same saved outputs

## Additional Finding

The real postings also confirmed a schema limitation discovered during data entry.

Different Amazon postings can use different legal entities. For example, one posting showed Amazon.com Services LLC while another showed Amazon Advertising LLC.

The current employer-level `legal_entity` field is therefore potentially too broad for posting-level evidence.

I documented this limitation rather than changing the schema during this validation milestone.

## Evidence

**Validation branch:**  
https://github.com/nikbearbrown/sanjana-alapati/tree/validation-real-bie-2026-12

**Validation fix commit:**  
https://github.com/nikbearbrown/sanjana-alapati/commit/10f8d25a1db3a110f71878373d95b3aeda155160

**Mini validation results:**  
`validation/real-bie-2026-12/mini/results/`

**Validation notes:**  
`validation/real-bie-2026-12/validation-notes.md`

## Current Status

The real-source mini validation is complete on the validation branch.

The branch has not been merged into `main`.

The larger 10-posting validation dataset remains available for future expansion.

## Next Step

Next I plan to review the mini validation with the project manager, incorporate feedback, and then expand the real-source validation set before moving into additional ranking or sponsorship-evidence functionality.
