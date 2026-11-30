# Fellowship renewal report: Snovy Sunil Dbritto, Medhavy

## At a glance

- **What I accomplished:**
  - Fact-checked all 11 Chapter 2 figures and both Chapter 1 tables against approved sources (NCI, NCBI, PubMed reviews).
  - Rebuilt three review workbooks to the project lead's requested layout.
- **Are my weekly hours documented?** Partly. About 20 hours per week (my estimate). Hours were not recorded weekly at the time; see Outstanding issues.
- **Video:** my first Brutalist project-update video (16:9 and 9:16, 4K) is in its review render; it goes to Drive and a pull request once reviewed.
- **Where is the evidence?** Each result below links to its own dated folder, which contains the report, review workbook, data file and Frictional log.

## Request

| | |
|---|---|
| Name | Snovy Sunil Dbritto |
| Project | Medhavy (Cancer Biology and Oncology textbook) |
| Role | Data Analyst: fact-checking Medhavy chapters for factual accuracy |
| Project Manager | Jash Shah |
| Project lead | Evin |
| Current agreement | 10/23/2026 – 11/30/2026 |
| Reporting period | 10/23/2026 – 11/30/2026 |
| Requested renewal | 12/01/2026 – 02/28/2027 |

This request is later than the 7-day guideline; I apologize for the delay.

## How the work was done

