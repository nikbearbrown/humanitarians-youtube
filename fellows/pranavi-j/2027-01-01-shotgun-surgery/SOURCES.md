# SOURCES — Shotgun Surgery: When One Concept Hides in Two Places

Claim-to-source mapping. Every non-obvious claim in this video was checked
against a live, fetched source this session (WebSearch/WebFetch), not
asserted from memory. See `FACTCHECK.md` for the per-claim verification
pass.

## Primary/reference source for the worked example (B02/B04)

- `/Users/pranavijs/mycroft/scripts/regulatory-intel/L1-VERIFICATION.md` —
  read directly this session (2027-01-01). Documents L1: `extractKeywords()`
  and `calculateBasicUrgency()` in `scripts/regulatory-intel/workflow.dev.json`
  each maintain their own, independently-written keyword list for the same
  two concepts ("mentions enforcement activity", "mentions fraud"), and the
  lists disagree — the broad list (7 enforcement words, 6 fraud words) sets
  `is_enforcement`/the `fraud` category tag; the narrower list (3 enforcement
  words, 2 fraud words), hardcoded inside `calculateBasicUrgency()`, only
  ever bumps the urgency score. 9 of 408 reproducible rows (ids 112, 153,
  338, 347, 483, 555, 1008, 1028, 1093) get a corrected `urgency_score` once
  the two are consolidated; 0 of 408 change `impact_level`. Already fixed —
  not a live incident. (`workflow.dev.json` itself was also read directly,
  read-only, to confirm the verbatim code lines quoted in B04.)

## Named-term definition and origin (B03)

- **Wikipedia, "Code smell"** — https://en.wikipedia.org/wiki/Code_smell —
  fetched live this session. States: "Usage of the term increased after it
  was featured in the 1999 book Refactoring: Improving the Design of
  Existing Code by Martin Fowler," and that the term itself "was popularized
  by Kent Beck on WardsWiki in the late 1990s." Lists Shotgun Surgery as an
  application-level smell: "a single change that needs to be applied to
  multiple classes at the same time."
- **Refactoring.Guru, "Shotgun Surgery"** — https://refactoring.guru/smells/shotgun-surgery
  — fetched live this session. Definition: "Shotgun Surgery refers to when a
  single change is made to multiple classes simultaneously." States it
  "resembles Divergent Change" but is "the opposite smell" (Divergent Change
  = many changes hit one class; Shotgun Surgery = one change hits many
  classes), and that it can follow "overzealous application of Divergent
  Change." Recommended treatment: **Move Method** and **Move Field** to
  consolidate scattered behavior into one class (creating a new class if
  none fits), then **Inline Class** to remove classes left nearly empty.
- **SourceMaking, "Shotgun Surgery"** — https://sourcemaking.com/refactoring/smells/shotgun-surgery
  — fetched live this session; corroborates the same definition, the same
  Divergent Change relationship, and the same Move Method/Move Field/Inline
  Class remedy, independently of Refactoring.Guru.
- Martin Fowler, *Refactoring: Improving the Design of Existing Code*
  (Addison-Wesley, 1999), Chapter 3, "Bad Smells in Code" — the original
  catalog entry (page 66 per the first edition's table of contents, found
  via WebSearch of course-reading citations this session). The book itself
  was not re-fetched verbatim this session; its existence, chapter, and page
  location are corroborated independently by the Wikipedia citation above
  and by university course materials indexing the same table of contents.

## Real-world / empirical references (B06)

- Steffen Olbrich, Daniela S. Cruzes, Victor R. Basili, Nico Zazworka, **"The
  Evolution and Impact of Code Smells: A Case Study of Two Open Source
  Systems,"** Proceedings of the 3rd International Symposium on Empirical
  Software Engineering and Measurement (ESEM 2009), Lake Buena Vista, FL,
  Oct 15–16, 2009, pp. 390–400 — confirmed via WebSearch this session
  (DBLP listing `conf/esem/OlbrichCBZ09`). Studies God Class and Shotgun
  Surgery across the historical development of two large open-source
  systems (Apache Lucene and Apache Xerces); finds that classes affected by
  these smells changed more frequently/differently than unaffected classes,
  i.e. measurably more maintenance activity.
- Fabio Palomba, Gabriele Bavota, Massimiliano Di Penta, Rocco Oliveto,
  Denys Poshyvanyk, Andrea De Lucia, **"Mining Version Histories for
  Detecting Code Smells,"** IEEE Transactions on Software Engineering, vol.
  41, no. 5, pp. 462–489, May 2015, DOI 10.1109/TSE.2014.2372760 — confirmed
  via WebSearch this session. Introduces HIST (Historical Information for
  Smell deTection), which detects Divergent Change, Shotgun Surgery, and
  Parallel Inheritance from co-change patterns in a project's commit
  history (these three smells are defined as only observable from history,
  not a single code snapshot). Evaluated on 20 open-source projects in the
  journal version; the related 2013 ASE conference paper reports precision
  61–80% and recall 61–100% for the history-based detectors.

## Not independently verified this session

- The exact page-level wording of Fowler's 1999 first-edition text for
  "Shotgun Surgery" was not re-quoted verbatim from a licensed copy of the
  book this session (only its chapter/page location and existence, via
  secondary/course-reference sources). The definition used on screen is
  sourced to Refactoring.Guru/SourceMaking's catalog entries instead, which
  are themselves independent restatements of Fowler's named smell, not
  Fowler's own sentence.
