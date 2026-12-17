# Week 2 — Sep 1, 2026 to Sep 5, 2026

**Reporting period:** Sep 1, 2026 – Sep 5, 2026  
**Entry status:** Originally reported Sep 2026; rewritten with more detail on Dec 17, 2026

## Previous week

Onboarded at Humanitarians AI, read the SurveyMind paper, and drafted a proposal around the unvalidated claim in Section 4.5.2.

## Work that was done this week

The Response Pattern Realism Study was pitched to Komal Ganapathy, who approved it and offered a scope-alignment call, and mentioned that another team member's work might overlap, so we used the call to make sure the two efforts wouldn't duplicate each other. Prof. Nina, as faculty advisor, also signed off on the proposal.

Selected the Open Psychometrics Big Five dataset as the real-human baseline. It is large (over 600,000 respondents after cleaning) and uses the standard 50-item IPIP questionnaire, which makes it a good match for the kind of personality data SurveyMind claims to simulate.

Before running any comparison, the decision rule was pre-registered: a Tucker's congruence coefficient of at least 0.90 between real and synthetic factor structures counts as a pass. Fixing this ahead of time means the bar can't be moved after seeing results. The data-cleaning pipeline was also started: handling missing and invalid responses, and reverse-scoring the negatively keyed items.

## Next steps

- Build the core statistical pipeline: congruence coefficient, Jennrich test for comparing correlation matrices, and bootstrap confidence intervals.
- Test the pipeline on cases where the right answer is already known, before trusting it on real data.

