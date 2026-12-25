# Frictional Log — Week 21

**Reporting Period:** December 14–20, 2026  
**Project:** Causal Couture  
**Project Manager:** Ushasvi Rachel

**Documentation Status:** This Frictional entry was prepared at the end of the reporting period to document the Week 21 development process and should not be interpreted as a continuously maintained contemporaneous log.

## Friction

The existing causal intelligence workflow produced statistical coefficients and diagnostics, but those outputs were not immediately intuitive for business-oriented interpretation.

A key challenge was translating the engagement coefficient into a scenario-based business metric without presenting the result as a forecast, guaranteed outcome, or intervention recommendation.

## Response

The Week 21 implementation introduced an engagement scenario explorer directly inside the existing Causal Intelligence Studio.

Instead of creating a second estimator, the interface reuses the existing Phase 5 API response and converts the engagement coefficient into conditional next-day sales changes for hypothetical engagement adjustments.

Additional safeguards were added to prevent stale, unavailable, or malformed analytical results from being displayed as valid scenario outputs.

## Evidence

Primary implementation commit:

https://github.com/ushasvirachelp/Causal-Couture-S/commit/a09f869908f9dc67db1e98813b3904e4a758ba54

Key files:

- `apps/api/install_week21.py`
- `apps/api/test_week21_install.py`
- `apps/web/index.html`
- `docs/WEEK21_TECHNICAL_REPORT.md`
- `docs/WEEKS20_21_INSTALL.md`

## What Changed

The interface now supports:

- engagement adjustments from -20 to +20 percentage points;
- dynamic conditional next-day sales calculations;
- scaled coefficient confidence intervals where available;
- explicit unavailable-interval handling;
- stale-result clearing when datasets change;
- guarded installation with backup protection.

## What I Learned

Business-facing analytical interfaces need to communicate both the numerical result and the limitations surrounding that result.

Making a coefficient easier to interpret should not weaken the distinction between conditional model output, prediction, and causal intervention evidence.

## Remaining Work

At the end of the reporting period:

- browser-based interaction testing remained outstanding;
- live API integration verification remained outstanding;
- combined regression testing remained outstanding;
- no production or business-decision authorization was claimed.
