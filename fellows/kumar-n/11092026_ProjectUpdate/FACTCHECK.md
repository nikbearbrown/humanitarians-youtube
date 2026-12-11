# FACTCHECK — week-2026-11-09

**Reel:** Week of Nov 9: Where the Evidence Stands (1:16)
**Subject:** weekly update on §5.3 "Current State and Evidence Gaps" in *Machine Learning for Surface-Enhanced Raman Spectroscopy: From Preprocessing to Deployment* (Paper 2 of 3, draft).
**Checked:** 2026-12-10. Every narrated or on-screen factual claim is listed below.

## Sources

| ID | Source | Status |
|----|--------|--------|
| S1 | Original §5.3 draft (author) | internal |
| S2 | Revised §5.3 + change log (author) | internal |
| S3 | Xi, Z., Nicolas, R., & Wei, J. (2025). An edge-deployable multi-modal nano-sensor array coupled with deep learning for real-time, multi-pollutant water quality monitoring. *Water* 17(14), 2065. doi:10.3390/w17142065 | peer-reviewed; §3.2 and §3.5 checked |

## Claims

| Beat | Claim (as narrated / shown) | Source | Verdict |
|------|-----------------------------|--------|---------|
| B00 | §5.3 is the bottom line: what's supported vs not yet | S1, S2 | ✓ |
| B01 | The evidence gap has narrowed, but only at one end | S2 closing sentence | ✓ |
| B02 | Supported list: lab batch classification, portable field Raman, non-SERS temporal ML, microfluidic SERS prototypes | S1, S2 | ✓ (paraphrased item labels) |
| B02 | Xi et al. joins the supported list, tagged multi-modal, not SERS-only | S2; S3 (GFET + SERS + QD fusion) | ✓ |
| B02 | Not-yet list: validated anomaly detection in wastewater, multi-week drift, multi-sensor SERS networks, early warning vs clinical surveillance, autonomous operation | S1, S2 | ✓ |
| B02 | Drift measured for days, not weeks; only SERS-only networks remain untested | S2 qualifiers; S3 | ✓ — see note on lab vs field |
| B03 | Only the hours-to-days, multi-modal corner has evidence: 72 h lab, 24 h river | S3 §3.2 (72 h laboratory flow-through, SERS < 1.6% change), §3.5 (24 h Cherwell River deployment) | ✓ |
| B03 | Weeks of SERS-only monitoring: essentially unaddressed | S2 | ✓ as the paper's assessment |
| B03 | The field run was in a river, not wastewater | S3 §3.5 (mixed urban–agricultural river site, Oxfordshire) | ✓ |
| B03 | 2×2 grid | — | **Schematic**, labeled on screen |
| B04 | Six verdict lines | S2, S3 | ✓ |
| B05 | Viewer prompt | — | no factual claim |

## Correction carried in the video

The revised §5.3 describes Xi et al. as having "quantified short-term drift under real continuous operation." In S3 the drift was quantified in a 72-hour **laboratory** flow-through test; the field deployment was a separate 24-hour river run. The video labels the two tests separately.

## Outstanding — paper, not video

1. Reword the new "supported" entry: "…with short-term drift quantified in a 72-hour laboratory flow-through test and a separate 24-hour field deployment…"
2. Consider noting in the first "not yet validated" item that S3's field run was in a river, so continuous monitoring *in real wastewater* remains fully open.

## Disclosure

Narration is synthetic (Kokoro TTS, voice `am_liam`), presented as "Liam, in for Kumar Karthik." Scripts, scenes, and this check were AI-assisted (Claude) and reviewed by the author.
