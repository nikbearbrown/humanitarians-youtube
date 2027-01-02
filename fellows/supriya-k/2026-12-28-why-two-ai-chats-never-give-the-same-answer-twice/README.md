# Week 21: Why Two AI Chats Never Give the Same Answer Twice

**Date:** 2026-12-28

## Videos
Final masters are on Google Drive (not in git, per repo policy): https://drive.google.com/drive/folders/1hc5iSRgrSYF35AxXHg4GGKxZyQFdrHN7

| File | SHA-256 |
|---|---|
| 2026-12-28-why-two-ai-chats-never-give-the-same-answer-twice.mp4 (16:9) | ac5b6070f4fad13fd73141ff63e34396116d64558ea11e6990a026df029979c0 |
| 2026-12-28-why-two-ai-chats-never-give-the-same-answer-twice-vertical.mp4 (9:16) | ef8cb23283319b5d67aae6beef44bcde61ceefbf8ce152ad7601539ebf524931 |

Verify: `shasum -a 256 <file>` and compare to the hash above.

## Contents
beat_sheet.json, scenes.py (Python), py/ (real demo scripts + saved
outputs: three questions asked ten times each to a local llama3.2 at
Ollama's default settings and again at temperature 0, the model's own
top-three odds for every next word, a 300-run tally of the first word
at each setting, and the hot-dog odds reshaped at six temperatures),
PLAN.md, PEDAGOGY.md (signed), FACTCHECK.md, NARRATION-SCRIPT.md,
FRICTIONAL.md.

Why two AI chats never give the same answer twice: the model doesn't
pick one answer, it scores every possible next word and then rolls
weighted dice. Asked "Describe the ocean in one sentence." ten times at
Ollama's default settings, llama3.2 wrote ten different sentences; at
temperature 0 it wrote the same one ten times. Peeking at its odds
shows why: after "The ocean", " is" scored 48.9% and "," 45.6% -- a
near coin-flip, so the dice decide. Asked "What is the capital of
Australia?", " Canberra" scored 100.0% and every one of ten default runs
agreed: the dice only matter where the model is unsure. Asked "Is a
hot dog a sandwich?", the model's raw odds were No 82.6% / Yes 17.4%;
temperature reshapes those odds before the roll (0.8 gives 87.5 / 12.5,
computed), and 300 real runs at the default answered Yes 35 times
(11.7%) and at temperature 0 said No all 300 times. Honest caveat:
hosted chatbots can still drift at temperature 0 because of how their
servers juggle many requests. Every claim is checked against its source
(Ollama's docs, Jurafsky & Martin's textbook, Holtzman et al. on
nucleus sampling, Thinking Machines on nondeterminism), and every demo
actually runs -- the temperature-0 outputs were byte-identical on rerun.

## Built with
brutalist.art (cli-explainer skill, no persona (voice: Kokoro af_bella))
