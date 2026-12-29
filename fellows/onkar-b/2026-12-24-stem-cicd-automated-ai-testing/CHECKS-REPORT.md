# Explainer — CI/CD Pipelines & Automated Smoke Testing for Production AI

**Week:** 21 Dec – 27 Dec 2026
**Type:** STEM AI Explainer

- **Drive:** https://drive.google.com/drive/folders/1z78t8Igbi01p58HaJNRPGd4QzL1TpdDN

## What it covers
How Continuous Integration (CI) eliminates environment drift by building and testing every Pull Request on a clean runner, the difference between mocked unit tests and live black-box container smoke tests, and how automated quality gates prevent silent regressions from reaching production.

## Why this topic, this week
Pairs directly with the Week 17 Work update where we added `tests/test_production_smoke.py` and `.github/workflows/ci-gatekeeper.yml` to automatically build, boot, and verify the five-container Provenance Gatekeeper stack on every PR.

## Limits
- Source files for the video: see the Drive folder.