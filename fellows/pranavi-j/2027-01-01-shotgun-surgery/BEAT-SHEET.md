# Beat Sheet (APPROVED — Gate P, 2027-01-01): "Shotgun Surgery: When One Concept Hides in Two
Places"

**Creator:** Sai Pranavi J. | Weekly STEM video (named software-engineering code-smell explainer,
distinct from the weekly project-update report — a separate, sibling Work video this week covers L1
directly as the project-update/"work" video; this build does not open or touch that sibling
video's own folder beyond reading the already-public reference doc it's also sourced from.)
**Format:** `ai-explainer`, framework-first teaching structure (same register and beat spine as this
fellow's prior STEM videos, most recently `2026-12-23-floor-effects`)
**Phase:** 2 — approved for narration lock / audio generation. Named concept, grounded by one real,
already-fixed example from today plus a real, from-scratch falsifiability demo — see `FACTCHECK.md`.

---

## Premise

**What this covers:** **shotgun surgery** — and its named mirror case, **divergent change** — a
real, named code smell from Martin Fowler's refactoring literature (*Refactoring: Improving the
Design of Existing Code*, 1999), and the broader DRY / single-source-of-truth principle it
illustrates: when a single concept or business rule is scattered across multiple places in a
codebase, so that one conceptual change requires many small, easy-to-miss edits across different
files/functions, and missing even one of those edits doesn't cause a crash — just a silent, partial
implementation of the intended change. Opens on a real, already-fixed engineering bug (L1) as a
concrete puzzle — two independently-maintained keyword lists for the same two concepts
("enforcement activity", "fraud"), one broad (sets the authoritative tags) and one narrow (only
bumps a score), silently disagreeing on 9 of 408 real rows — names the general term before
resolving the puzzle, maps the real code onto the named mechanism, stress-tests the claim against a
falsifiability case (a genuine instance of the smell vs. two code paths that merely share a number
or word by coincidence, representing unrelated concepts — backed by a real, reproducible toy demo),
generalizes to the smell's own literature (its 1999 catalog origin and remedy, an empirical
maintenance-impact study, and an automated detection-from-history study), and closes on a concrete
audit task the viewer can run today against their own codebase.

**What this deliberately avoids:** this is not a report of the fellow's own engineering work on a
live incident — L1 was found and fixed by a separate engineering pass today (documented in the
sibling Work video), and this video's hook/worked-example is reported honestly as an
already-resolved, historical example, not as ongoing debugging. This is also a distinct topic from
recent prior STEM videos — explicitly disambiguated below:

- **Not "two pipelines disagree" (training-serving skew) or "redundant enforcement points"
  (duplicated gates) or "a measurement instrument's own range limits" (floor/ceiling effects, most
  recently last week)** — those videos each taught a different named mechanism. THIS video teaches
  **shotgun surgery / divergent change** specifically: a NAMED code-smell/maintainability term with
  its OWN established vocabulary (code smells, refactoring, single source of truth) not used in any
  of those prior videos — about WHERE a single concept's logic LIVES in a codebase's structure, not
  a comparison between two computed values or a measurement range. This video's own framework (B03)
  is established refactoring-literature vocabulary (Wikipedia / Refactoring.Guru / SourceMaking),
  not an invented one.

**Real-world hook/worked-example (named directly, kept strictly honest — an ALREADY-FIXED example
from today, not a live bug report):** this fellow's own reference project's regulatory-intelligence
pipeline (`mycroft`, `scripts/regulatory-intel/workflow.dev.json`) needed to know two things about
a piece of text — does it mention enforcement activity, does it mention fraud — and implemented
that single pair of concepts TWICE: once as a broad keyword list (`extractKeywords()`, 7
enforcement words + 6 fraud words) used to set the authoritative `is_enforcement` column and
`fraud` category tag, and once as a narrower, separately-hardcoded keyword list inline inside a
different function (`calculateBasicUrgency()`, 3 enforcement words + 2 fraud words), used only to
decide whether to bump the numeric urgency score. Nobody updated the second list when the first one
was expanded with more real-world phrasings, so the two silently disagreed on 9 of 408 reproducible
rows — a correctly-flagged item's displayed urgency number understated its own severity. The fix
(already committed, 2027-01-01): make `calculateBasicUrgency()` reuse `extractKeywords()`'s
already-computed result instead of keeping its own copy — one list, one source of truth,
structurally unable to diverge again. Confirmed directly by reading `L1-VERIFICATION.md` in full
before building this video — not assumed from a summary; see `FACTCHECK.md` and `SOURCES.md`.

**Source status:** named software-engineering code-smell explainer, every non-obvious claim
verified via live WebSearch/WebFetch against Wikipedia's Code smell article, Refactoring.Guru and
SourceMaking's Shotgun Surgery catalog entries, Olbrich et al.'s ESEM 2009 maintenance-impact study,
and Palomba et al.'s IEEE TSE 2015 history-based detection study (see `FACTCHECK.md` and
`SOURCES.md`), illustrated with one real, reproducible local demo
(`verification/shotgun_surgery_demo.py`) using a small, from-scratch, deterministic synthetic
keyword scorer — not a re-run of the real L1 data, and not a claim about any specific vendor's
production pipeline.

---

## Legibility Contract (what's on screen at each claim)

| Beat | Claim spoken | What's shown on screen |
|---|---|---|
| B02 | Broad list (7+6 words, sets tags) vs. narrow list (3+2 words, sets score), 9/408 rows disagree | Two-list comparison card, narrow rows highlighted, 9/408 tag |
| B03 | Shotgun surgery / divergent change, named terms | Two definition cards, sourced citation line beneath |
| B04 | The broad list and the narrow list, same concept, two places | Verbatim real code lines, both copies boxed together |
| B05 | Shotgun surgery (200/200 diverge) vs. coincidental sharing (0/200 propagate) | Two real-demo result panels, side by side (stacked in portrait) |
| B06 | Fowler 1999 catalog + remedy, maintenance-impact study, detection study, cited | Three numbered citation cards |
| B07 | Audit checklist (pick concept, find copies, consolidate) | 3-item checklist, checked off one at a time |

## Beat spine (10 beats, matching this fellow's established STEM-video act list)

TITLE → EXEC-SUMMARY → HOOK → FRAMEWORK → WORKED-EXAMPLE → FALSIFIABILITY → REAL-WORLD-NOTE →
SCAFFOLDED-TASK → TAKEAWAY → SIGN-OFF — identical act spine to `2026-12-23-floor-effects`'s
`beat_sheet.json`, confirmed by direct read before authoring this video.

## Sign-off

Gate P (plan/claims) self-approved 2027-01-01, same one-person-pipeline convention as every prior
episode in this series. Narration reviewed and approved by the fellow before Kokoro `af_bella`
generation (see `README.md`). No `metadata.kind: "fellows"` / `metadata.approvals` schema is used
anywhere in the top-level `beat_sheet.json` — that experiment was retired previously and never
reintroduced (confirmed by direct read of this fellow's own prior episodes before this build).
