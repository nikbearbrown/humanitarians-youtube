# FACTCHECK — The Enhancement Factor: SERS's Slipperiest Number

Reel: `enhancement-factor` · 8 beats · 102.2 s · narrator Liam (in for Kumar Karthik)

## Source
**Le Ru, E. C., Blackie, E., Meyer, M. & Etchegoin, P. G. (2007).** Surface enhanced Raman scattering enhancement factors: a comprehensive study. *J. Phys. Chem. C* 111(37), 13794–13803. Author PDF with SI: https://vuw-web.matrix.squiz.cloud/scps/research/research-groups/raman-lab/eric-le-ru/publications/2007-JPCC-SERS-EF-with-SuppInfo.pdf

## Claim-by-claim

| Beat | Claim | Status | Basis |
|---|---|---|---|
| B00 | "One paper reports 10⁶, another 10¹⁰, on a similar substrate" | Scenario | Hypothetical framing; no specific papers are referred to. The spread is realistic: Le Ru et al. say "anything from 10⁴ to 10¹⁴ may be quoted in the literature" (p. 13794). |
| B00 | Differences can come from counting differently | ✓ | Le Ru et al. attribute the spread to inconsistent EF definitions and estimation (p. 13794). |
| B01 | An EF is estimated, built on assumptions | ✓ | The surface molecule count requires assumptions (SI, S.II.E). |
| B02 | EF = (SERS signal per molecule) ÷ (normal Raman signal per molecule) | ✓ | Commonly used average EF, Eq. 4: EF = (I_SERS/N_Surf)/(I_RS/N_Vol). |
| B02 | Intensities are measured; molecule counts are estimates; surface count is hardest | ✓ | SI S.II.E: unclear which molecules count; nominal concentration may not be what produces the signal; monolayer coverage often assumed without confirmation; inconsistent choices can shift EF by "as much as 2 orders of magnitude". |
| B03 | Same spectra, three counting assumptions → EF 5×10³, 5×10⁵, 5×10⁷ | ✓ illustrative computation | **Illustrative values, labelled on screen:** I_SERS 50,000; I_RS 2,000; N_RS 2×10¹⁰; N_SERS 10⁸ (all molecules dropped on the spot), 10⁶ (monolayer on metal), 10⁴ (hot-spot molecules only). EF = (I_SERS/I_RS)·(N_RS/N_SERS). The values aren't from any real experiment; they demonstrate that the EF scales inversely with the assumed count. The 4-decade spread is larger than Le Ru's "2 orders" because it includes the extreme hot-spot-only count. |
| B04 | Substrate EF averages over the surface | ✓ | SSEF, Eq. 6/7. |
| B04 | Analytical EF compares signal per concentration, no molecule count | ✓ | AEF, Eq. 8: (I_SERS/c_SERS)/(I_RS/c_RS). |
| B04 | Single-molecule EF describes one molecule at one spot | ✓ | SMEF, Eqs. 1–3. |
| B04 | Typical averages 10⁴–10⁶ | ✓ | "of the order of ∼10⁴–10⁶", sometimes up to ∼10⁸ (p. 13794). |
| B04 | Single-molecule maxima about 10¹⁰ | ✓ | Max SMEF "on the order of ∼10¹⁰ in typical SERS conditions" (p. 13794). |
| B04 | Papers quote 10⁴ to 10¹⁴ | ✓ | p. 13794 (quoted above). |
| B05 | State the EF definition, how N was estimated, and the excitation wavelength | ✓ (recommendation) | Definitions differ (Eqs. 1–8); EF depends on excitation wavelength and Raman shift (p. 13795; p. 13798). |
| B05 | Never compare an average with a maximum | ✓ | Average ~10⁴–10⁶ vs max SMEF ~10¹⁰, i.e. orders of magnitude apart by definition. |

## Visual honesty
- B03's numbers are explicitly illustrative ("illustrative numbers, held fixed" on screen). The EF arithmetic is computed in `scenes.py`.
- B04's magnitudes are placed on a log axis exactly at the ranges reported by Le Ru et al., and the caption cites the source.

## Not claimed
- No claim about any specific paper's EF being wrong.
- No claim that 4 decades is the typical uncertainty; B03 is a worked illustration.
