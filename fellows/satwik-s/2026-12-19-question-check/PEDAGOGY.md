# PEDAGOGY (GATE P) — The 16 Questions That Did Not Fit (Week 21)

## Learning goal

A viewer who has never debugged a content pipeline should leave able to explain: why one "doesn't fit" count can hide
two unrelated failures; why title-based skip rules break when titles change; and why a correct question can still be
unusable because its **structure** is wrong — two different checks.

## Teaching moves (process-teaching, blended with the result)

1. **Mechanism/split before detail (B01):** separate the 16 into *where* (8) vs *how* (8) before explaining either.
2. **Trace a cause, don't just name it (B02–B03):** old title → rename → the title rule → silently dropped.
3. **Make the stakes concrete with the figure (B04):** the dropped section is the *largest* skipped introduction and
   the base of the roadmap — a title rule removed the foundation.
4. **Two failure modes, side by side (B05–B06):** show the broken storage with **placeholders only**.
5. **Model honest reconciliation (B07):** the reviewer and the pipeline were *both right* about different things
   (content vs structure) — the single most transferable lesson.
6. **End on the reusable rule (B09):** skip rules need a content check; content checks need a structure check beside
   them.

## Honesty / guardrails

- No question wording, options, answers, or matching pairs anywhere; Problem B uses placeholder structure.
- Reviewer unnamed. Fixes **planned, not applied**. Rename **inferred from two copies**. No learning-outcome claim.
- Every figure traces to `question_issues_summary.json`.

## Accessibility

Two-skin palette with role-consistent colour (orange = the missing foundation, slate = the other skipped sections,
crimson = the broken shape, teal = the expected shape / the fixes, gold = "content right, structure wrong"). Each claim
beat holds its figure ≥2s. Serif display + sans labels; high contrast on CREAM.

---

VERDICT: PASS
