# FACTCHECK — latency-is-design

Status: **GATE F — PASS.** Original-topic episode with a wholly hypothetical
illustrative example ("App A" / "App B" — no real named product, no company,
no real screenshot, no statistic presented as a measured real-world number).
The checkable surface is small: one genuine UX/design claim (B02) and the
standing "is this presented as real?" question, which this script already
handles better than most (see note below).

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B00, B01 | The "App A / App B" comparison — two products, identical actual processing time, one shows a blank spinner, one streams the answer | ✓ PASS, low risk | Wholly hypothetical/illustrative. "App A" / "App B" carry no name, category, brand, or screenshot of a real product — nothing for a viewer to mistake for a specific real comparison (lower risk than a named-category example like "two food-delivery apps," which the harness reel had to flag) | None needed. If it's ever renamed to something more concrete (e.g. "a chat app" / "a search app"), re-check this row |
| 2 | B02 | "The compute time never changed. What changed is whether that wait was designed. Perceived speed isn't a hardware limit — it's a design decision" | ✓ PASS (well-established UX principle) | This is standard, uncontroversial HCI/UX doctrine: perceived latency is documented as separable from actual latency — progress indicators, skeleton screens, and streamed/partial responses are known to reduce *perceived* wait time without changing real processing time (the psychology-of-waiting literature, and standard practice in interface design going back decades: e.g. progress bars shown to make identical waits feel shorter). Not a claim about any specific system's actual latency numbers, so no measurement to verify — it's a design-principle claim, and a defensible one | None needed |
| 3 | B03 | "Nobody actually feels milliseconds. What people feel is simpler: are you keeping me informed, or leaving me in the dark?" | ✓ PASS (rhetorical restatement, not a new claim) | Restates row 2's principle in plainer terms for a general audience; doesn't introduce a new factual claim beyond it | — |
| 4 | B04 | "Make the wait feel honest, not empty" | N/A — tagline / synthesis | No new factual content | — |

## Open items blocking Gate F sign-off

None. Row 1 is lower-risk than similar illustrative examples this toolkit
has shipped (no category name attached to "App A/B" at all), and row 2 is
the one substantive claim in the script — it holds at the level of rigor an
`ai-explainer` cut operates at, and doesn't depend on any number, date, or
named source that could be wrong.

## Editorial framing (labeled, no verification needed)

The entire hook/setup (B00–B01) is illustrative narrative device, not a
reported finding or benchmark — present tense, no product name, no company,
no real screenshot, no specific real-world timing claim (the "three seconds"
in B01 is a chosen illustrative number for the demo, not a cited measurement
of any real system). No verbatim quotes are used from any real source.
