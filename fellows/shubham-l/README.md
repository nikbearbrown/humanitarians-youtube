# Shubham L.

**Agreement end date (per Fellows roster):** February 28, 2027

**Role:** Humanitarians AI Fellow
**Project:** Medhavy
**GitHub:** [@ShubhamLakhotia-ui](https://github.com/ShubhamLakhotia-ui)

Renders: [Google Drive](https://drive.google.com/drive/folders/1wGT_paFqo03H4KRqjkETQ5ESL5Rw_ELP). First agreement: 2026-10-08 to 2026-11-30; renewal requested for 2026-12-01 to 2027-02-28. Narration voice for the series: Liam (Kokoro `am_onyx`).

## Current work (updated 2026-12-08)

**Now:** sizing the Medhavy 2.0 pilot on AWS with Chaitanya. On 2026-12-08 we sent the Professor and
Sri a plan: run the pilot on the dev server with an extra EBS volume, test data and its own database;
automate snapshots of both servers (monthly, keep 3, copied to a second region); copy cover images
to S3; test one restore. Details: [week 9](2026-12-07-week-9-pilot-aws-costs/README.md) ·
[proposal](2026-12-07-week-9-pilot-aws-costs/2026-12-08-pilot-proposal.md).

**Open items:**

- Waiting on the Professor's approval to run the pilot on the dev server (pilot isolation rule, PR #29), and a decision on the old prod snapshots.
- Raise the medhavi-hub PR into `main` for the broken-link and deploy-notes fix (`cfeb121`, branch `docs/fix-stale-and-broken-docs`). See [week 8](2026-11-30-week-8-lti-and-config-docs/README.md).
- Plan code fixes for the four LTI issues found while documenting (week 8), starting with `/api/test-canvas-auth`, which needs no login.

**Done recently:** LTI and configuration reference docs merged into `development` (PR #30, 2026-12-04); pilot isolation rule merged into `main` (PR #29, 2026-11-29).

## Renewal

- [2026-11-27 renewal request (2026-12-01 to 2027-02-28)](renewal-requests/2026-11-27-renewal-request.md)

## What's in this folder

14 work folders, one per video: 9 weekly progress updates on Medhavy and 5 STEM / AI explainers.

- [`2026-10-08-week-1-onboarding/`](2026-10-08-week-1-onboarding/README.md) — Week 1: Onboarding to Medhavy
- [`2026-10-15-week-2-physics-engine/`](2026-10-15-week-2-physics-engine/README.md) — Week 2: Learning the Physics Engine
- [`2026-10-22-tokenization/`](2026-10-22-tokenization/README.md) — How AI Reads Words: Tokenization
- [`2026-10-22-week-3-physics-code-and-docs/`](2026-10-22-week-3-physics-code-and-docs/README.md) — Week 3: Inside the Physics Code and Docs
- [`2026-10-29-temperature/`](2026-10-29-temperature/README.md) — What Temperature Does to an AI's Answer
- [`2026-10-29-week-4-medhavy-docs/`](2026-10-29-week-4-medhavy-docs/README.md) — Week 4: Reading the Medhavy Docs
- [`2026-11-05-rag/`](2026-11-05-rag/README.md) — RAG: How AI Looks Things Up Before Answering
- [`2026-11-05-week-5-medhavy-2-plan/`](2026-11-05-week-5-medhavy-2-plan/README.md) — Week 5: Studying the Medhavy 2.0 Plan
- [`2026-11-12-mcp/`](2026-11-12-mcp/README.md) — MCP: A Universal Plug for AI Tools
- [`2026-11-12-week-6-medhavy-2-5/`](2026-11-12-week-6-medhavy-2-5/README.md) — Week 6: Medhavy 2.5 and What We Could Do Differently
- [`2026-11-19-hallucination/`](2026-11-19-hallucination/README.md) — Why AI Makes Things Up
- [`2026-11-19-week-7-pilot-isolation-rule/`](2026-11-19-week-7-pilot-isolation-rule/README.md) — Week 7: The Pilot Isolation Rule
- [`2026-11-30-week-8-lti-and-config-docs/`](2026-11-30-week-8-lti-and-config-docs/README.md) — Week 8: Documenting Medhavy's LTI Code
- [`2026-12-07-week-9-pilot-aws-costs/`](2026-12-07-week-9-pilot-aws-costs/README.md) — Week 9: Sizing the Medhavy Pilot on AWS

## Frictional log

Every work subfolder here carries its own `FRICTIONAL.md`: a dated record of the process
behind that specific piece of work, kept beside the evidence it describes. Append as you
go; never rewrite an earlier entry. See <https://www.humanitarians.ai/fellows>.
