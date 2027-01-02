# FRICTIONAL: H5, H6, Atlas and N1/N2 results

## 2026-12-16: covers Dec 16 – 22, 2026 (written Dec 31, 2026 and revised Jan 2, 2027 from the repo record)

**Working on:** H5 and H6 results, the Atlas build, sizing and verdicts, and the N1/N2 comparison.

**Where it resisted, and what was done:**
- **Reliability gate.** Four of six Atlas checkpoints missed the 0.8 split-half requirement in early or middle layers. They were recorded as not tested, not as evidence of small effects. The results note calls this a design error that the audit missed.
- **One reversed cell.** 16 of 24 H6 code cells went the predicted way, more than the 12 needed, but one reversed. The registered rule was kept, so the code result is mixed or indeterminate.
- **Opposite direction.** N1 passed in 5 of 9 models where 7 were required, and REAP was worse by more than 1 point in three, one of them borderline. N2 reversed in five. The borderline vetoes and the dependence between N1 and N2 are disclosed.
- **A misleading label.** The verdict code printed "too small" for H3a although 80 of the 92 super-experts had never been run. An audit correction separated the tested family from the untested ones (94092a4).

**Claude's contribution, and review status:** Code and documents were written with Claude, and every project commit this week carries a Claude co-author line. AI audits led to corrections in H5, H6, the Atlas and N1/N2. The decision table and the N1/N2 addendum were approved by the assistant under my delegation. The repo records that I had not reviewed them, or the Atlas deviation list. The repo does not yet record a review by me.

**Now understood:** a checkpoint that cannot rank its experts stably gives no evidence for or against a claim. "Not tested", "too small" and "opposite direction" are different findings and need different wording.

**Still open:** whether the early-layer failures come from small, uniform effects (a likely explanation, not tested). The next Atlas design is not agreed.

Evidence: [H5 results](https://github.com/GeneralMing/moe-causal-atlas/blob/main/H5_RESULTS.md) · [H6 results](https://github.com/GeneralMing/moe-causal-atlas/blob/main/H6_RESULTS.md) · [Atlas results](https://github.com/GeneralMing/moe-causal-atlas/blob/main/ATLAS_RESULTS.md) · [N1/N2 results](https://github.com/GeneralMing/moe-causal-atlas/blob/main/N12_RESULTS.md)
