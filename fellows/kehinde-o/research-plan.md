# Research Plan

**Fellow:** Kehinde Obidele
**Project:** Medhavy Cancer Textbook Fact-Checking
**Group:** Brutalist team
**Last updated:** 2026-12-06

## Research Question

How reliably does AI-generated medical education content reproduce verifiable biomedical facts, and what systematic process can catch and correct the errors before publication?

## Methodology

Every flagged claim in the Medhavy cancer textbook is verified through a structured review process:

1. Read the flagged sentence and its AI-assigned verdict (TRUE, FALSE, or FLAGGED).
2. Locate the cited source using PubMed, PMC, FDA databases, or other authoritative references.
3. Confirm whether the citation is real, the authors are correct, and the claim is supported.
4. Where a passage reads like someone else's writing (a first-person "we", a meeting's or a paper's phrasing), search for the source it was copied from, and record that source, its date and the number of words copied verbatim. A copied fact can be correct where it came from and out of date in the book.
5. Record a Reviewer Decision (Approved, Needs Revision, or Rejected), Reviewer Comments with source URLs, and a Suggested Phrase with corrected text.
6. Build an Evidence Document (Word format) with the full source chain for every claim checked.
7. Run a final pass over my own corrections before applying them: each one replaces only the flagged text, and carries nothing that should not be printed.
8. Make the text corrections in exact .mdx format on the `text-edits` branch of the medhavi-cancer repository, one commit per chapter, and open a pull request into `development`.
9. Color the edited rows orange in the workbook once the pull request is open, so the corrections that are in the repository are distinguishable from the ones that are not.

## Verification Sources

| Source | What it covers | URL |
|---|---|---|
| PubMed / PMC | Clinical and biological claims | pubmed.ncbi.nlm.nih.gov |
| FDA Orange Book | Small-molecule drug approvals | accessdata.fda.gov/scripts/cder/ob/ |
| FDA Purple Book | Biologic drug approvals | purplebooksearch.fda.gov |
| NCI SEER | Cancer epidemiological data | seer.cancer.gov |
| CDC | Public health statistics | cdc.gov |
| WHO | International health data | who.int |
| IARC Monographs | Carcinogen classifications (Group 1 and others) | monographs.iarc.who.int |
| IARC CI5 | Registry-based cancer incidence by country | ci5.iarc.who.int |
| National Academies Press | Institute of Medicine reports, when the book copies from them | nap.nationalacademies.org |
| eCFR | 21 CFR Part 312: investigational new drugs and expanded access | ecfr.gov |
| American Cancer Society | Cancer Atlas and global statistics | cancer.org, canceratlas.cancer.org |
| Nobel Prize | Prize citations and laureates | nobelprize.org |

## Scope

The Medhavy cancer textbook contains 38 chapters plus 4 appendices. Each chapter has an Excel workbook with flagged claims across multiple tabs (main chapter, AI-Only, Editorial). The goal is to review every chapter systematically and submit corrections for publication.
