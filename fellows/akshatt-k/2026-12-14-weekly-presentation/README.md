# Weekly presentation — 2026-12-14

**Project:** Retraction Exposure in Medical RAG  
**Fellow:** Akshatt K. ([@Akshattkain](https://github.com/Akshattkain))  
**Reporting period:** 8 – 14 Dec 2026

- **Deck:** [slides.html](slides.html) (arrow keys, space or click to move; prints one slide per page)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Work report and hours:** [2026-12-08-answer-change-test](../2026-12-08-answer-change-test/README.md), [weekly hours](../weekly-hours/2026-12-08-weekly-hours.md)

## Week of 8 – 14 Dec

- **First answer-change test.** Do a model's answers change when a retracted paper is removed from what it reads?
  - **Design.** The 81 questions with a retracted paper in the top 10 results. Each is answered with the papers as retrieved, with the retracted paper removed, and with one random non-retracted paper removed as a control. The papers-as-retrieved run is repeated once to check the model gives steady answers.
  - **Model.** Llama 3.1 8B, run locally, at temperature 0 with a fixed seed.
  - **Result.** The answer changed for 6 of 75 questions (8.0%) with the retracted paper removed and 9 of 75 (12.0%) with a random paper removed. The difference is −4.0 points, with a 95% interval of −10.7 to +2.7. The interval includes zero, so there is no sign that the retracted paper matters more than any other paper.
  - **Steadiness.** Base and repeat agreed on 77 of 77 questions.
  - **Limits.** 55 of the 81 questions are MedMCQA, and six questions had an answer that could not be read and are left out. Only about 5% of the benchmark's gold evidence papers are in the sample, so the model may be answering from what it already knows and ignoring the papers.
  - Evidence: [results/answer_change.txt](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/answer_change.txt), [src/answer_change.py](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/answer_change.py)

## Open items

- The no-papers check has not been run. It would show whether the model reads the retrieved papers at all.
- The result comes from one small model and 81 questions.
- A larger share of PubMed, a stronger model and an embedding-based search are still to do.