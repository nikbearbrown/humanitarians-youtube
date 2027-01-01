# Frictional log: Jobs MCP, Week 1

## 2026-12-22, Assignment 1 legal names

**What I tried and expected.** I checked the legal name on 10 company records against the cited filings and pages. I expected most names to match the source already on the record.

**Where it resisted.** A few names did not settle on the first pass. A website name is not always the legal name, and two records needed a closer look at the filing behind the citation.

**What I did next.** I reopened the Form D filings and the cited pages. The first pass ended at 7 accept, 3 needs evidence, and 0 conflict.

**What others contributed, and what I accepted or changed.** This entry is about the audit itself. The later review is in the December 25 entry.

**What is still open.** The three needs-evidence names still needed better evidence. That follow-up became the 27 evidence lines.

## 2026-12-25, Evidence lines and review

**What I tried and expected.** I drafted 27 evidence lines for the same 10 companies, and I expected the review to accept the lines that had a filing behind them.

**Where it resisted.** Some lines depended on Delaware or FDA evidence that was not in the first audit. Nanopath still had no public registration or filing for the exact legal entity name.

**What I did next.** I kept Nanopath as needs evidence instead of forcing an accept.

**What others contributed, and what I accepted or changed.** Rohan D. reviewed the 27 lines on December 25. After the added Delaware and FDA evidence, the review accepted 9 of 10 companies. I kept that result, including Nanopath as needs evidence.

**What is still open.** The 27 evidence lines reviewed by Rohan D. are in [Issue #39](https://github.com/nikbearbrown/jobs-mcp-dataset/issues/39).

## 2026-12-25, GLEIF pilot

**What I tried and expected.** I matched 100 organizations to the GLEIF Golden Copy and expected a clean match wherever the legal name was exact.

**Where it resisted.** An exact name was not enough. Some names matched more than one record, some matched only in part, and some incorporation states disagreed with the SEC record.

**What I did next.** I required an exact legal name plus a jurisdiction or address check. The pilot ended at 49 matched, 22 ambiguous, and 29 not found. I drafted LEI proposals only for the clear matches, and only as additions to the identifiers already on the record.

**What others contributed, and what I accepted or changed.** No outside review of the 22 ambiguous matches is recorded yet.

**What is still open.** The 22 ambiguous matches, the draft `sources.json` entry, and whether GLEIF parent relationships belong in the dataset. The pilot stayed on my machine. Nothing was run on Explorer.

## 2026-12-25, Co-op and internship research

**What I tried and expected.** I looked for public co-op and internship evidence on employer pages, and I expected a program page and a current vacancy to be the same thing.

**Where it resisted.** They are not the same. A program can exist when no vacancy is open, and two older posting links were unavailable when I opened them.

**What I did next.** I kept program evidence, recruiting routes, and dated vacancy observations separate. Unknown stayed unknown.

**What others contributed, and what I accepted or changed.** The package is still a draft for team review. I did not submit it.

**What is still open.** Schema approval before any student-opportunity proposal is submitted.

## Week 1, Issue #39

**What I tried and expected.** For Week 1, I wanted the 27 evidence lines available as one issue on the Jobs MCP dataset repository.

**Where it resisted.** Two lines refer to GLEIF, which is not yet registered in `dataset/sources.json`. Three lines are stale-value removals, and the current schema has no dedicated removal kind.

**What I did next.** The 27 evidence lines reviewed by Rohan D. are in [Issue #39](https://github.com/nikbearbrown/jobs-mcp-dataset/issues/39). I added Rohan D.'s review notes as a comment. I did not open a pull request and I did not commit to the repository.

**What others contributed, and what I accepted or changed.** The comment records Rohan D.'s December 25 review: 9 of 10 companies accepted, and Nanopath still needs evidence.

**What is still open.** Maintainer review of the issue, and registration of the GLEIF source if those lines are kept.
