# FRICTIONAL — Week14 · Testing the fixes: a pre-registered plan for the hybrid model

Append-only. Add new dated entries at the bottom. Never rewrite an earlier one.

---

## Week ending 2026-12-18 · *written later, on 2026-12-21*

**Working on**
- Taking each untried hybrid feature (F1–F14) in turn: why it should work, what to change in the code, and how to test it so the result stands up (`report.md` L15–23, L66–286).
- A pre-registered run plan to turn last week's post-hoc pilot into a claim (L290–316).

**Tried / expected**
- Starting point: the new fine-tune LR (F1) lifts the hybrid from 66.42 to 77.82%, against the plain CNN's 83.78%. That closes 66% of the gap; **6.0 pp** remain for F2–F14 (L27–36).
- Worked out why F1 matters: the old LR was borrowed from the plain CNN, and most of the hybrid's weights sit behind LayerNorm, where small Adam steps barely move it. 20 epochs × 47 batches = 940 steps runs out of budget (L75–85).
- Wrote a mechanism, a code change, a test and a falsification rule for each feature (L68). Examples:
  - F2: start the tokens small, because the position term begins about 3× the content (L96–107);
  - F3: pre-LayerNorm for stable training without warm-up (L109–120);
  - F4: mean-pool read-out, as every CNN here uses (L122–130);
  - F7: use the plain CNN's trunk as the tokeniser (L169–199);
  - F11 / F12: ensemble with or distil from the plain CNN, which disagrees with the hybrid on 32–36% of test spectra (L237–257).

**Where it resisted → what I did next**
- **Two results aren't in yet.** The `fusion_fix` arm (F2 + F3 + F4 trained together) and the plain CNN + hybrid ensemble check have placeholders where their tables and readings go (L42–62).
- **Every other expected gain is a judgement, not a measurement.** F5–F10 and F12–F14 are untested (L344).
- So **pre-registered the plan** (L294–311):
  - 5 seeds;
  - every LR and setting chosen on fine-tune validation loss, never on test;
  - test scored once per final arm;
  - six stages in order: confirm F1, then hygiene, optimiser, tokeniser, extras, partners.
- **Wrote stop rules** (L313–316):
  - if validation picks 1e-4 for the hybrid, F1 isn't robust and the paper can't use it;
  - if stages 1–3 add under 1 pp, accept a ceiling of about 78% and use the hybrid only as a partner.
- Flagged two traps in the code: `corrupt.py` assumes an ascending 1.5 cm⁻¹ grid while ours is descending at 1.2 cm⁻¹ (L221), and `update_bn` without gradients is AdaBN, which collapses this model (L284).

**Claude / others**
- The report doesn't record who did which part this week. Nothing here is attributed beyond what the report states.

**Understand now / still don't**
- Now: the phase-2 LR must be chosen per architecture. The ResNet was also fine-tuned at the plain CNN's 1e-4, so a 4-run check at {3e-4, 1e-3} would close an obvious reviewer question for the paper (L336).
- Now: a distilled hybrid that beats its teacher, or an ensemble above 83.9%, would be the first result in the repo above the plain CNN from Bacteria-ID-only training (L257, L337).
- Still don't:
  - The `fusion_fix` and ensemble numbers (L52–62).
  - Whether F1 holds on 5 seeds with validation-selected LR. The pilot is post-hoc, with df = 2 (L341–342).
  - Whether a fine-tune LR of 3e-3 overfits the hybrid; it's untested (L94).

**Evidence:** [`report.md`](report.md) · code changes in `src/model.py` (`FusionNet(token_init_std, norm_first, pool)`), `main.py` (`--model-type fusion_fix`), `Amos/hybrid_features/pilot_finetune.py`, `ensemble_check.py` (RAMAN-Effect, branch `amosj`, uncommitted) (L320–329)

### Git Commits

- None yet. The report states the code changes are uncommitted (L3, L320). `main.py` and `src/model.py` are modified and `Amos/hybrid_features/` is untracked.
