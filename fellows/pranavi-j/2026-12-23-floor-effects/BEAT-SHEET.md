# Beat Sheet (APPROVED — Gate P, 2026-12-23): "Floor Effects: When a Measurement's Minimum Erases
the Category Below It"

**Creator:** Sai Pranavi J. | Weekly STEM video (named measurement-science concept explainer,
distinct from the weekly project-update report — a separate, sibling Work video this week covers K1
directly as the project-update/"work" video; see `../2026-12-23-the-tier-that-couldnt-exist/`, not
touched by this build)
**Format:** `ai-explainer`, framework-first teaching structure (same register and beat spine as this
fellow's prior STEM videos, most recently `2026-12-15-training-serving-skew`)
**Phase:** 2 — approved for narration lock / audio generation. Named concept, grounded by one real,
already-fixed example from today plus a real, from-scratch falsifiability demo — see `FACTCHECK.md`.

---

## Premise

**What this covers:** **floor effects** — and their mirror-image counterpart, **ceiling effects** —
a real, named, standard concept in psychometrics, UX research, ML evaluation, and survey design: when
a measurement instrument's minimum (or maximum) possible value is set such that it coincides with or
sits above (below) the boundary of the lowest (highest) meaningful category, so that a whole range of
the underlying thing being measured gets compressed into one bucket and becomes invisible to the
instrument. Opens on a real, already-fixed engineering bug (K1) as a concrete puzzle — a severity
scorer whose "Low" tier was mathematically unreachable, 0 of 411 live rows — names the general term
before resolving the puzzle, maps the real code onto the named mechanism, stress-tests the claim
against a falsifiability case (a merely-rare category is NOT the same thing as a floor effect, backed
by a real, reproducible toy demo), generalizes to three independently-verified real-world examples
across three different domains (standardized testing, clinical outcome scales, AI benchmark
saturation), and closes on a concrete audit task the viewer can run today against any scoring
instrument.

**What this deliberately avoids:** this is not a report of the fellow's own engineering work on a live
incident — K1 was found and fixed by a separate engineering pass today (documented in the sibling Work
video), and this video's hook/worked-example is reported honestly as an already-resolved, historical
example, not as ongoing debugging. This is also a distinct topic from recent prior STEM videos —
explicitly disambiguated below:

- **Not "two things disagree" (training-serving skew, duplicated gates, and similar prior weeks)** —
  those videos taught variants of two independently-computed values drifting apart. THIS video teaches
  **floor effects / ceiling effects** specifically: a NAMED, standard measurement-science term with its
  OWN established vocabulary not used in any of those prior videos — scale attenuation, floor,
  ceiling, benchmark saturation — about a single measurement INSTRUMENT'S OWN RANGE LIMITS, not a
  comparison between two computed values. This video's own framework (B03) is established psychometric
  vocabulary (Wikipedia / Utrecht University), not an invented one.

**Real-world hook/worked-example (named directly, kept strictly honest — an ALREADY-FIXED example from
today, not a live bug report):** this fellow's own reference project's regulatory-intelligence
pipeline (`mycroft`'s Project 29, `scripts/regulatory-intel/workflow.dev.json`, `Keyword Analysis &
Urgency Scoring` node) defines four severity tiers (`Critical`/`High`/`Medium`/`Low`), but `Low` was
mathematically unreachable: `calculateBasicUrgency()` starts every item at a baseline score of 5 and
only ever adds points, so 5 is the minimum possible score; `determineImpactLevel()` buckets `Medium`
as `urgencyScore >= 5` — the floor and the category boundary are the same number. Live, across all 411
rows, the real distribution was Critical 33 / High 98 / Medium 280 / Low 0. The fix (already
committed, 2026-12-23): raise the `Medium` threshold to `>= 6`. Confirmed directly by reading
`K1-VERIFICATION.md` in full before building this video — not assumed from a summary; see
`FACTCHECK.md` and `SOURCES.md`.

**Source status:** named measurement-science concept explainer, every non-obvious real-world claim
verified via live WebSearch/WebFetch against Wikipedia's Floor/Ceiling effect articles, Utrecht
University's Matilda methodology reference, Koedel & Betts' educational-testing paper, Duke CEMMT's
2025-12-24 post by Chad Cook PT PhD FAPTA, and Ott et al.'s 2022 Nature Communications paper (see
`FACTCHECK.md` and `SOURCES.md`), illustrated with one real, reproducible local demo
(`verification/floor_effect_demo.py`) using a small, from-scratch, deterministic synthetic scorer —
not a re-run of the real K1 data, and not a claim about any specific vendor's production pipeline.

---

## Legibility Contract (what's on screen at each claim)

| Beat | Claim spoken | What's shown on screen |
|---|---|---|
| B02 | Four tiers, Low=0 of 411, rare vs. impossible | Live four-tier distribution bar/row card, Low row highlighted, RARE/IMPOSSIBLE tags |
| B03 | Floor effect / ceiling effect, named terms | Two definition cards, sourced citation line beneath |
| B04 | Baseline 5 collides with Medium threshold >=5 | Verbatim real code lines, the two "5"s boxed together |
| B05 | Floor effect (0/100k, proven) vs. merely rare (387/100k, reached) | Two real-demo result panels, side by side (stacked in portrait) |
| B06 | Three real-world examples, cited | Three numbered citation cards (testing / clinical / AI benchmarks) |
| B07 | Audit checklist (min/max, boundary, compare) | 3-item checklist, checked off one at a time |

## Beat spine (10 beats, matching this fellow's established STEM-video act list)

TITLE → EXEC-SUMMARY → HOOK → FRAMEWORK → WORKED-EXAMPLE → FALSIFIABILITY → REAL-WORLD-NOTE →
SCAFFOLDED-TASK → TAKEAWAY → SIGN-OFF — identical act spine to `2026-12-15-training-serving-skew`'s
`beat_sheet.json`, confirmed by direct read before authoring this video.

## Sign-off

Gate P (plan/claims) self-approved 2026-12-23, same one-person-pipeline convention as every prior
episode in this series. Narration reviewed and approved by the fellow before Kokoro `af_bella`
generation (see `README.md`). No `metadata.kind: "fellows"` / `metadata.approvals` schema is used
anywhere in the top-level `beat_sheet.json` — that experiment was retired two weeks prior and never
reintroduced (confirmed by direct read of this fellow's own prior episodes).
