# FACTCHECK — raman-laser-choice

**Reel:** Raman vs. Fluorescence: Picking a Laser (1:28)
**Type:** standalone explainer (STEM series, 1 of 6)
**Checked:** 2026-12-10. Every narrated or on-screen factual claim is listed below.

## Sources

| ID | Source | Status |
|----|--------|--------|
| S1 | Edinburgh Instruments, "Lasers for Raman Spectroscopy" (technical blog) | vendor technical note; checked |
| S2 | Laser Focus World, "How to choose a laser for Raman spectroscopy" | trade article; supporting |
| S3 | Spectroscopy Online, "1064 nm Raman: the right choice for biological samples?" | trade article; supporting |

## Claims

| Beat | Claim (as narrated / shown) | Source | Verdict |
|------|-----------------------------|--------|---------|
| B00 | A broad hump in a Raman spectrum can be fluorescence | S1 (532 nm spectrum with high fluorescence background masking peaks) | ✓ |
| B01 | Shorter wavelength gives stronger Raman, but also more background | S1 | ✓ |
| B02 | Raman gives sharp, narrow peaks; fluorescence is broad and can be far stronger | S1; standard spectroscopy | ✓ |
| B02 | Spectrum and hump | — | **Illustrative**, labeled on screen |
| B03 | Raman intensity ∝ 1/λ⁴ | S1 ("proportional to λ⁻⁴") | ✓ — standard approximation |
| B03 | 785 nm ≈ 0.21 × the signal of 532 nm; 1064 nm ≈ 0.06 (1/16) | arithmetic: (532/785)⁴ = 0.211; (532/1064)⁴ = 0.0625 | ✓ — labeled "λ⁻⁴ rule only" |
| B03 | 1064 nm also needs a less sensitive InGaAs detector | S1 (InGaAs: more expensive than CCD, lower sensitivity, higher noise) | ✓ |
| B04 | 1064 nm: fluorescence mostly suppressed, signal faint, costlier and noisier detector, longer exposures | S1 | ✓ |
| B04 | 785 nm is the most common choice | S1 ("most commonly used laser wavelength in Raman spectroscopy") | ✓ |
| B04 | Stacked spectra | — | **Illustrative**, labeled on screen |
| B05 | Six verdict lines | S1 | ✓ |
| B06 | Viewer prompt | — | no factual claim |

## Notes

- The λ⁻⁴ factor is the excitation-wavelength approximation; real instrument response also depends on detector quantum efficiency and optics, which the reel flags for 1064 nm.

## Disclosure

Narration is synthetic (Kokoro TTS, voice `am_liam`), presented as "Liam, in for Kumar Karthik." Scripts, scenes, and this check were AI-assisted (Claude) and reviewed by the author.
