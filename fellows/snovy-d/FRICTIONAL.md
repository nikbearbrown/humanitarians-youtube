# FRICTIONAL: Medhavy figure and table fact-check

2026-11-29 (covers 2026-11-05 – 2026-11-29)

Drafted with Claude from our chat history, then checked and edited by me.

**What I was working on:** Fact-checking the Medhavy cancer biology textbook:
- Chapter 2's 11 figures, using the five-step method: consistency, a blind image description, a caption comparison, a source check against NCI, NCBI and PubMed reviews, and a chapter report.
- Chapter 1's 2 tables.
- Rebuilding the review workbooks after my project lead's feedback.

**What I tried, and what I expected:**
- I expected to start from the repo links, that the figures were AI-generated, and that the tables could reuse the figure method unchanged.

**Where it resisted, and what I did next:**
- GitHub blocks automated access, and the HTTPS clone failed (password authentication is no longer supported). I cloned with GitHub Desktop and uploaded the files myself: images first, `.mdx` files after, so the image descriptions stayed blind.
- PubMed returned a CAPTCHA, so some reviews were read from PMC copies and abstracts.
- 6 of the 11 images turned out to be NCI artwork, not AI-generated.
- Tables have no image, so each table was compared with its surrounding text, and every cell was treated as one claim (23 claims).
- My double-check request found 10 mistakes in the first table pass (unsupported passages, a claim wrongly marked "Not found", unverified source labels). All were fixed.
- Feedback: the workbook took four jumps across three sheets to understand one figure. It was rebuilt as one row per figure; Excel's 409-point row limit meant widening columns.

**What Claude contributed, what I accepted/changed/rejected:**
- Claude wrote the descriptions, ran the source checks, drafted the verdicts, and generated the reports, JSON and workbooks.
- I accepted the figure verdicts (2 figures with Level 1 errors), the table adaptation, all 10 corrections, and the one-row layout. [Confirm or change: "I did not independently re-check every source."]
- I rejected a longer email draft in favor of a short one, and told Claude not to assume anything I had not confirmed.

**What I understand now, and what I still don't:**
- Describing the image before reading the caption is what catches caption–image conflicts.
- A first pass can cite passages that don't support the claim, so verify the verifier.
- The JSON is the record; the workbook is a generated view.
- Still open: whether NCI images need the full check, whether editorial-only figures should pass, and whether the table method applies to every chapter.

**Evidence:**
- [Chapter 2 figures](2026-11-05-ch2-figure-factcheck/)
- [Chapter 1 tables](2026-11-10-ch1-table-factcheck/)
- [Workbook redesign](2026-11-29-review-workbook-layout/)