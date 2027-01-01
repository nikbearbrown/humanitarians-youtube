# FACTCHECK — Shotgun Surgery: When One Concept Hides in Two Places

Gate F. Every claim below is checked against a real, cited source (see
`SOURCES.md`). Status: **RESOLVED — 2027-01-01.**

## 1. The real, already-fixed L1 bug (B02, B04)

**Claim:** `extractKeywords()` and `calculateBasicUrgency()` in mycroft's
`scripts/regulatory-intel/workflow.dev.json` each maintain their own,
independently-written keyword list for the same two concepts ("mentions
enforcement activity", "mentions fraud"), and the lists disagree — the
broad list (enforcement: 7 words — `enforcement`, `penalty`, `fine`,
`violation`, `sanctioned`, `charged`, `settled`; fraud: 6 words — `fraud`,
`misrepresentation`, `ponzi`, `manipulation`, `insider trading`, `scheme`)
sets the authoritative `is_enforcement` column and `fraud` category tag; the
narrower list (enforcement: `enforcement`, `penalty`, `fine` — 3 words;
fraud: `fraud`, `manipulation` — 2 words), hardcoded separately inside
`calculateBasicUrgency()`, only ever bumps the numeric urgency score. 9 of
408 reproducible rows (ids 112, 153, 338, 347, 483, 555, 1008, 1028, 1093)
get a corrected score once consolidated; 0 of 408 change `impact_level`.

**Verification:** confirmed by direct read of
`/Users/pranavijs/mycroft/scripts/regulatory-intel/L1-VERIFICATION.md` this
session (2027-01-01), including the verbatim code excerpts quoted on screen
in B04. Already fixed in the reference source before this video's build
began — reported as historical/already-closed, never as a live bug.
Status: **VERIFIED, direct primary-source read.**

## 2. "Shotgun Surgery" is a named, standard code smell (B03)

**Claim:** Shotgun Surgery is a standard, named code smell: "a single
change that needs to be applied to multiple classes at the same time,"
first featured in Martin Fowler's 1999 book *Refactoring: Improving the
Design of Existing Code*.

**Verification:** Wikipedia's "Code smell" article, fetched live this
session, directly states the term "was popularized by Kent Beck on
WardsWiki in the late 1990s" and that "usage of the term increased after it
was featured in the 1999 book Refactoring... by Martin Fowler," listing
Shotgun Surgery by name with that exact definition. Corroborated
independently by Refactoring.Guru and SourceMaking's catalog entries
(fetched live this session), both of which give the same definition in
near-identical wording and do not attribute it to any other source.
Status: **VERIFIED, two independent live-fetched sources.**

## 3. Divergent Change is Shotgun Surgery's named mirror/opposite smell (B03)

**Claim:** Divergent Change is the "opposite" smell to Shotgun Surgery — one
class is changed repeatedly for many different, unrelated reasons (versus
Shotgun Surgery's one change spread across many classes) — and it can be
Shotgun Surgery's root cause when "overzealous" splitting is applied in
response to it.

**Verification:** Both Refactoring.Guru and SourceMaking's live-fetched
pages for "Shotgun Surgery" state this relationship explicitly and in
matching terms ("resembles Divergent Change" / "actually the opposite
smell"; can follow "overzealous application of Divergent Change").
Status: **VERIFIED, two independent live-fetched sources.**

## 4. The standard remedy: consolidate to one place (B03, B06, B07)

**Claim:** The standard refactoring remedy for Shotgun Surgery is to gather
the scattered behavior into a single class/place (Move Method, Move Field),
creating a new home for it if none fits, and to remove now-emptied classes
via Inline Class — i.e., consolidate to one source of truth and have every
caller reference it, which is exactly L1's actual fix (reusing
`extractKeywords()`'s already-computed result instead of keeping a second,
independent copy inside `calculateBasicUrgency()`).

**Verification:** Refactoring.Guru and SourceMaking both name Move
Method/Move Field and Inline Class as the recommended refactorings for this
exact smell (fetched live this session). The parallel to L1's real fix (see
claim 1/`L1-VERIFICATION.md`'s "The fix" section) was confirmed by direct
re-read of that same primary source.
Status: **VERIFIED.**

## 5. This is a DISTINCT concept from recent prior STEM videos (B01, B03)

**Claim:** Shotgun surgery is specifically about WHERE a single concept's
logic lives in a codebase's structure — a maintainability/code-smell
concept with its own literature — not the same framing as training-serving
skew (feature computation divergence between two ML pipelines), duplicated
policy-enforcement gates, or floor/ceiling effects (a measurement
instrument's own range limits), each the subject of a separate prior
week's STEM video in this series.

**Verification:** internal consistency check against this fellow's own
prior beat sheets (`../2026-12-23-floor-effects/`, and this series' other
prior STEM topics), confirmed by direct read of their metadata/framing
language before writing this video's scenes. Not an external-source claim.
Status: **VERIFIED by direct internal comparison.**

## 6. The real-world/empirical references (B06)

**Claim A:** Olbrich, Cruzes, Basili & Zazworka (ESEM 2009) studied God
Class and Shotgun Surgery across the historical development of two real
open-source systems and found shotgun-surgery-affected classes needed
measurably more maintenance (changed more/differently) than unaffected
classes.

**Verification:** confirmed via WebSearch this session against a DBLP
listing (`conf/esem/OlbrichCBZ09`) giving the full citation (title, venue,
pages, date) and multiple secondary summaries of the finding. The paper's
own PDF was not independently re-fetched in full this session (no open
stable public PDF link was located in the search); the citation and finding
are corroborated by DBLP's bibliographic record and at least one secondary
review that cites the same finding. Flagged honestly: **citation details
VERIFIED via bibliographic record; the paper's own full text was NOT
directly re-read this session.**

**Claim B:** Palomba, Bavota, Di Penta, Oliveto, Poshyvanyk & De Lucia,
"Mining Version Histories for Detecting Code Smells," IEEE TSE vol. 41, no.
5, pp. 462–489, 2015 (DOI 10.1109/TSE.2014.2372760), introduces a tool
(HIST) that detects Shotgun Surgery (and Divergent Change) from co-change
patterns in commit history across 20 real open-source projects, since these
smells are only observable from history, not a single snapshot.

**Verification:** confirmed via WebSearch this session against a direct DOI
and matching author/venue/page citation from multiple independent
repository listings (core.ac.uk, William & Mary ScholarWorks, University of
Salerno IRIS repository). The paper's own full PDF returned HTTP 403 when
fetched directly this session (access-gated); the citation, scope (HIST,
co-change detection, 20 OSS projects, precision/recall from the related 2013
ASE paper), and named smells were corroborated by multiple independent
repository/bibliographic listings rather than the primary PDF itself.
Flagged honestly: **citation details and scope VERIFIED via independent
bibliographic records; the paper's own full PDF could not be fetched this
session (403 Forbidden).**

## 7. The falsifiability demo (B05)

**Claim:** A real, from-scratch, reproducible synthetic demo
(`verification/shotgun_surgery_demo.py`) shows that adding one new real-world
phrasing to a single broad/authoritative keyword list, while leaving a
separately-coded narrower copy untouched, silently diverges the two in
100% of affected synthetic cases with zero crashes (the shotgun-surgery
signature) — versus two unrelated concepts that happen to share a number
today, where changing one correctly requires 0% propagation to the other
(not a smell; a contrast case).

**Verification:** this is this session's own demo, not a third-party
claim. Run directly this session (`python3 -I shotgun_surgery_demo.py`),
output captured verbatim in `verification/demo_output.txt`. Reproducible:
deterministic seed (`20270101`), N=200 per scenario, no external data or
network access. Status: **VERIFIED — real local run, output captured.**

## 8. Verbatim-accuracy check on quoted code (B04)

**Claim:** The code lines shown on screen in B04 (`extractKeywords()`'s
`enforcement` array; `calculateBasicUrgency()`'s narrower
`text.includes(...)` check) are copied verbatim from
`L1-VERIFICATION.md`'s "The bug" section, not paraphrased.

**Verification:** re-read `L1-VERIFICATION.md` directly immediately before
writing `scenes.py`'s B04 class and compared every character shown on
screen against the quoted source block. No discrepancy found (unlike this
fellow's prior `floor-effects` build, which caught and corrected a
variable-naming slip during this same pass — see that video's own
`BUILD-LOG.md`; no equivalent slip found in this build).
Status: **VERIFIED, direct re-read immediately before authoring.**
