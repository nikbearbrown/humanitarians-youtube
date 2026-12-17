# Weekly presentation — 2026-12-04

**Project:** Mycroft  
**Project Manager:** Durga Sai Tanmay Sangam  
**Fellow:** Uday S. ([@Udaydsmls](https://github.com/Udaydsmls))  
**Reporting period:** 30 Nov – 4 Dec 2026

- **Deck:** [slides.html](slides.html) (arrow keys, space or click to move; prints one slide per page)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## Week of 30 Nov – 4 Dec

- **Mycroft: `snickerdoodle check` now reports gate tests that cannot fail or cannot pass.**
  Commit [`3afab8c`](https://github.com/Udaydsmls/mycroft/commit/3afab8cc2501d3bcd753e2cb825de00911c149aa)
  on branch `feat/check-gate-tests-that-cannot-fail`. It is one function with one call site,
  and no recipe was edited. All 15 detector cases pass and `verify` passes.
  - It recognises four shapes. Three can never fail: a trailing `|| true`, `find -exec … \;`,
    and a fallback that searches the test's own recipe for a marker the test itself contains.
    One can never pass: an unquoted `[DATE]` placeholder in a path.
  - Run over all 97 recipes, it reports 494 defects. 473 of them are the new gate findings:
    378 cannot fail and 95 cannot pass, spread over 95 of the 97 recipes. That is one defect in
    the shared template copied 95 times, and `check` says so beside the count.
  - It flags both promoted recipes. Neither promotion is revoked, because both sign-offs were
    based on a person checking each gate by hand, not on the tests passing.
  - I wrote a second detector from scratch, in a different language, and it got the same 473
    and the same split. It also found two mistakes. The commit message says defects went from
    15 to 494, but the other finding kinds account for 21, not 15. And the placeholder rule
    searches the whole test, not only the path.
  - Frictional log: [`../frictional-logs/2026-12-01-gate-tests-that-cannot-fail.md`](../frictional-logs/2026-12-01-gate-tests-that-cannot-fail.md)
- **Progress video, Mycroft episode 15: *One Defect, Ninety-Five Times*.**
  [2026-12-01-mycroft-weekly-one-defect-ninety-five-times/](../2026-12-01-mycroft-weekly-one-defect-ninety-five-times/).
  12 beats, ~4:15 (255.26 s measured), voiced by Onyx. It is a sequel to episodes 13 and 14.
- **STEM/AI video: *Compared To What?*** (AI wildfire prediction).
  [2026-12-01-compared-to-what/](../2026-12-01-compared-to-what/).
  11 beats, ~4:37 (276.55 s measured). On the Next Day Wildfire Spread benchmark, the neural
  network scores 28.4 PR-AUC, against 11.5 for persistence. W.I.S.E. goes from F1 0.259 to
  0.539 only when it is given the burn duration and wind direction that actually happened.
- **Pull request for this work:** [nikbearbrown/humanitarians-youtube#478](https://github.com/nikbearbrown/humanitarians-youtube/pull/478)

## Open items

- `snickerdoodle check` is not wired into CI, a hook or `npm run verify`.
- The fix belongs in the shared recipe template, not in 95 separate recipes.
- The `[DATE]` placeholder rule should be limited to paths. A bare `[TODO]` search pattern would
  be wrongly flagged, although no recipe has one today.
- The repository's own `package.json` has a script that ends in `|| true`. This is out of scope
  for the checker, which reads recipes only.

## Video masters

- [Google Drive: this week's rendered videos](https://drive.google.com/drive/folders/1nIzl5Rp7WdEWyj1g_jEcOW-_B7nHYKVo)