I used Claude (Anthropic's AI assistant) throughout this work. Claude drafted the image descriptions, searched the approved sources, and generated the reports and workbooks.

My part was:
- setting up the repository and working folders
- extracting and supplying the chapter files, with images before captions so the image descriptions stayed blind
- directing each step
- relaying and applying the project lead's feedback
- requesting a full second verification pass

My [Frictional log](FRICTIONAL.md) records what I accepted, changed or rejected.

## Completed results

### 1. Chapter 2 figure fact-check

All 11 Chapter 2 figures were checked with the project's five-step method:
- internal consistency
- a blind image description written before reading captions
- a claim-by-claim caption comparison
- a fact-check against NCI, NCBI Gene, NCBI Bookshelf and PubMed reviews
- a chapter report

Results:
- 1 figure passed and 10 were sent to review.
- 2 figures have factual errors (Level 1): wrong lymph-node categories in the TNM staging figure, and "oncogene" used where "proto-oncogene" is meant.
- 30 issues and 50 sourced claims are recorded.
- 6 of the 11 images turned out to be NCI artwork, not AI-generated.

**My contribution:**
- Cloned the textbook repository and kept all work in a separate folder, so the live site was never touched.
- Extracted the 11 images and the six chapter files.
- Uploaded the images before the chapter text, to keep the descriptions blind.

**Evidence:** [folder](2026-11-05-ch2-figure-factcheck/) · [report](2026-11-05-ch2-figure-factcheck/Chapter_2_figures_report.md) · [review workbook](2026-11-05-ch2-figure-factcheck/Chapter_2_figures_review.xlsx) · [Frictional log](FRICTIONAL.md)

### 2. Chapter 1 table fact-check

The figure method was adapted to tables after verbal direction from the project lead. Because a table has no image, each table was compared with its surrounding text in place of the blind-description step, and every table cell was treated as one claim.

Results:
- 2 tables checked; all 23 cell claims supported by approved sources.
- 5 issues recorded, including a body-text sentence that contradicts Table 1.7.1.
- A second verification pass, which I requested, found and corrected 10 errors in the first pass.

**My contribution:**
- Followed the project lead's instruction to check the tables the same way, accepted the adapted method (table vs. surrounding text), and asked him to confirm it.
- Supplied the nine Chapter 1 files.
- Requested the full second verification pass before submitting.

**Evidence:** [folder](2026-11-10-ch1-table-factcheck/) · [report](2026-11-10-ch1-table-factcheck/Chapter_1_tables_report.md) · [review workbook](2026-11-10-ch1-table-factcheck/Chapter_1_tables_review.xlsx) · [Frictional log](FRICTIONAL.md)

### 3. Review workbook redesign (based on project-lead feedback)

The project lead reported that understanding one figure took four jumps across three sheets. The Figures, Issues and Claims sheets were merged into one sheet with one row per figure, with numbered issues and claims in each row. The new layout was applied to the Chapter 1 figures, Chapter 2 figures and Chapter 1 tables workbooks, and checked to make sure no issue or claim was lost (Chapter 1 still totals 50 issues).

**My contribution:**
- Received and interpreted the feedback.
- Had all three workbooks rebuilt to the requested layout.
- Checked the rebuilt files and organized the final versions.

**Evidence:** [folder](2026-11-29-review-workbook-layout/) · [Chapter 1 figures workbook](2026-11-29-review-workbook-layout/Chapter_1_figures_review.xlsx) · [Chapter 2 figures workbook](2026-11-05-ch2-figure-factcheck/Chapter_2_figures_review.xlsx) · [Chapter 1 tables workbook](2026-11-10-ch1-table-factcheck/Chapter_1_tables_review.xlsx) · [Frictional log](FRICTIONAL.md)


## Weekly hours and evidence

| Week | Actual hours | Work done | Videos (STEM/AI · progress) | Log and work evidence |
|---|---|---|---|---|
| 10/23 – 10/29 | ~20 | Onboarding: learned my role's requirements; handoff from the previous fellow (Novia D.) to receive the project specification | none | (no artifact) |
| 10/30 – 11/05 | ~20 | Setup (repository, working folder); Chapter 2 figures started 11/05 | none | [Chapter 2 folder](2026-11-05-ch2-figure-factcheck/) |
| 11/06 – 11/12 | ~20 | Chapter 2 figures completed; Chapter 1 tables started 11/10 | none | [Chapter 2 folder](2026-11-05-ch2-figure-factcheck/) · [Chapter 1 tables folder](2026-11-10-ch1-table-factcheck/) |
| 11/13 – 11/19 | ~20 | Chapter 2 figure fact-check (continued); project-lead workbook feedback received (week before Thanksgiving) | none | [Chapter 2 folder](2026-11-05-ch2-figure-factcheck/) |
| 11/20 – 11/26 | ~20 | Chapter 1 table fact-check (continued) (Thanksgiving week) | none | [Chapter 1 tables folder](2026-11-10-ch1-table-factcheck/) |
| 11/27 – 11/30 | ~20 | Workbook redesign after project-lead feedback (11/29); Brutalist set-up and first project-update video (11/29, in review); renewal | [Drive link when uploaded] · none yet | [Frictional log](FRICTIONAL.md) · [Workbook folder](2026-11-29-review-workbook-layout/) |

Weeks below 20 hours or with missing records: hours were not recorded at the time for any week; the figures above are my own estimates. No week is known to be below 20 hours.

## Degree relevance and supervision

I am a Master's in Analytics student. This work applies core analytics practice: validating data against authoritative sources, keeping a structured record (the JSON) separate from the views generated from it (the review workbooks), designing a review layout around how a reviewer actually reads the data, and documenting methods so results can be reproduced.

Supervised by Jash Shah (Project Manager), with project direction from Evin (project lead). Evin's feedback on the review workbooks arrived the week before Thanksgiving and was applied on 11/29/2026.

## Authorization

Post-completion OPT (category C03B). EAD 10/09/2026 – 06/06/2027. Current agreement 10/23/2026 – 11/30/2026. Identity and EAD documents were sent privately to HR, not included here.

## Next period: proposed plan (to confirm with the project lead)

Remaining scope: figures and tables in Chapters 3–38 and Appendices A–D, about three chapters per week.

| Deliverable | Target date |
|---|---|
| Apply any further feedback on the Chapter 1–2 workbooks | 12/07/2026 |
| Chapters 3–12: figures and tables, same method and layout | 12/31/2026 |
| Chapters 13–25 | 01/31/2027 |
| Chapters 26–38 and Appendices A–D | 02/28/2027 |

## Outstanding issues

- **Late weekly reports:** I missed the weekly report deadlines for this period. My agreement requires documented updates, including hours, at least every two weeks (Sections 5(e) and 6), and I did not meet that. Going forward I will commit a dated update with hours to my fellows folder every week. My Frictional log ([FRICTIONAL.md](FRICTIONAL.md)) was written on 11/29/2026, after the work, and is labeled as retrospective. No Brutalist videos were made before 11/29; the first is in progress.
- **Videos:** my first Brutalist video (project update) is in its review render. During the render my Mac froze; Claude Code traced it to the render script producing 8K output for 4K scenes, fixed it locally (uncommitted), and the render resumed. I will report this to my PM. The STEM/AI video is not made yet; planned for this week.
- **Open method questions for the project lead:**
  - whether NCI (non-AI) images need the full check
  - whether editorial-only figures should pass with a note
  - whether body-text problems noticed during the figure check should be reported
