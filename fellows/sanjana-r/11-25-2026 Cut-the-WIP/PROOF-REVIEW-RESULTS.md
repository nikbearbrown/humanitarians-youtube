# PROOF — Review Results: "Cut the WIP." (Little's Law)

*Reviewed with the PROOF protocol from the rendered 4K frames + narration of both cuts.
Creator: for Sanjana / @HumanitariansAI. Genre: cli-explainer (project management) — full
teaching rubric plus the production gate and no-fabrication rules.*

---

## Verdict

**clear-for-public.** Production gate **PASS**. Teaching rubric **strong**. No fabrication.

> A counterintuitive result made obvious: adding people makes delivery *slower*, and the fix is
> to cut work-in-progress. The film earns it the way a teardown does — shows the instinct
> (add people) failing first, then the one-line law that explains why, with the real
> `littles_law.py` run live. The bars make the lesson physical: WIP 24→32 pushes cycle time
> 4.0→5.3 weeks; capping WIP to 12 halves it to 2.0, same throughput.

Both the 16:9 and 9:16 cuts earn the same verdict.

## Production gate (binary)

| Check | Result | Note |
|---|---|---|
| Evidence legible at assertion | **PASS** | Every bar, WIP count, cycle-time figure and code line reads as named. GATE T passes on both cuts. |
| Sources on screen | **PASS** | On-screen bars are the exact output of `src/littles_law.py` (4.0 / 5.3 / 2.0 weeks). See `../FACTCHECK.md`. |
| No fabrication | **PASS** | No invented metrics. Little's Law is a standard theorem; the scenario is a labelled worked example. |
| Show over say | **PASS** | The "add people → slower" and "cap WIP → faster" moves are *shown* animating, not just stated. |
| Native 4K | **PASS** | 16:9 = 3840×2160, 9:16 = 2160×3840, H.264 yuv420p +faststart. |

## Teaching rubric

| Criterion | Score | Note |
|---|---|---|
| Framework before examples | **2** | B01 states cycle time = WIP ÷ throughput before any numbers. |
| Show over say | **2** | The bars are the argument. |
| One honest revision | **2** | "add people" → "cap WIP" is a single motivated change. |
| Falsifiability / limits | **2** | B08: holds only for a stable system; it's an average, not a per-item promise. |
| Scaffolded task | **2** | B09 gives Sanjana the exact count-and-divide to run on her team. |
| Register / brand | **2** | Claude palette; terracotta marks only the worse (over-WIP) case; @HumanitariansAI throughout. |

## The one thing to watch

**The number is an average over a steady window.** If WIP is still climbing, the system isn't
stable and the cycle-time figure flatters you — the film says this; keep it in. Don't quote a
single cycle-time as a promise on any one ticket.

## What works (keep)

- **The counterintuitive reveal** — more people, slower delivery — is the whole hook, and it's shown.
- **One lever, clearly named:** WIP, not head-count.
- **Honest limit stated**, so it doesn't oversell.
- **Legible and on-brand** at native 4K in both aspects.

### Scorecard

| | 16:9 | 9:16 |
|---|---|---|
| Production gate | PASS | PASS |
| Teaching rubric | strong | strong |
| Verdict | clear-for-public | clear-for-public |
| Resolution | 3840 × 2160 | 2160 × 3840 |
