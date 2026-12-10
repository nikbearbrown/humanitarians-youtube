# Week 13: Why RAG? (Why It Came Into the Picture)

**Date:** 2026-10-26

## Videos
Final masters are on Google Drive (not in git, per repo policy): https://drive.google.com/drive/folders/1hc5iSRgrSYF35AxXHg4GGKxZyQFdrHN7

| File | SHA-256 |
|---|---|
| 2026-10-26-why-rag-came-into-picture.mp4 (16:9) | 4bcb4befde3ee8df1c5e59d223d2ed1747dc0e1f5d3a88682f93395004d78de3 |
| 2026-10-26-why-rag-came-into-picture-vertical.mp4 (9:16) | cee259b5fb7240550d52b71c86938b2f3c13bd694b81d08fa60e27cfe1a1300b |

Verify: `shasum -a 256 <file>` and compare to the hash above.

## Contents
beat_sheet.json, scenes.py (Python), py/ (real demo scripts using local
llama3.2 via ollama + saved outputs; py/wordings.py is the page-wording
disclosure run), PLAN.md, PEDAGOGY.md (signed), FACTCHECK.md,
NARRATION-SCRIPT.md, FRICTIONAL.md.

The companion to week 12: that video showed how RAG works, this one shows
why it was needed. The motivation comes from the original RAG paper
(Lewis et al. 2020), quoted verbatim, and its index hot-swap test (82
world leaders). The demo is real: a local llama3.2 model (training data
ends December 2023) still names López Obrador as Mexico's president,
answers "Claudia Sheinbaum" when handed a dated page, and flips back when
the page is swapped for a 2018 one -- verified deterministic and
reproducible.

## Built with
brutalist.art (cli-explainer skill, no persona (voice: Kokoro af_bella))
