# Asheesh N.

**Agreement end date (per Fellows roster):** January 31, 2027

**Role:** Research Analyst  
**GitHub:** [@asheeshnellutla92](https://github.com/asheeshnellutla92)

# SurveyMind Response Pattern Realism Study
(https://github.com/asheeshnellutla92/surveymind-response-realism-study)

**Status: Closed**

## Research Question

Do SurveyMind's AI-generated synthetic survey respondents actually replicate real human personality response patterns — not just plausible individual trait scores, but the statistical relationships *between* traits?

SurveyMind's own paper states this validation has not been run. This project set out to build that test: a statistical pipeline comparing real human data against synthetic data on a pre-registered threshold, decided before any comparison is run, so the bar can't move after seeing results.

## What Was Actually Resolved

A full validation pipeline — Tucker's congruence coefficient, the Jennrich test, bootstrap confidence intervals, and per-trait KS matching — was built and proven to work correctly, confirmed against self-built known-outcome test cases before being trusted on anything real.

Real SurveyMind synthetic output could never be located or obtained, so the original research question about SurveyMind's own tool was never directly answered.

As a fallback, an independent synthetic-data generator was designed and built instead, using a proper 80/20 train/test split to avoid circular validation. It passed its pre-registered threshold — a 0.96 congruence score — against real, held-out human data it had never seen during fitting.

## Honest Status at Close

This project proved the *validation methodology* works, and produced one working generator.

---

# Currently Working On: Detecting Inauthentic Social Media Engagement
(https://github.com/SKKarishma20/instagram-authenticity-tool)

Building a machine learning capability for Madison's Intelligence Agents layer that detects bot accounts and fake engagement on Instagram.

**Team:** Asheesh Nellutla, Karishma Suresh Kumar
**Supervisor:** Komal Ganapathy (Madison); input from Prof. Nina

## Approach

The project trains and validates a classifier on **TwiBot-20** (229,573 users, 11,826 labeled ground-truth accounts), differing from existing influencer-vetting tools — HypeAuditor, Modash, and others reviewed in a 10-platform competitive analysis — in two ways:

1. **A trained, validated model**, not a rule-based threshold
2. **Separate evaluation of engagement authenticity** (likes/comments), not just the account as a whole

A working local dashboard returns an explainable risk score with visible reasoning, not a black-box verdict.

## Still Open

- Validating the model against a second dataset to confirm it generalizes
- Connecting the dashboard to a live, permitted Instagram data source
