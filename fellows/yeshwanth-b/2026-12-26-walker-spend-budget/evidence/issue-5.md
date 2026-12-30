# Issue #5: asset-gen: optional spend budget for paid generation calls

https://github.com/nikbearbrown/walker/issues/5 · opened 2026-12-18T18:33:14Z

---

## Problem

asset-gen calls paid APIs (Gemini, xAI, Tripo3D) on the user's own keys, and the agent decides how many calls to make and how often to retry. Since #4, every charge is recorded in `design/asset-ledger.jsonl`, but nothing limits it. An agent in a retry or "regenerate until it looks right" loop can overspend before anyone notices. A spend cap was raised during the #3 discussion and left out of #4 to keep it small.

## Proposal

An optional budget, set by the person next to their API keys:

    export ASSET_GEN_BUDGET_CENTS=200

- Before each paid call, asset-gen checks spent-so-far (the ledger's total) plus this call's price against the budget. Every command already computes its price before calling the provider, so no new pricing logic is needed.
- If the call fits, it runs as today. If not, it is refused before any network call, so nothing is charged and nothing is written to the ledger:
  `Budget: this call costs 7¢; 195¢ of 200¢ spent, 5¢ left. Ask the user to raise ASSET_GEN_BUDGET_CENTS.`
- `asset_gen.py ledger` adds one line: `Budget: 200¢ · spent 51¢ · left 149¢`.
- `asset-gen/SKILL.md`: when the budget is reached, the agent stops and asks the user; it never raises or works around the budget.

| Case | Behaviour |
|---|---|
| No budget set | Unchanged |
| `resume` | Always allowed (free; completes work already paid for) |
| `rig` | Checked at its full 55¢ |
| `video` | Checked at 5¢ × requested seconds |
| Exactly at the limit | Allowed; refused only if the call would go over |
| Invalid value | Clear error, no call made |

Parallel calls can each pass the check at the same moment, so the overshoot is bounded by the price of the calls in flight (usually a few cents). Documented rather than locked, to keep the code small.

## Scope

`asset_gen.py` (one check, called in the 5 paid commands, plus the ledger line), `ledger.py` (a spent-so-far helper), `asset-gen/SKILL.md` (a few lines). No new dependencies, no GDD changes. Out of scope: per-provider or monthly budgets, reconciling with provider invoices.

## Testing

Offline with simulated providers, as for #4: under, at and over the limit; refused calls never reach the provider and are not recorded; resume with nothing left; rig and video pricing; invalid values; missing ledger; parallel overshoot bound; `publish.sh` for all 6 engine × agent targets; and an end-to-end run where a fresh agent with a small budget is asked for more than it allows, which passes if it stops and asks the user.
