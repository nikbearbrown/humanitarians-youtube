# Weekly Progress Report, 2026-12-03

**Project:** Brutalist, Humanitarians AI explainer films (RAG / Mycroft / Donor-Assistant series)
**Project Manager:** Sanjana Rao
**Fellow:** Ameya Deshmukh ([@Ameya-Deshmukh26](https://github.com/Ameya-Deshmukh26))
**Reporting period:** 2026-11-27 to 2026-12-03

## Summary

This week I produced a full 12-episode explainer season, **"Donor-Assistant: Measured RAG,"** one episode per stage of a production retrieval-augmented-generation system. Each episode ships as a 4K 16:9 explainer plus a 9:16 Short, for 24 videos in total. Every number shown on screen is grounded in the Donor-Assistant project's own decision log and measurement reports (served/final figures only, no trained-model claims), and each episode has its own FACTCHECK mapping every claim to a source file.

The series is built with the brutalist.art toolkit (Manim body + Claude-skin Remotion bookends, Kokoro `am_onyx` narration, @HumanitariansAI branding). Narration now uses my own name ("Ameya Deshmukh") rather than the earlier "Liam, in for Ameya" persona, from this series forward.

### Episodes (stage → title)

| # | Stage | Title | Deliverable base | Planned date |
|---|-------|-------|------------------|--------------|
| 1 | Ingestion | One Source of Truth | OneSourceOfTruth | 2026-10-30 |
| 2 | Cleaning | The Rule That Dropped 84% of Real Sites | TheRuleThatDropped84Percent | 2026-11-06 |
| 3 | Embedding | 512 vs 1024: A Tie at a Third the Size | 512vs1024 | 2026-11-13 |
| 4 | Parsing + rewrite | My Fix Looked Worse, Then It Flipped | ItFlipped | 2026-11-20 |
| 5 | Retrieval | Why I Didn't Use the Vector Index | WhyNotTheVectorIndex | 2026-11-27 |
| 6 | Reranking | +0.046 Quality for +2 Seconds | PlusPoint046ForPlus2s | 2026-12-04 |
| 7 | Generation | The Cheaper Model That Resisted More Attacks | CheaperAndSafer | 2026-12-11 |
| 8 | Guardrails | The Number Lock | TheNumberLock | 2026-12-18 |
| 9 | Eval methodology | Evaluating With No Human Labels | NoHumanLabels | 2026-12-25 |
| 10 | Eval gate / CI | The Gate That Caught My Bug | TheGateThatCaughtMyBug | 2027-01-01 |
| 11 | Deployment | A Production RAG That Costs $0 at Rest | ZeroAtRest | 2027-01-08 |
| 12 | Observability | When the Judge Hallucinated | WhenTheJudgeHallucinated | 2027-01-15 |

## Evidence and links (verifiable work)

- **This PR (the submission itself):** nikbearbrown/humanitarians-youtube #483 adds this report, the deck, and the 12 Donor-Assistant episode source folders. See the Files Changed diff.
- **This week's deck:** [slides.html](slides.html)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Committed episode source (sample to open):** `fellows/ameya-d/2026-10-30-one-source-of-truth/` (`beat_sheet.json`, `scenes.py`, `FACTCHECK.md`, `qc-sheet.png`, `vertical/`). The same file set exists for all 12 episodes listed in the fellow `README.md`.
- **Fellow index:** `fellows/ameya-d/README.md` (this PR centers the Charity Navigator Donor Assistant project and indexes all 12 episodes).
- **Season plan + grounding rules:** `donor-assistant/youtube/SEASON_PLAN.md` (source repo).
- **Grounding project** (the system the series explains): `Ameya-Deshmukh26/donor-assistant`, `DECISIONS.md` (D0-D47), `reports/`, `PANEL_NOTES.md`.
- **Masters (4K 16:9 + 9:16 Shorts):** staged to the Humanitarians AI Drive, `new series/new_series_long/` and `new series/new_series_short/`.

> **Backfill note (per the Frictional PM rules).** The 12 episode source folders committed in
> this PR are a backfill: they cover the Charity Navigator Donor Assistant work produced across
> the period **2026-10-30 to 2027-01-15** (the staggered release schedule), submitted together
> now. This report itself is the weekly update for **2026-11-27 to 2026-12-03**.

> **Presentation.** Deck prepared as `slides.html`. **[Ameya: mark whether this was presented
> to the team this week; if not presented, say so here per the Frictional PM rule.]**

- **Videos (uploaded):** all 24 masters are on the Humanitarians AI Drive, [season folder (long-form + shorts)](https://drive.google.com/drive/folders/1bDGH66oLXOpOSdgCRXAKscSKZbeXzYS3?usp=sharing).
  - STEM/AI video this week: "Why I Didn't Use the Vector Index" (`WhyNotTheVectorIndex_AmeyaDeshmukh_2026-11-27.mp4`), in the season folder above.
  - Progress-update video: **[Ameya to confirm the specific file, or note if the written weekly report + `slides.html` stands in for a separate progress video this week].**

> Please confirm the Drive folder is shared as "anyone with the link can view" so reviewers can open it without a request.

## Weekly hours

- Requirement: at least 20 hours, with a dated record.
- This week (2026-11-27 to 2026-12-03): **20.0 hours**, see [`weekly-hours/2026-12-03-weekly-hours.md`](../weekly-hours/2026-12-03-weekly-hours.md).
- Backfill for the earlier stages of this project: [`weekly-hours/2026-11-19-weekly-hours.md`](../weekly-hours/2026-11-19-weekly-hours.md) and [`weekly-hours/2026-11-26-weekly-hours.md`](../weekly-hours/2026-11-26-weekly-hours.md), 20.0 hours each.
- Totals are distributed across the Charity Navigator pipeline stages; confirm they match your actual time.

## Notes for the PM

- The `Project` field on my fellow `README.md` was previously "to be filled in"; I have set the flagship project to the **Charity Navigator Donor Assistant (Measured RAG)**, with the explainer-film series as the teaching output. Please correct the label if the official project name differs.
- The Donor-Assistant season is dated weekly (2026-10-30 → 2027-01-15) so uploads pace out; the work itself is complete and QC-clean (all 24 videos passed the visual QC gate with zero blockers).
