# Testing whether answers change

2026-12-08 to 2026-12-14

## Summary

Designed and ran the first answer-change test: do a model's answers change when a retracted paper is removed from what it reads?

## What was done

- Designed the test. It uses the 81 questions that have a retracted paper in the top 10 results. A model answers each one with the papers as retrieved, with the retracted paper removed, and with a random non-retracted paper removed as a control. The same question is also asked twice with the papers as retrieved, to check the model gives steady answers.
- Set up a free local model (Llama 3.1 8B) and measured it: it reads about 169 tokens a second. The server's default context of 4,096 tokens would have cut the prompts off, so I set it to 8,192 and made the script stop if any prompt reaches 8,000 tokens.
- Wrote the test script. It asserts the 81 questions, reproduces each question's main-run top 10, drops the same number of papers in the control as in the retracted condition, and caches every response. A dry run and a three-question trial checked the prompts (up to 5,145 tokens), the parsing and the timing (about 24 seconds per call).
- Ran all 81 questions (about 2 hours 21 minutes). 75 had readable answers in every condition. The answer changed for 6 of 75 (8.0%) with the retracted paper removed and 9 of 75 (12.0%) with a random paper removed. The difference is -4.0 points, with a 95% interval of -10.7 to +2.7. Asked the same question twice, the model gave the same answer 77 times out of 77.

## Evidence

- [Answer-change results](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/results/answer_change.txt)
- [Script: answer-change test](https://github.com/Nenyax-AI/team-work/blob/main/projects/data-and-knowledge/retraction-exposure-medical-rag/src/answer_change.py)

## Not done, and limits

This is a pilot: 81 questions (55 from one question set), one small model, and six questions with an answer that could not be read, which are left out. Only about 5% of the benchmark's gold evidence is in the sample, so the model may be answering from what it already knows and ignoring the papers. A check with no papers at all has not been run.

## Records

- [Frictional log](FRICTIONAL.md)
- [Hours](../weekly-hours/2026-12-08-weekly-hours.md)
- [Weekly presentation](../2026-12-14-weekly-presentation/README.md)
