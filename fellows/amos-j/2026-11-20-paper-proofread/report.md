# Proofread of `Raman_Effect (1).pdf` (external build, 15 pages, 2026-11-20 18:44)

**Verdict: much closer, but not ready yet.** This build fixed the citation problem and replaced the two wrong figures. Five substantive issues remain (B1–B5). There are also some reference-metadata errors and a set of wording fixes.

**Note:** This PDF was built from a newer source than the repo copy. Your local `paper/overleaf/main.tex` and `references.bib` are out of date: the local `.bib` lacks entries that this PDF prints, and the local `.tex` still carries the old Fig. 5 / Fig. 9 and 96.5/94.8. Sync the Overleaf source back into the repo before anyone edits locally.

---

## 0. Fixed since the last proofread (verified in this PDF)

| Earlier finding | Status in this PDF |
|---|---|
| 9 missing bib keys, ~20 "[?]" | **Fixed.** No "[?]". All 47 references resolve. |
| Fig. 5 was the 5-epoch placeholder | **Fixed.** It is now the three-seed mean, 83.9 / 79.6. |
| Fig. 9 was the old dark-theme accuracy chart | **Fixed.** It now shows loss curves. |
| Treatment accuracy 96.5/94.8 vs Fig. 6 | **Fixed.** Text, abstract, Table IV and Fig. 6 all say 96.8 ± 0.1 / 93.9 ± 1.0. |
| Old 429/533, 444/600 error counts | **Fixed.** Now 1,160/1,450 and 1,287/1,840, consistent with the runs. |
| Per-class treatment numbers vs Fig. 6 | **Fixed.** I decoded every Fig. 6 cell. MEM 96.6/94.1, CIP 98.0/96.7, TZP 90.7/83.2, VAN 98.1/95.3, CRO 97.5/95.2, PEN 95.7/92.0, DAP 100/99.7, CAS 99.7/99.2. The cells sum to the overall 96.78 / 93.85. |
| RamanSPy, Kazemzadeh, Acquarelli titles/authors; Smith & Dent 2019 | **Fixed** in the printed reference list. |
| Wavenumber step "1.2 cm⁻¹" | **Fixed**: "non-uniform 1.20–1.56 cm⁻¹ steps, mean 1.41". There is a spacing glitch, see C1. |

**Re-verified against the run files:**
- §IV-A: accuracy, macro-F1, per-seed values, t-interval, McNemar, error shares.
- §IV-B: treatment accuracy for each seed.
- §IV-E: min val loss 0.234–0.294 / 0.259–0.394, epochs to 95% of peak 2–4 / 9–36, peak val acc.
- Table II, Table V, parameter counts, run times.
- Sensitivity/specificity → binary accuracy (0.4·75.5 + 0.6·90.0 = 84.2; 0.4·69.5 + 0.6·85.9 = 79.3).

---

## A. Blockers (fix before sending)

**B1. Five figures embed Type 3 fonts, which IEEE PDF eXpress rejects.**
- `pdffonts` shows 18 Type 3 DejaVuSans font objects. They come from Figs. 5, 6, 7, 8 and 9 (matplotlib output).
- Fix: regenerate these figures with `matplotlib.rcParams['pdf.fonttype'] = 42` and `['ps.fonttype'] = 42`.
- No generating script for these figures is in the repo (searched for roc_curve, roc_auc and the figure names). Add the scripts to the repo, since §"Data and Code Availability" promises "figure-generation scripts".

**B2. The Fig. 8b "fine-tuning gain" and its text compare two different quantities (p. 10–11).**
- 68.4 ± 2.0 and 61.7 ± 3.8 are the **mean training accuracy during fine-tuning epoch 1**, measured on the fine-tune set while the weights are updating.
  - From the runs: plain CNN 66.07 / 69.57 / 69.63; ResNet 57.33 / 63.43 / 64.40.
- 83.9 and 79.6 are held-out **test** accuracy.
- The "+15.5 / +17.8 pp" gain and the label "Initial 2 s pass (Ep. 1)" therefore don't mean what they say.
- Fix: report zero-shot test accuracy of the pre-trained model before fine-tuning, which needs one evaluation run per seed. Or relabel it honestly as "fine-tune-set training accuracy in epoch 1" and drop the "gain" framing.

