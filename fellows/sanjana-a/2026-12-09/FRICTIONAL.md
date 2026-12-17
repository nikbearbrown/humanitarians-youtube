# Frictional Log – Personal Job-Search Tool Milestone 1

**Contributor:** Sanjana Alapati  
**Project Manager:** Tanmay Sangam  
**Reporting Period:** December 4–9, 2026

## What I Tried

This week I built the first milestone of the Personal Job-Search Tool for Business Intelligence Engineer roles.

The initial goal was to build a small, deterministic workflow for:

- scope filtering
- deduplication
- posting-status classification
- evidence preservation
- reproducible testing

I intentionally kept sponsorship analysis, ranking, and application tracking outside Milestone 1.

## Friction 1: Development Started From a ZIP Copy

I initially developed the prototype inside a downloaded ZIP copy of the GitHub repository.

The code worked locally, but the ZIP did not contain Git history, which meant the work could not be properly committed and linked as project evidence.

### What I Changed

I cloned the repository properly, created the `milestone-1-bie-prototype` branch, moved the verified implementation into the cloned repository, reran the tests, and pushed the branch for review.

Milestone 1 was later approved by Tanmay and merged into `main`.

## Friction 2: Windows Line Endings and Deterministic Output

The Windows Git configuration could convert reference files from LF to CRLF.

Because one test compares generated output against a saved reference byte-for-byte, different line endings could cause a false test failure even when the logical content was identical.

### What I Changed

I added `.gitattributes` so the relevant text/reference files remain LF-based across environments.

After moving the project into the cloned repository:

- 42 tests passed
- 0 tests failed
- the example run matched the saved reference exactly

## Friction 3: Concurrent Video Rendering

While producing this week’s Brutalist video deliverables, two render processes accidentally wrote to the same output folder at the same time.

Two landscape beat files existed and had plausible file sizes, but full decode validation showed that they were corrupt.

### What I Changed

I identified the two affected beats, preserved the clean outputs, and re-rendered only the corrupted beats using a single render process.

After the fix, the landscape review cut decoded cleanly with no errors.

This reinforced that the existence of an output file is not enough evidence that the artifact is valid. Full validation is still necessary.

## Additional Small Fix

During Milestone 1 output review, I found a formatting issue where generated reasons could contain awkward punctuation such as `".;"`.

I corrected the reason-joining behavior and reran the complete test suite.

All 42 tests continued to pass.

## Key Lesson

This week reinforced the importance of reproducibility and evidence.

A tool is not reliable simply because it produces output. Version control, deterministic tests, environment consistency, artifact validation, and explicit treatment of uncertainty are all part of building something another person can review and reproduce.

The same principle applies to job-posting evidence: a blocked, stale, or missing observation should remain **unverifiable** rather than being converted into a false closed result.

## Next Step

Demo Milestone 1 to Tanmay, collect feedback, and use that feedback to determine the next implementation milestone.
