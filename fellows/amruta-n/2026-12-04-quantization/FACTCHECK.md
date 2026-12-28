# FACTCHECK — quantization

| claim | beat | check | status |
|---|---|---|---|
| 7 billion weights at 16 bits ≈ 14 GB | B00, B03 | 7e9 × 16 / 8 = 14e9 bytes = 14 GB (decimal); computed in `evidence/quantize.py` | ✓ |
| 8-bit ≈ 7 GB, 4-bit ≈ 3.5 GB (+ overhead) | B03 | same script: 7.0 / 3.5 GB; per-group scales add a small overhead (e.g. one 16-bit scale per 32–128 weights ≈ 0.1–0.5 extra bits/weight) | ✓ |
| Weights usually stored at 16 bits | B01 | fp16/bf16 is the standard release and inference format for open LLMs | ✓ |
| 8 bits → 256 values, 4 bits → 16 values per group | B03 | 2⁸ = 256, 2⁴ = 16; printed by the script | ✓ |
| 2–4x smaller | B01, BVDT | 16→8 bits = 2x, 16→4 bits = 4x (before scale overhead) | ✓ |
| Fewer values → more rounding error | B03 | measured on a seeded group of 64 N(0, 0.02) weights: mean relative error 0.6% at 8-bit vs 10.2% at 4-bit (`evidence/quantize.out.txt`) | ✓ |
| 8-bit often close to the original; lower bits riskier; losses can concentrate in maths/reasoning | B04, BVDT | consistent with published LLM quantization evaluations (e.g. LLM.int8, GPTQ, and later studies finding larger drops on reasoning/maths at ≤4 bits); hedged with "often" / "can" | ✓ (hedged) |
| Often runs faster | B01, B04 | memory-bandwidth-bound inference speeds up with smaller weights; hedged "often" | ✓ (hedged) |

## Copy changes from the supplied sheet
- **B03**: comment-only memory math replaced with real executed Python (`quantize.py`, largeText). Same numbers as the narration (14.0 / 7.0 / 3.5 GB; 256 vs 16 values), plus the measured rounding error. 13B left uncomputed (it is the BHTF task).
- **BVDT**: the four artifactLines rewritten as full sentences with the same claims, using wording from the BVDT narration, so the card fills ≥55% of the safe area at 4K.
- **B02 runningText**: "until you zoom in" → "until you look closely" (Gate T §8.9 truncation flag).
- **BOUT**: ClaudeTitleOutro → HaiTitleOutro (@HumanitariansAI).
