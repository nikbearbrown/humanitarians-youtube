# Week 17: The 99% Accuracy Trap

**Date:** 2026-11-23

## Videos
Final masters are on Google Drive (not in git, per repo policy): https://drive.google.com/drive/folders/1hc5iSRgrSYF35AxXHg4GGKxZyQFdrHN7

| File | SHA-256 |
|---|---|
| 2026-11-23-the-99-percent-accuracy-trap.mp4 (16:9) | 8eb3f5979993a849989f29418f097a7ea7fb36025010091cb30cfacdc5e45610 |
| 2026-11-23-the-99-percent-accuracy-trap-vertical.mp4 (9:16) | edaf52f1c7fc7f88d79233cb2c2e8379dbc3c7f2c23664d8c22a1b264120b3ca |

Verify: `shasum -a 256 <file>` and compare to the hash above.

## Contents
beat_sheet.json, scenes.py (Python), py/ (real demo scripts + saved
outputs: loading the real ULB/Worldline credit-card fraud dataset from
OpenML with a checksum check, scoring a model that never says fraud, and
scoring a logistic regression at four cutoffs), PLAN.md, PEDAGOGY.md
(signed), FACTCHECK.md, NARRATION-SCRIPT.md, FRICTIONAL.md. The 150 MB
dataset itself is not included: `py/data.py` downloads it from OpenML and
checks its MD5.

Why a model can be 99% accurate and still catch nothing: on 284,807 real
card transactions (492 fraud), a model that never says fraud scores
99.83% accuracy while catching 0 of the 148 frauds in the test set.
Recall (how many real frauds were caught) and precision (how many alarms
were real) measure what accuracy can't. A real model's cutoff moves
caught fraud from 70 to 124 while accuracy barely moves -- and the
setting that catches the most fraud scores lower accuracy (99.76%) than
catching none. Every claim is checked against its source, and every demo
actually runs -- verified deterministic and reproducible.

## Built with
brutalist.art (cli-explainer skill, no persona (voice: Kokoro af_bella))
