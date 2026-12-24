# FACTCHECK — Floor Effects: When a Measurement's Minimum Erases the Category Below It

**Status: RESOLVED — 2026-12-23.** This is a named, standard measurement-science topic explainer, not
a report of a live incident. Every non-obvious real-world claim below was verified by `WebSearch`/
`WebFetch` against a credible source (Wikipedia's Floor effect / Ceiling effect (statistics) articles,
Utrecht University's Matilda measurement-methodology reference, Koedel & Betts' educational-testing
ceiling-effect paper, Duke CEMMT's 2025-12-24 patient-reported-outcomes post by Chad Cook PT PhD
FAPTA, and Ott et al.'s 2022 Nature Communications paper on AI benchmark saturation) rather than
asserted from memory, per this video's build requirement. The ONE real-world hook/worked-example
(B02/B04) names a real, already-fixed bug (K1) from today in a reference project, confirmed by direct
source read. The ONE quantified falsifiability claim (B05) is backed by a real, reproducible local
demo (`verification/floor_effect_demo.py`), captured verbatim in `verification/demo_output.txt`.

## 1. Core definitions — "floor effect" and "ceiling effect" are named, standard terms (B03)

**Claim:** a floor effect is a real, named measurement/statistics term: it occurs when a
data-gathering instrument has a lower limit to the values it can reliably register, and a large share
of respondents/items score at or near that limit, compressing real variation at the bottom into one
indistinguishable bucket. A ceiling effect is the exact mirror case at the top of a scale. Both are
forms of "scale attenuation."

**Status: CONFIRMED against multiple tertiary/secondary references.** Wikipedia's "Floor effect"
article states the definition directly: *"a floor effect (also known as a basement effect) arises
when a data-gathering instrument has a lower limit"* to the values it can specify, illustrated with
the classic example of giving an adult-normed IQ test to preschoolers (most score near the lowest
possible adult-test value, around IQ 40, even though they differ substantially in actual ability —
confirmed by direct WebFetch of `en.wikipedia.org/wiki/Floor_effect`, 2026-12-23). Its sibling article
"Ceiling effect (statistics)" and Utrecht University's Matilda research-methods reference both confirm
floor and ceiling effects are the two named forms of the same "scale-attenuation" problem: scores pile
up at one end of a measure, limiting what it can distinguish, and the effect is a property of the
INSTRUMENT, not merely a fact about the underlying population. Source: `en.wikipedia.org/wiki/
Floor_effect`, `en.wikipedia.org/wiki/Ceiling_effect_(statistics)`, `matilda.fss.uu.nl` (all fetched
2026-12-23; see SOURCES.md). This video presents both terms as established, standard vocabulary —
not as this video-maker's own invented framework.

## 2. The real hook/worked example — mycroft's K1, ALREADY FIXED, as a textbook floor effect (B02, B04)

**Claim:** `mycroft`'s Project 29 regulatory-intelligence pipeline
(`scripts/regulatory-intel/workflow.dev.json`, `Keyword Analysis & Urgency Scoring` node) defines four
severity tiers (`Critical`/`High`/`Medium`/`Low`), but `Low` was mathematically unreachable: live,
across the whole `regulatory_feeds` table (411 rows), the real distribution was Critical 33 / High 98
/ Medium 280 / Low **0**. `calculateBasicUrgency()` starts every item at a baseline `urgencyScore` of
5 and only ever adds points (never subtracts), so 5 is the lowest score any item can get; `determine
ImpactLevel()` then buckets `Medium` as `urgencyScore >= 5` — the floor and the category boundary are
the same number, so an item with zero real signal is already at the score that qualifies it for
`Medium`. The fix (already committed, 2026-12-23): raise the `Medium` threshold to `>= 6`.

**Status — CONFIRMED by direct source read, not assumed from the brief:** read
`K1-VERIFICATION.md` (`/Users/pranavijs/mycroft/scripts/regulatory-intel/K1-VERIFICATION.md`) and
the live `workflow.dev.json` directly, in full, before writing B02/B04. The exact distribution table
(33/98/280/0 of 411), the baseline-score code (`urgencyScore = 5`, additive-only), the
`determineImpactLevel()` threshold chain (`>= 9` Critical, `>= 7` High, `>= 5` Medium, else Low), and
the one-character fix (`>= 5` → `>= 6`) are all taken directly from that file, not paraphrased from a
secondary summary. B02/B04 frame this explicitly as "a real, already-fixed example from today" — never
as a live bug currently open, and never implying the fellow is debugging it live in this video.
`mycroft/` is read-only reference for this entire build; no file inside it was modified. The same
underlying bug is the subject of a SEPARATE sibling Work video this week
(`../2026-12-23-the-tier-that-couldnt-exist/`), which was NOT opened or read as content by this build
(confirmed by directory listing only, to avoid colliding on it) — this video only uses K1 as one
named, already-fixed illustration of the general lesson, teaching the general concept rather than
re-reporting the engineering fix in full detail.

## 3. The falsifiability claim — floor effect vs. merely-rare category (B05)

**Claim:** a genuine floor effect is a STRONGER, algebraically provable claim than "this category is
rare." If a category is merely rare (its condition is an uncommon, data-dependent fact uncorrelated
with the instrument's own minimum), it can still, occasionally, be reached — more data will
eventually populate it. A true floor effect is different: the instrument's own minimum provably
cannot fall below the category boundary, for ANY possible input, so the category is unreachable by
construction, not merely under-sampled.

**Status — CONFIRMED by a real, reproducible local demo, not asserted.**
`verification/floor_effect_demo.py` (seed `20261223`, N=100,000 simulated items per scenario) runs
three scenarios: (A) a synthetic scorer with baseline=5 and a category boundary at score>=5 (floor ==
boundary, the same shape as K1 before its fix) — result: **0 / 100,000** items reach the bottom
category, and a direct exhaustive check over `signal_points` 0–999 confirms **zero counterexamples**,
i.e. the result is proven for every possible input, not just the ones sampled; (B) the same scorer
with the boundary moved to score>=6 (floor < boundary, the same shape as K1's actual one-character
fix) — result: **42,731 / 100,000** items correctly reach the bottom category; (C) a scorer with a
merely-rare, uncorrelated condition (p=0.004 per item, no structural floor at all) — result: **387 /
100,000** items reach the bottom category: uncommon, but demonstrably reachable. This is a separate,
synthetic, from-scratch toy — not a re-run of the real K1 data — built specifically to make the
falsifiability distinction checkable independent of any one real bug. Full real output captured
verbatim in `verification/demo_output.txt` (2026-12-23).

## 4. Real-world examples — standardized testing, clinical outcome scales, AI benchmarks (B06)

**Claim (a): standardized educational testing.** A test that is too easy for its takers produces a
ceiling effect: scores compress/bunch at the top of the scale, making it hard to distinguish or
measure further growth among higher-performing test-takers.

**Status: CONFIRMED against a peer-reviewed/academic source.** Koedel & Betts (Vanderbilt, "Value-
Added Modeling: A Troubling Pick-ime..." ceiling-effects-in-educational-testing working paper, PDF
`200821_KoedelBetts_CeilingTestInstrum1.pdf`, Vanderbilt's CALDER/education-policy hosting) studies
exactly this mechanism — a too-easy test compresses scores at the top ("pressing against the ceiling
of the test rather than spreading across the scale") — and finds teachers' value-added estimates are
only mildly affected across a wide range of ceiling severity, but materially affected once ceiling
conditions approach the severity typical of minimum-competency testing environments. Source:
`cdn.vanderbilt.edu/t2-my/my-prd/wp-content/uploads/sites/584/2012/10/
200821_KoedelBetts_CeilingTestInstrum1.pdf` (fetched/searched 2026-12-23; see SOURCES.md). This video
states the general mechanism (ceiling compression at the top of an easy test) narratively; it does
not quote a specific numeric finding from the paper verbatim on screen.

**Claim (b): clinical patient-reported outcome measures.** Ceiling and floor effects are a named,
recognized problem in patient-reported outcome measures (PROMs) and related scales: when most
patients already score near the best possible value, the instrument can no longer register further
improvement, which can make an effective intervention look falsely ineffective.

**Status: CONFIRMED against a named, dated, attributed source.** Duke University's Center of
Excellence in Manual and Manipulative Therapy (CEMMT) published a post (2025-12-24, authored by Chad
Cook, PT, PhD, FAPTA) titled "When the Numbers Don't Move: Understanding Ceiling Effects, Floor
Effects, and Limited Score Spread in MSK Patient-Reported Outcomes," which states a ceiling effect
occurs "when a large portion of patients score near the top of a scale," and cites a real study of
patient experience in physical/occupational therapy in which **89,205 patients** scored near-perfect
on a patient-experience measure and the Net Promoter Score, and the SS-MECH trial, in which nearly
every participant rated therapeutic alliance very highly, leaving almost no score spread. Source:
`sites.duke.edu/cemmt/2025/12/24/when-the-numbers-dont-move-understanding-ceiling-effects-floor-
effects-and-limited-score-spread-in-msk-patient-reported-outcomes/` (fetched 2026-12-23; see
SOURCES.md). The 89,205-patient figure shown on screen is this post's own cited number, not an
invented statistic.

**Claim (c): AI benchmark saturation.** AI/ML evaluation benchmarks can saturate: as models improve,
scores cluster near the top of the benchmark's achievable range over time, reducing the benchmark's
ability to distinguish real quality differences between models — the same mechanism as a ceiling
effect, applied to an evaluation metric instead of a human-response scale.

**Status: CONFIRMED against a peer-reviewed source, framed generically per the task's own
instruction.** Ott, Barbosa-Silva, Blagec, Brauner & Samwald, "Mapping global dynamics of benchmark
creation and saturation in artificial intelligence" (Nature Communications, 2022) is a real,
peer-reviewed study that tracks how NLP/AI benchmarks trend toward near-saturation over time as the
field's models improve, consistent with ceiling-effect dynamics. Source: `arxiv.org/abs/2203.04592`
/ `pmc.ncbi.nlm.nih.gov/articles/PMC9649641` (fetched 2026-12-23; see SOURCES.md). This video names
the paper and states its general finding (benchmarks trend toward saturation over time) without
naming any specific real model, vendor, or specific benchmark score — per the task's explicit
instruction to keep the ML example generic/qualitative, with no invented statistics. A more recent
(2026) follow-up preprint on benchmark-saturation measurement was also found during this research
pass and is listed in SOURCES.md for further reading, but is not quoted on screen (this video cites
the established, peer-reviewed 2022 paper as its primary ML source).

## 5. Distinctness from prior weeks' STEM videos (explicit disambiguation, per task brief)

**Claim:** this video teaches a DIFFERENT concept from recent prior STEM videos (training-serving
skew, duplicated gates, multi-head models, embedding staleness, singleton state), even though it is
illustrated, in part, by the same reference project (mycroft) prior weeks have also drawn on.

**Status — confirmed by design, stated explicitly in this video's own framing.** Prior weeks' videos
share a "two things disagree" shape (two implementations of one feature/rule drifting apart). THIS
video is specifically about a measurement INSTRUMENT'S OWN RANGE LIMITS distorting what it can
detect — a named term with its own separate literature (psychometrics, survey methodology, test
construction: floor effects, ceiling effects, scale attenuation) — not a comparison between two
computed values. B03's framework beat names floor/ceiling effects as established psychometric
vocabulary, sourced to Wikipedia/Utrecht University, not as this video's own invented framework.

## 6. Verbatim accuracy check (on-screen code quote, B04)

The quoted `calculateBasicUrgency()` lines in B04 (`let score = 5;  // baseline` and
`return Math.min(score, 10);`) are copied verbatim, by direct grep/read, from the real
`jsCode` string in the live `workflow.dev.json`'s `Keyword Analysis & Urgency Scoring` node
(`/Users/pranavijs/mycroft/scripts/regulatory-intel/workflow.dev.json`) — note the real local
variable in this function is `score`, not `urgencyScore`; the function's return value is what
becomes the `urgencyScore` argument one level up, in `determineImpactLevel()`, confirmed by direct
read of the full node source before finalizing this scene (an earlier draft incorrectly used
`urgencyScore` inside `calculateBasicUrgency()` itself — caught and corrected before render; see
`BUILD-LOG.md`). The quoted `determineImpactLevel()` line (`if (urgencyScore >= 5) return
'Medium';` plus its inline annotation) is copied verbatim from `K1-VERIFICATION.md`'s own "The bug"
code block (the pre-fix state), which is itself the source this video cites for that function — the
live, already-fixed `workflow.dev.json` now reads `if (urgencyScore >= 6) return 'Medium';`, matching
the fix described in B04/B05. The 411/33/98/280/0 figures are copied verbatim from
`K1-VERIFICATION.md`'s distribution table. `mycroft/` was read-only reference throughout; nothing
inside it was modified by this build.
