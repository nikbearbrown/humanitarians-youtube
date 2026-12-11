# Narration — Making VeriScope Demo-Ready Without Overclaiming

## B00 — OPEN
Hi, I’m Karishma. This week, I consolidated VeriScope into a clear, interview-ready project story: what the prototype does, how its pieces connect, what the current evidence supports, and what still remains experimental.

## B01 — THE SYSTEM
VeriScope is an explainable review workspace for public Instagram account signals. It combines prepared account features, two baseline machine-learning models, a scoring API, and a Streamlit dashboard for single-profile and batch review.

## B02 — THE REVIEW FLOW
The workflow starts with public profile signals. The dashboard sends them to the API, which validates the request, runs the saved Random Forest pipeline, and returns a suspicious-pattern risk estimate with supporting information for a human reviewer.

## B03 — THE EVIDENCE
The prototype includes an offline training benchmark and a separate external benchmark test. The external test showed strong ranking performance, but it also exposed a weakness: the default decision cutoff missed many suspicious examples even though its positive flags were highly precise.

## B04 — RESPONSIBLE LANGUAGE
That distinction shaped how I prepared the project explanation. VeriScope does not prove that an account or person is fake. It prioritizes patterns for review, and its current evaluation is benchmark transfer—not validation on live Instagram accounts.

## B05 — DEMO AND INTERVIEW PREPARATION
I documented the end-to-end demo flow, the model and data limitations, the purpose of the API, the dashboard’s batch-audit capability, and the questions a stakeholder should ask before using a score operationally.

## B06 — NEXT STEP
The next technical step is threshold calibration on representative labeled data. That means choosing a cutoff based on the real cost of missed suspicious accounts versus unnecessary reviews, then testing the selected policy on realistic edge cases.

## B07 — CLOSE
This week’s progress was about making the research understandable, auditable, and honest about its limits before the next experiment. I’m Karishma, with Humanitarians AI.
