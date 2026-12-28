# Frictional log — Week 8: Documenting Medhavy's LTI Code

## 2026-12-04

Set out to check that the medhavi-hub docs match the code on `main` and `development`. Expected
gaps to be small; `main` was close, but `development` carried 13 LTI routes, 5 of them in no doc,
and 19 environment variables missing from `.env.example`. Wrote `docs/lti-reference.md` and
`docs/configuration-reference.md` (commit 24c74d6) and corrected one re-run warning after a second
check against the code (06b22c5). PR #30 merged into `development` on 2026-12-04
([merge 517a388](https://github.com/Medhavy/medhavi-hub/commit/517a388)). Claude helped read the
routes and draft the docs; I checked each claim against the code. Reading every route surfaced four
issues that need code fixes, starting with `/api/test-canvas-auth`, which needs no login. Still open:
the PR into `main` for the broken-link and deploy-notes fix (cfeb121), and a plan for the code fixes.

## 2026-12-07

Built this film from the commits above with brutalist.art. One tree label wrapped at 4K and was shortened.

<!-- Append your own dated entries below. Never rewrite an earlier entry. -->
