# Feedback: "How Fresh Is This?" — Muskan (@HumanitariansAI), Vendor Intelligence

**Verdict:** clear-for-public. **Teaching 8/12.** Production gate **PASS.**
One line: *A clean, honest changelog reel about one 2-point ticket — it surfaces data
freshness above the confidence banner and, crucially, says out loud that it makes staleness
visible rather than fixing it; it carries one genuinely transferable catch (importance ≠
recency) but, as a project update rather than a framework explainer, it doesn't try to teach
a reusable rubric, so it scores modestly by design.*

## Rubric — does this explainer actually teach?

| Criterion | What it means | This cut |
|---|---|---|
| **Explicit framework** | organizing idea shown as structure *before* examples | **1** — "how much ≠ how old" is a clear organizing line (B01) and B02 frames placement, but this is a changelog, not a framework built up from primitives. |
| **Reusable rubric** | a viewer could apply the axes to a new case | **1** — B06 gives two real diagnostic questions (does the UI show data age? does "freshest" come from the newest record or just the most important one loaded?), but it's a checklist, not a transferable model. |
| **Worked example** | one case walked through the framework | **2** — B03 walks the actual mechanism (get_data_freshness → one aggregate query → five tiers → on every brief), with the real tier boundaries. |
| **Falsifiability / edge case** | stress-tested against a boundary | **2** — B04 names the trap that breaks the obvious shortcut (get_evidence returns the six most *important* signals, so a client-side max understates age) and B05 states the honest limit: visible ≠ fixed. |
| **Active task** | CTA requires structured *doing* | **1** — B06 asks the viewer to audit one of their own scores; concrete but light (no build step). |
| **Friction** | viewer must resolve a tension | **1** — the "importance ≠ recency" reveal (B04) is a genuine double-take; the rest is reported rather than argued. |

**Total: 8 / 12** (ship bar is 8). Modest on purpose — this is a project update.

## Production gate (binary)
- **Evidence legible at assertion** — **PASS.** The four gap facts (B01), the above/below
  placement and tiers (B02), the query→tiers flow (B03), the four engineering details (B04),
  and all four verdict lines are on screen and legible in both cuts. Figures (95 days, 175
  days / 4 signals, six most important, five tiers) render correctly, including `≤`, `>`,
  `→`, `≠`.
- **Sources on screen** — **PASS (self-reported change).** This is the creator reporting
  her own shipped ticket; all figures are verbatim from the PR (verified in PEDAGOGY). No
  external citation needed.
- **Side-by-side at comparison** — **PASS.** B02 (confidence-only vs freshness banner)
  shows both columns together, accent on the freshness side.

Gate: **PASS.**

## The one thing that keeps it honest
B05 refuses to oversell: "this makes staleness visible, not fixed … every brief is 95 days
stale because collection hasn't run since September." A lesser update would have implied the
problem was solved. Naming the real fix (the uninstalled collector schedule) as *out of
scope* is the integrity move.

## Do X next (optional)
1. **[SCOPE — intentional]** The follow-up tickets (install collector cron, run a collection
   pass, flag thin-coverage on search, eyeball the banner styling) are deliberately **out**
   of this reel. If you want, they're a natural next update — especially "run a collection
   pass," which would turn the 95-day number green and make a satisfying before/after.
2. **[CAVEAT]** The PR notes the banner's rendered appearance wasn't verified by eye (macOS
   blocked the preview tooling under `Documents`). The reel correctly does not claim it looks
   right — just that it ships. Worth an in-person eyeball before calling it done.

## What works (keep)
- **Placement as argument.** "Above the confidence banner, because staleness qualifies the
  scores below it" — the layout decision *is* the point, and B02 makes it.
- **The importance-≠-recency trap (B04).** The best 15 seconds: why the obvious frontend
  shortcut would understate staleness — the exact failure the feature exists to prevent.
- **Honest boundary (B05).** Visible ≠ fixed, stated plainly.
- **Scope discipline.** One 2-point ticket, follow-ups left out, no overclaiming.
- House fidelity: cream/ink/terracotta, EB Garamond, one accent per beat, legible 4K.
