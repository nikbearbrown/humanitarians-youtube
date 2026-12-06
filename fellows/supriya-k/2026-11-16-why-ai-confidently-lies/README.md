# Week 16: Why AI Confidently Lies

**Date:** 2026-11-16

## Videos
Final masters are on Google Drive (not in git, per repo policy): https://drive.google.com/drive/folders/1hc5iSRgrSYF35AxXHg4GGKxZyQFdrHN7

| File | SHA-256 |
|---|---|
| 2026-11-16-why-ai-confidently-lies.mp4 (16:9) | d06f961d6929fc66b8ec4164a07374fc79855d1d7698a48187f7d48d473fb7c3 |
| 2026-11-16-why-ai-confidently-lies-vertical.mp4 (9:16) | 91a08f1f6723b7142149ed136476eb6a0acc2d67600ea56a753e09a8d09b24fb |

Verify: `shasum -a 256 <file>` and compare to the hash above.

## Contents
beat_sheet.json, scenes.py (Python), py/ (real demo scripts + saved
outputs: asking a local llama3.2 for the arXiv ID and the DOI of the same
paper, looking every ID up in the registry that issues it, scoring the
model's own odds for each chunk of its answers, and asking each question
ten times), PLAN.md, PEDAGOGY.md (signed), FACTCHECK.md,
NARRATION-SCRIPT.md, FRICTIONAL.md.

Why an AI model states false things with total confidence: it writes by
picking a likely next chunk, over and over, with no step that looks a fact
up or checks it. Asked about one famous 2017 paper, llama3.2 gave the
correct arXiv ID and a DOI that doesn't exist, in the same sentence and the
same tone. Inside, the odds differed (91% for the real ID, 4.4% for the
invented DOI), but nothing in the words showed it. Asked ten times, the
real ID came back 6 times; the DOI came back as 9 different DOIs, none of
which exist. Every claim is checked against the original papers, and every
demo actually runs -- verified deterministic and reproducible.

## Built with
brutalist.art (cli-explainer skill, no persona (voice: Kokoro af_bella))
