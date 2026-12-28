# Personal Job-Search Tool – Milestone 1

**Contributor:** Sanjana Alapati  
**Project Manager:** Tanmay Sangam  
**Reporting Period:** December 4–9, 2026  
**Target Role Family:** Business Intelligence Engineer

## Weekly Update

This week I started implementation of my final project, an evidence-based Personal Job-Search Tool designed to help evaluate which job postings are worth acting on.

For Milestone 1, I focused on building a deterministic and reproducible foundation before adding sponsorship analysis, ranking, or application tracking.

## Work Completed

- Selected **Business Intelligence Engineer (BIE)** as the first target role family.
- Defined title variants, seniority scope, and U.S. location preferences.
- Built a local Node.js command-line prototype with no external dependencies.
- Created synthetic job-posting and official-board-check datasets.
- Implemented deterministic deduplication using:
  - board + posting ID
  - canonicalized URL
- Implemented scope classifications:
  - in scope
  - needs review
  - out of scope
- Implemented posting-status classifications:
  - open
  - closed
  - unverifiable
- Preserved status reasons, evidence URLs, source information, and checked-at timestamps.
- Added deterministic tests for dates, scope, deduplication, status rules, and the saved example run.
- Added setup documentation and a reproducible synthetic reference run.
- Created the work on a dedicated feature branch and pushed it for PM review.
- Milestone 1 was reviewed by Tanmay and approved for merge.
- Pull Request #1 was merged into `main`.

## Validation Results

**Automated tests:** 42 passed, 0 failed.

**Synthetic example run:**
- 13 input records
- 11 postings after deduplication
- 7 in scope
- 2 need review
- 2 out of scope
- 1 open
- 4 closed
- 4 unverifiable

The generated example output matched the saved reference output exactly.

## Evidence

**Merged Pull Request #1**  
https://github.com/nikbearbrown/sanjana-alapati/pull/1

**Milestone 1 commit**  
https://github.com/nikbearbrown/sanjana-alapati/commit/50752bc8b5398e54a7d32938dfb17e36d4fb589d

**Repository**  
https://github.com/nikbearbrown/sanjana-alapati

## Brutalist Video Deliverables

This week I also created two Brutalist explainer topics based on the Milestone 1 engineering work:

1. **Why “Unverifiable” Is a Real Result**
2. **Reproducibility Is Part of the Product**

Four video assets were completed and uploaded to Google Drive:

- https://drive.google.com/file/d/1q2_zV8LV5so7IEAycV-mRTv2aL8QBUgu/view?usp=drive_link
- https://drive.google.com/file/d/1G4Wr4V1M-CCpHAiElf5MjTlqDdEaD1NP/view?usp=drive_link
- https://drive.google.com/file/d/1j_VJQEd0l1t7Qhja99gOl712BdxaHHV6/view?usp=drive_link
- https://drive.google.com/file/d/1VxnoUypidRaLzUKuPMPNog1s54Fs8AZI/view?usp=drive_link

## Current Limitations

Milestone 1 does not yet include:

- live employer-board fetching
- sponsorship or filing-history matching
- job ranking
- Apply / Investigate / Skip workflow
- application tracking
- the 20–30 posting validation batch
- dashboard UI

An `open` result means that the recorded evidence indicates that the posting is open for applications. It does not prove employer hiring intent.

Job Liveness PR #93 remains separate and is not integrated into this project.

## PM Review / Presentation

Tanmay reviewed Milestone 1 and approved merging it into `main`.

I prepared a short Milestone 1 presentation and sent it to Tanmay. A live walkthrough/demo is being scheduled.

## Next Steps

- Walk Tanmay through the Milestone 1 implementation and example cases.
- Demonstrate one open, one closed, and one unverifiable posting.
- Gather PM feedback.
- Begin the next milestone after confirming priorities with Tanmay.