**B3. Fig. 8a and the SNR numbers can't be traced (p. 10–11).**
- At the clean end (SNR ≈ 4), the curves read about 82.3 % (plain CNN) and 79.9 % (ResNet). The paper reports 83.9 / 79.6.
- The noise sweep isn't in any run directory and has no script.
- The SNR axis (4.1 → 2.1 → 1.1) is never derived. 4.1 is Ho's figure for the 1 s reference spectra, but the noise is added to the 2 s test set. The 20-pixel signal-free window in Eq. (1) is never specified.
- The text says σ ∈ [0.01, 0.10] but the Fig. 8 caption says σ ∈ [0, 0.10].
- Fix: re-run the sweep from the reported checkpoints, compute SNR with Eq. (1) on the actual spectra, state the window, and commit the script.

**B4. The MRSA ROC-AUC (0.983 / 0.971) can't be verified, and the reported operating point doesn't match the ROC curve (p. 10).**
- The runs save only argmax predictions, with no probability scores. No ROC script exists. The AUC has no s.d., and nothing says whether the curve is from one seed or pooled.
- The text's argmax operating points don't sit on the plotted curves:
  - Plain CNN: sensitivity 75.5 %, specificity 90.0 % → (FPR 0.10, TPR 0.755). At FPR 0.10 the plain-CNN curve is at TPR ≈ 0.95.
  - ResNet: (0.141, 0.695). Its curve is ≈ 0.93 there.
- An argmax decision isn't a threshold on the conditional score, so some gap is possible, but a gap this large will draw a reviewer question.
- Fix: commit the script and the saved probability scores, report AUC as mean ± s.d. over the seeds, and say which seed or pooling the curve shows.

**B5. Contribution 1 contradicts §III-C, and the conclusion overclaims (p. 2, 1, 12–13).**
- Contribution 1 says: "strictly controlled comparison … matching feature widths … to isolate the exact empirical impact of residual shortcut connections."
- §III-C says the comparison is *not* a single-factor ablation: widths differ (8–128 vs 16–128), and so do depth, receptive field, pooling, head and capacity.
- The abstract ("Residual connections are not required…") and the conclusion ("residual shortcut connections are not essential") also attribute the result to the shortcuts.
- Fix:
  - Rewrite Contribution 1 as "a controlled-protocol comparison of two architecture families".
  - Scope the conclusion: "a compact plain CNN matches or exceeds a 1D ResNet; residual connections are not *necessary* to reach this accuracy".

---

## B. Should fix (a reviewer will likely raise these)

**S1. The overfitting/regularisation story contradicts the training logs** (p. 11 §IV-E, p. 11 §V-A).
- The plain CNN has *lower training loss* than the ResNet throughout, and the text itself says so.
- If the ResNet were "fitting instrument noise" through excess capacity, its training loss would be lower, not higher.
- The data point to easier optimisation, not regularisation.
- Rephrase "constrained capacity acts as an effective structural regularizer" and "excess capacity enables deeper networks to fit instrument noise".

**S2. Fig. 9's "three-seed mean … across 100 epochs" hides early stopping** (p. 11–12).
- Seed 1 stopped at epoch 56 (plain CNN) and 40 (ResNet).
- After those epochs, the mean and band come from two seeds, or the curve was padded. Say which in the caption.
- Also say that ResNet seed 1 stopping at 40 epochs (88.3 % peak val) drives most of the ResNet's variance (78.00 vs 79.17 / 81.50).

**S3. "Stride-2 convolutions, which preserve temporal/spatial resolution"** (p. 11, §V-B) is false.
- Strided convolution *halves* the resolution, and the ResNet also max-pools.
- Suggested: "downsample by learned stride-2 convolutions, reaching a smaller theoretical receptive field (435 points)".

**S4. The despiking claim isn't supported by Table V** (p. 2 Contribution 4; p. 4).
- Removing despiking makes accuracy *worse* (74.04 vs 74.78). Nearly all the loss comes from the second-pass ASPLS baseline (+7.61 pp when removed).
- The p. 4 sentence "…despiking, … smoothing, *or* … baseline correction … degrades accuracy from 83.89 to 74.78" reads as if any single step causes the full drop.
- Rephrase to "the full three-step pipeline degrades…, mainly because of the second-pass baseline subtraction".

**S5. The ablation covers only the plain CNN, but the appendix concludes about "deep 1D convolutional neural networks"** (p. 15).
- Limit the claim to the plain CNN, or run the ResNet ablation.

