# PEDAGOGY — How Fresh Is This? (claude-hai · Vendor Intelligence · ~2.5min)

**Genre:** weekly project update (changelog framing, neutral). Narrator Muskan,
@HumanitariansAI, banner "Vendor Intelligence", dated 2026-12-25. Direct follow-on to the
2026-12-09 auth reel — same project, next ticket. Not a concept explainer; it reports one
shipped change honestly, including what it does **not** fix.

**The ONE idea (throughline/verdict):** a confidence score that reports how **much**
evidence exists but not how **old** it is can read as current when it isn't. Surface the
age right next to the confidence, **fail soft**, and don't let **"visible"** masquerade as
**"fixed."** The transferable catch for the viewer: when you reach for a "freshest" value,
make sure it comes from the **newest** record — not just the most *important* one you
happened to load.

**Scope discipline:** ONE ticket — the freshness banner. The PR's suggested follow-ups
(install the collector cron, run a collection pass, flag thin-coverage on search, eyeball
the banner styling) are **deliberately excluded** so the reel stays one change. The reel
also does not claim the banner's rendered appearance is verified (the PR flags it wasn't).

## Act structure
- B00 ASK (composer) — a 3-month-old brief looked identical to today's; nothing said when
  the data was collected ✓
- B01 THE GAP (grid) — confidence = how much, not how old; 95 days stale now; one vendor at
  175 days / 4 signals ✓
- B02 SHOW THE AGE (versus) — confidence-only vs a freshness banner above it, tiered;
  the "as of that date" line only past 60 days ✓
- B03 ONE QUERY (example) — get_data_freshness: one aggregate query → five tiers, on every
  brief, cached or fresh ✓
- B04 THE DETAILS (grid) — why not frontend-only (importance ≠ recency → understates
  staleness) + fails soft ✓
- B05 VERDICT (artifact) · B06 HANDOFF (date your evidence) · B07 OUTRO ✓
- Body B01–B04 = 4K PIL cards; Claude UI only at B00/B05/B06/B07 (ILLUSTRATE LAW).

## Correctness (DOUBLE-CHECK LAW)
All figures verbatim from the creator's PR — nothing invented.
- **The gap:** confidence layer reports evidence volume, not age; UI stated no collection
  date; a stale brief rendered identically to a fresh one. ✓
- **Live numbers:** newest signal dated 2026-09-25 → every brief **95 days stale**; one
  vendor **175 days / 4 signals**. Verified set: Anthropic 307 / 95d, Scale AI 4 / 175d,
  Otter.ai 0 / no data. (Reel keeps "late September" + 95/175 verbatim; doesn't restate the
  exact calendar date on a card to avoid misreading.) ✓
- **The fix:** `get_data_freshness(company)` — one aggregate query (newest + oldest dates,
  total count, age in days). `freshness` field on `BriefResponse`, on **both** cached and
  freshly generated responses, wrapped so a failed lookup logs a warning and returns null
  (banner hidden) rather than breaking the brief. Frontend: banner **above** the confidence
  banner, reusing `.confidence-banner` classes + one new red tier. ✓
- **Tiers:** ≤7 current / ≤30 recent / ≤60 ageing / >60 stale / 0 "no data collected";
  past 60 days adds "scores reflect the vendor as of that date, not today," **only** in that
  tier. ✓
- **The sharp detail (the teachable one):** it could NOT be frontend-only. `/brief` returns
  `evidence` with dates, so the obvious move is a client-side max — wrong, because
  `get_evidence()` returns the **six most important** signals per dimension, so its newest
  date lags the true newest when the latest signal is low-importance. The banner would
  **understate** staleness — the exact failure it exists to prevent. Hence the separate
  aggregate query. ✓
- **Honest boundary:** this makes staleness **visible**, it does **not** fix it. Data is
  old because collection hasn't run since September; the real fix is the collector schedule,
  still uninstalled. Stated plainly in B05. ✓

## PROOF note (changelog, modest by design)
This is a project update, not a framework explainer — it should score **modestly** (~8/12)
and PASS the gate: honest, figures legible, scope limited to one ticket, the limitation
(visible ≠ fixed) said out loud, and one genuinely transferable catch (importance ≠
recency). It is not trying to teach a reusable framework; it's reporting a change well.

## Narration review (GATE P)
Listen for: is "how much ≠ how old" the hinge (B00/B01)? Are 95 and 175 days said exactly
as the PR gives them (B01)? Is the banner's placement *above* confidence justified, not
decorative (B02)? Is the "importance ≠ recency" trap explained clearly enough that a viewer
feels why the shortcut fails (B04)? Is "visible, not fixed" stated without spin (B05)? Are
the follow-up tickets kept OUT so the reel stays one ticket?

VERDICT: PASS
