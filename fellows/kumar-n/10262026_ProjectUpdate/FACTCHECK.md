# FACTCHECK — week-2026-10-26

**Reel:** Week of Oct 26: Continuous Monitoring (1:39)
**Subject:** weekly update on §5 / §5.1 "What Changes in Continuous Operation" in *Machine Learning for Surface-Enhanced Raman Spectroscopy: From Preprocessing to Deployment* (Paper 2 of 3, draft).
**Checked:** 2026-12-10. Every narrated or on-screen factual claim is listed below.

## Sources

| ID | Source | Status |
|----|--------|--------|
| S1 | Original §5 / §5.1 draft (author) | internal |
| S2 | Revised §5 / §5.1 + change log (author) | internal |
| S3 | Xi, Z., Nicolas, R., & Wei, J. (2025). An edge-deployable multi-modal nano-sensor array coupled with deep learning for real-time, multi-pollutant water quality monitoring. *Water* 17(14), 2065. doi:10.3390/w17142065 | peer-reviewed; abstract and full text (§2, §3.2, §3.5) checked |

## Claims

| Beat | Claim (as narrated / shown) | Source | Verdict |
|------|-----------------------------|--------|---------|
| B00 | §5.1 makes three recommendations; this week each was checked | S2 + change log | ✓ |
| B01 | The old draft treated drift as a known problem with limited validation | S1 ("limited experimental validation to date") | ✓ |
| B01 | Drift has now been measured for a SERS-equipped monitor, over days | S3 §3.2 (72 h test) | ✓ |
| B02 | Monitoring data arrive as a sequence; a per-spectrum model has no memory and can confuse a noise spike with a real event | S2 reasoning | ✓ as the paper's argument |
| B02 | CNN-LSTM is a temporal model suited to this | S2, Paper §4.3; S3 uses a CNN-LSTM, and its ablation shows large R² drops without the LSTM | ✓ |
| B02 | Time series | — | **Illustrative**, labeled on screen |
| B03 | Xi, Nicolas & Wei (2025): sensor array with a SERS channel, among three channels (graphene FET, SERS, quantum-dot fluorescence) | S3 abstract, §2.1 | ✓ |
| B03 | 72-hour **laboratory** test: SERS signal changed by less than 1.6% | S3 §3.2: 72 h continuous flow-through, standard buffer solutions; SERS peak-intensity change < 1.6%, within ISO 15839 | ✓ |
| B03 | The system then ran 24 hours in a real river | S3 abstract, §3.5: 24 h Cherwell River deployment, field R² ≥ 0.92 | ✓ |
| B03 | Wastewater monitoring needs weeks; multi-week drift untested | S2 caveat; S3 itself lists extended (months) deployments as future work | ✓ |
| B03 | Timeline | — | **Not to scale**, labeled on screen |
| B04 | One spectrum per minute = 1,440 per day per site | arithmetic; S1/S2 | ✓ |
| B04 | Model ran on a small onboard computer, 31 ms, on battery | S3 §2.1, §3.5: Jetson Nano, 8-bit TensorRT, 31 ms per 5 s window, < 12 W, 12 V Li-ion battery | ✓ |
| B05 | Six verdict lines | S2, S3 | ✓ |
| B06 | Viewer prompt | — | no factual claim |

## Correction made during checking

The revised §5.1 and its change log describe the drift as measured "under real field conditions" over 72 hours, "within commonly accepted field-sensor tolerance." In S3 these are separate tests: drift was measured in a **72 h laboratory** flow-through test (< 1.6% SERS change, ISO 15839); the field run was a separate **24 h** river deployment; the "10% field-sensor tolerance" comes from the matrix-interference study. The video states the tests separately.

## Outstanding — paper, not video

1. Reword §5.1 sensor-drift paragraph: drift characterised in a 72 h lab test; 24 h field deployment separate. Suggested wording was given to the author.
2. Note for §3.4 consistency: S3 split its 28,000 samples (5 s sliding windows) randomly 8:1:1 — by the paper's own framework its accuracy figures are likely Tier 3.
3. S3's methods mention 14 days of field data at two Cherwell sites, but results report one 24 h deployment; cite the 24 h figure.

## Disclosure

Narration is synthetic (Kokoro TTS, voice `am_liam`), presented as "Liam, in for Kumar Karthik." Scripts, scenes, and this check were AI-assisted (Claude) and reviewed by the author.