**S6. Unmeasured performance claims** (p. 11, 12).
- "Single-spectrum inference latency is under 1 ms on standard commodity CPU hardware" and "sub-millisecond CPU inference" aren't measured anywhere.
- Either report a timing (CPU model, batch size 1, mean over N runs) or drop the claims.
- "Can be deployed on cost-effective microcontroller…" is speculative. Soften it.

**S7. MRSA mechanism overclaim** (p. 10).
- "The high discriminative power confirms that 1D convolutional feature extractors detect the minute spectroscopic shifts associated with mecA-encoded PBP2a expression…" No analysis supports this.
- It also contradicts p. 9, which says MRSA 1 and MSSA 3 "share nearly identical vibrational profiles".
- Change "confirms" to "is consistent with" or remove it. The same applies to "without overfitting high-frequency measurement noise".

**S8. Comparison with ResNet-25 isn't like-for-like** (p. 12 §V-C, abstract).
- "Achieves parity with the published ResNet-25 … while surpassing it on 30-isolate identification": ResNet-25's numbers come from [11], with a different protocol, optimiser and batch size, and weren't re-run here (Table II says so).
- Add a one-line caveat wherever the two are compared.

**S9. "Average pooling renders the plain CNN more resilient"** (abstract) and "the fixed average pooling operations … act as effective low-pass filters, mitigating…" (p. 10) are causal claims that weren't tested.
- Use "is more resilient; we attribute this to…".

**S10. "Modern weight initialisation [47] are fully sufficient"** (p. 11).
- The code uses PyTorch's default init, not He init, and "fully sufficient" wasn't tested. Use "PyTorch's default (Kaiming-uniform) initialisation" and soften.

**S11. Group 0 member list is incomplete** (p. 8).
- "Treatment Group 0: E. coli 1 and 2, K. pneumoniae 1 and 2, K. aerogenes, and E. cloacae" leaves out *P. mirabilis* and *S. marcescens*, which are also in Group 0 (meropenem) per [11].

**S12. Fig. 6 cell labels are inconsistent with its caption** (p. 9).
- The caption says each cell shows "row-normalized accuracy (%) with … count in parentheses".
- Small cells show a bare number instead, e.g. MEM→CIP "2.0", VAN→TZP "3.3", PEN→TZP "1.7". These are counts: the MEM row sums to 800 only if "2.0" is a count. They read as percentages.
- Show "0.3% (2.0)" or blank cells below a threshold, and state the rule in the caption.

**S13. Ho et al. majority vote** (p. 9).
- The text says "a 10-cell bootstrapped majority vote … lifts treatment-level identification to 99.0%".
- My earlier reading of [11] was 10 spectra per patient isolate and 99.7 %. I couldn't open the paper to confirm (Nature login wall). Check the number against [11] directly.
- "10-cell" is also imprecise. Use "10 spectra".

**S14. Ho baseline numbers in Table IV** (LR 75.7 / 93.3, SVM 74.9 / 92.2, ResNet-25 treatment 97.0 ± 0.3, AUC 0.953) are still unverified for the same reason. Confirm them against [11] once.

**S15. "(Section II, Table I)"** (p. 9).
- In "eight … groups defined by Ho et al. [11] (Section II, Table I)", the reader will take this to mean *this* paper's Section II / Table I, which don't define the groups.
- Write "(see [11])", or add the 30 → 8 mapping as a table here, which is recommended because reviewers will want it.

---

## C. Minor / typesetting

