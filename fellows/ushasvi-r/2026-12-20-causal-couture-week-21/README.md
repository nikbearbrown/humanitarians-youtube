# Causal Couture — Week 21 Technical Progress Report

**Organization:** Humanitarians.ai  
**Phase:** 5 — Conditional business scenario exploration

## Objective
Translate the existing API's engagement coefficient into a transparent, interactive scenario within the main Causal Studio, retaining the original navigation, styles and analytical workflow.

## Implementation
A guarded installer adds a card directly inside the existing causal section and connects it to the existing studioResult response state. No additional API call or backend endpoint is needed. The slider varies engagement by -20 to +20 percentage points. The displayed change in next-day units is the coefficient multiplied by the percentage-point change divided by 100. A finite, successful estimate is required. The existing row-bootstrap coefficient interval is scaled by the same factor, with endpoints reordered for negative changes. Missing or malformed intervals are displayed as unavailable. Existing reset and render functions clear stale scenarios and refresh results.

## Analytical boundaries
The output is a conditional linear projection per SKU-day, not a prediction interval, forecast, aggregate sales estimate, or intervention recommendation. A change can exceed observed treatment support or feasible baseline engagement; the UI explicitly warns of this. Synthetic data remain synthetic. No business action is authorized. The module does not estimate nonlinear response, costs, revenue, or incremental causal profit.

## Installation and verification
The installer checks four unique source anchors, rejects repeat installation and creates a backup before modifying index.html. Three installer unit tests passed in development; patched Week 19 HTML JavaScript passed Node syntax checking. Actual local browser/API integration and full regression tests remain pending. No repository changes have been pushed by this package.
