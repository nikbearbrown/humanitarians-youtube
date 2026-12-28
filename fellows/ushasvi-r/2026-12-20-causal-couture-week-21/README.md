# Causal Couture — Week 21

**Reporting Period:** December 14–20, 2026  
**Organization:** Humanitarians.ai  
**Project:** Causal Couture  
**Project Manager:** Ushasvi Rachel  
**Role:** Data Analyst / Project Manager  
**Phase:** 5 — Causal Intelligence and Business Decision Support  
**Focus:** Integrated Engagement Scenario Explorer

## Weekly Summary

Week 21 extended the Causal Couture causal-intelligence platform with an interactive engagement scenario explorer.

The goal was to translate existing statistical model outputs into more accessible business-oriented interpretations while preserving the analytical and causal limitations established in earlier phases.

The scenario explorer was integrated directly into the existing Causal Intelligence Studio and reuses the existing Phase 5 causal intelligence API response rather than introducing a separate estimator.

## Scenario Explorer

The interface provides an adjustable engagement control ranging from:

- -20 percentage points
- to +20 percentage points.

The conditional next-day sales calculation is:

`Estimated sales change = Estimated engagement coefficient × engagement percentage-point change ÷ 100`

The result is expressed in units sold per SKU-day.

Using the verified Week 19 synthetic coefficient of 61.057831, illustrative values include:

- -20 percentage points → approximately -12.21 units
- -10 percentage points → approximately -6.11 units
- -5 percentage points → approximately -3.05 units
- 0 percentage points → 0 units
- +5 percentage points → approximately +3.05 units
- +10 percentage points → approximately +6.11 units
- +20 percentage points → approximately +12.21 units

These are conditional linear-model projections, not guaranteed future outcomes or intervention effects.

## Confidence Intervals

Where coefficient confidence intervals are available, the scenario explorer scales the interval according to the selected engagement change.

For negative engagement changes, interval endpoints are reordered to preserve correct lower and upper bounds.

When confidence intervals are unavailable or malformed, the interface communicates their absence rather than manufacturing uncertainty values.

The displayed intervals represent uncertainty in the estimated coefficient and are not prediction intervals for future sales.

## Analytical Safeguards

The implementation includes safeguards that:

- disable scenario controls when no valid estimate exists;
- validate that returned coefficients are finite;
- clear stale scenario results when datasets change;
- refresh calculations after a new analysis;
- prevent missing estimates from appearing as valid numbers;
- explicitly identify unavailable confidence intervals.

## Frontend Integration

The new scenario explorer remains within the existing Causal Intelligence Studio and preserves the established Causal Couture plum-and-cream interface.

The scenario card displays:

- analytical availability;
- engagement adjustment;
- selected percentage-point change;
- conditional next-day sales impact;
- scaled confidence intervals where available;
- interpretation warnings.

The scenario calculation uses the existing API response and does not require a new model-estimation request whenever the engagement control changes.

## Installation Safeguards

A guarded installer was developed to integrate the scenario explorer into the existing frontend.

The installer:

- verifies expected source anchors;
- prevents duplicate installation;
- creates a backup of the original frontend;
- reduces unintended source-code modification risk.

## Evidence

**Primary Week 21 implementation commit:**  
https://github.com/ushasvirachelp/Causal-Couture-S/commit/a09f869908f9dc67db1e98813b3904e4a758ba54

**Implemented files:**

- `apps/api/install_week21.py`
- `apps/api/test_week21_install.py`
- updated `apps/web/index.html`
- `docs/WEEK21_TECHNICAL_REPORT.md`
- `docs/WEEKS20_21_INSTALL.md`

## Verification Status

Three automated installer tests passed during development.

The modified frontend JavaScript also passed syntax validation.

At the time of this report, the following remained outstanding:

- full local browser-based interaction testing;
- live API integration verification;
- combined regression testing.

## Interpretation Boundary

The scenario explorer does not provide:

- guaranteed future sales predictions;
- experimental proof of causation;
- validated intervention recommendations;
- aggregate revenue or profitability forecasts;
- authorization for automated business decisions.

Hypothetical engagement changes may also exceed observed treatment support or realistic engagement levels.

Synthetic-data results remain distinct from empirical retail evidence.


## Video Deliverables

### Causal Couture Project Progress

**Horizontal:** `CausalCoutureWeek21.mp4`  
Resolution: 3840×2160  
Duration: approximately 4:41  
Audio: verified  
Render status: passed local ffprobe validation

**Vertical:** `CausalCoutureWeek21Vertical.mp4`  
Resolution: 2160×3840  
Duration: approximately 2:33  
Audio: verified  
Render status: passed local ffprobe validation

### STEM / Analytics Educational Video

**Topic:** Scenario Analysis vs Prediction: What’s the Difference?

**Horizontal:** `ScenarioAnalysisVsPrediction.mp4`  
Resolution: 3840×2160  
Duration: approximately 3:40  
Audio: verified  
Render status: passed local ffprobe validation

**Vertical:** `ScenarioAnalysisVsPredictionVertical.mp4`  
Resolution: 2160×3840  
Duration: approximately 2:27  
Audio: verified  
Render status: passed local ffprobe validation

Rendered video files are maintained separately from the GitHub source repository. External render links may be added where available.

## Presentation

- `slides.html`

## Frictional Documentation

- `FRICTIONAL.md`