| # | Page | Issue | Fix |
|---|---|---|---|
| C1 | 3 | "381.98–1792.4 cm⁻¹(non-uniform 1.20–1.56 cm⁻¹steps" has no space after cm⁻¹, twice | `\wn{}` or `\wn\ ` |
| C2 | 1 | "Raman shift ( cm⁻¹)" has a stray space | remove the space |
| C3 | 3, 4 | "(Section A)" ×2 refers to the appendix | "Appendix A" (`Appendix~\ref{…}`) |
| C4 | 2 | Contribution 3 says "down to SNR = 1"; abstract and §IV-D say ≈ 1.1 | "SNR ≈ 1.1" |
| C5 | 3 | "381.98–1792.4": inconsistent decimals | "381.98–1792.40" or "382–1792" |
| C6 | 11 | ResNet "peak validation accuracies of 88.4%–92.7%"; the run gives 88.35 | 88.3 % |
| C7 | 11 | "requires 1–2 s (1 s–2 s) per cell" is redundant | drop "(1 s–2 s)" |
| C8 | 9 | "near-flawless" is informal | "near-complete" |
| C9 | 8 | "the vast majority of isolate-level errors" while the ResNet figure is 69.9 % | "most" |
| C10 | 12 | "8-class empiric treatment accuracy … is the primary determinant of patient outcome": overclaim | "is the clinically most actionable output" |
| C11 | 12 | "A global receptive field" for 971 points, after saying effective RF < theoretical | "a near-global theoretical receptive field" |
| C12 | 4, 14 | "Plain CNN" vs "plain CNN" capitalisation | lower-case throughout |
| C13 | 14–15 | "AsLS/ASPLS": AsLS and asPLS are different algorithms; Table V says ASPLS | "asPLS (adaptive smoothness penalized least squares)" |
| C14 | 14 | Internal run names `no_aspls`, `minmax_only` in the prose | use the Table V row names |
| C15 | 14 | Despiking threshold and ASPLS λ not given (reproducibility) | add the parameters |
| C16 | 2 | Citation order "[10], [8]" | "[8], [10]" (`\usepackage{cite}` sorts automatically) |
| C17 | 1, 13 | Authors: "K. Siddhawar" is the only author given by first initial | full first name |
| C18 | 1 | No corresponding-author email or location in the affiliation footnote | add them |
| C19 | 13 | No funding statement | add one (e.g. "received no external funding") |
| C20 | 14–15 | Appendix is placed after the references (IEEE puts appendices before) | move `\appendix` before `\bibliography` |
| C21 | 3 | Table I lists the Clinical 2018/2019 sets, but they're never used | add "(not used here)" or drop the rows |
| C22 | 4 | "PyTorch port of a six-layer Keras [27] CNN baseline": whose baseline? | cite the source model |

---

## D. Reference list (as printed in this PDF)

| Ref | Problem | Fix |
|---|---|---|
| [3] Zhang et al., ACS Nano 2024 | Initials wrong. Crossref lists Zhang Y., **Chang K.**, **Ogunlade B.**, **Herndon L.**, Tadesse L. F., **Kirane A. R.**, Dionne J. A. The PDF prints C. Chang, O. Ogunlade, A. Herndon, A. Kirane. | correct the initials; add doi 10.1021/acsnano.4c04282 |
| [14] Zhang et al., Spectroscopy Letters 2020 | The title of the asPLS paper is "Baseline correction for **infrared** spectra using adaptive smoothness parameter penalized least squares method". The PDF says "Raman spectra". | fix the title |
| [17] Deng et al., IEEE JBHI 26(1) 2022 | The authors look wrong. The JBHI paper "Scale-Adaptive Deep Model for Bacterial Raman Spectra Identification" is, as far as I know, by **L. Deng, Y. Zhong, M. Wang, X. Zheng, J. Zhang**. The PDF prints Z. Deng, Q. Zhong, P. Wang, H. Zheng, Z.-M. Zhang. | check on IEEE Xplore and correct |
| [2] Yi et al., Chem Soc Rev 2025 | Previously flagged "not found on Crossref". I believe it exists (54:1453–1551) but couldn't confirm. | verify, add DOI |
| [5] Pan et al., arXiv 2021 | A peer-reviewed version appears to exist (J. Raman Spectrosc., 2022). | cite the journal version if so |
| [19] Paszke et al. | No pages | add pp. 8024–8035 |
| [24] Lin et al., NiN | Cited as arXiv | ICLR 2014 |
| [39] / [43] | "PyTorch Developers" vs "PyTorch Team" | use one name |

All other entries ([1], [4], [6]–[13], [15], [16], [18], [20]–[23], [25]–[38], [40]–[42], [44]–[47]) look correct as printed.

---

## E. Not checked

- The Ho et al. [11] numbers (S13, S14): the Nature page needs a login.
- Whether the GitHub repo is complete. `github.com/hspgit/RAMAN-Effect` returns HTTP 200 (public), but I didn't check that it contains the scripts the paper promises.
- Visual figure quality at print size. The Fig. 5, 6 and 8 tick labels are very small, about 4–5 pt at column width; consider enlarging them.