# Chapter 36 — Figures Inventory

**Chapter:** 36. Supportive Care and Palliative Care in Oncology
**Location:** `content/docs/Chapter36/` (repo `medhavi-cancer`)
**Checked:** 2026-12-17, against local `main` @ c88475d, with all remote branches fetched (`origin/development`, `origin/text-edits`, `origin/visual-edits`, `origin/audit2026`, etc.)
**Image files were not opened or viewed.**

## Result: the chapter has no figures

No figure appears in any of the chapter's 7 pages, and none has appeared in any version on any branch.

| Page (meta.json order) | Image tags / Markdown images | "Figure N" captions | Text references to figures |
|---|---|---|---|
| 1_Introduction.mdx | 0 | 0 | 0 |
| 2_Management_of_Cancer_Related_Symptoms.mdx | 0 | 0 | 0 |
| 3_Nutritional_Support.mdx | 0 | 0 | 0 |
| 4_Psychological_and_Social_Support.mdx | 0 | 0 | 0 |
| 5_Palliative_Care_Principles.mdx | 0 | 0 | 0 |
| 6_End_of_Life_Care.mdx | 0 | 0 | 0 |
| 7_Summary.mdx | 0 | 0 | 0 |

### How this was checked
- Searched all Chapter 36 `.mdx` files (case-insensitive) for: `<img`, `![…](…)`, `src=`, `/images/`, `figure`, `fig.`, `diagram`, `illustrat`, `image`, "shown below/above", and JSX components or `import` lines. **Nothing matched.** Other chapters use `<img src="/images/<ch>-<sec>-<n>.jpg" …/>`, so that pattern would have been found if present.
- `public/images/` has no file named `36-*`, `36_*` or `36.*`, and no file whose name contains "palliat" or "supportive". No such file has ever existed in git history either.
- `content/_audit/book-reference.md` (the source-book reference) notes for Chapter 36: "ZERO figures." `content/_audit/chapter-36-audit-log.md` doesn't mention figures or images.

## Per-figure inventory
Not applicable: there are no figures, so there are no figure numbers, image paths, public files, captions, sections or text references to list.

## Flags
| Check | Result |
|---|---|
| Numbering gaps | None (no figures) |
| Duplicate figure numbers | None |
| Text references to figures that don't exist | None: the text never says "Figure 36.x" or "Fig." |
| Figures never referred to in the text | None |
| Repeated / near-duplicate captions | None |
| Missing or stub image files | None (no image references) |

## Possible figure loss in history
**No figures were lost.** Every commit that ever touched `content/docs/Chapter36/` was checked on all branches, with each merge diffed against **both** parents (`git log --all -m -p`). No line containing an image tag, `/images/`, or "Figure/Fig. N" was ever added or removed, and a `git grep` over every past revision of the chapter found none.

### Commits that touched Chapter 36
| Commit | Date | Message | On branches | Figure impact |
|---|---|---|---|---|
| f861e89 | 2025-09-09 | feat: initialize project… | all | Chapter added with no figures |
| 203679a | 2026-02-20 | 2-10-2026_cancer-textbook-updated | all | Text only |
| a313fd1 | 2026-06-28 | audit 36 | all (incl. main) | Text/titles only |
| 50f18e4 | 2026-12-10 | Ch36: correct the WHO analgesic ladder… (36.2) | origin/development, origin/text-edits | Text only |
| 314aed2 | 2026-12-10 | Ch36: source the distress prevalence range (36.4) | origin/development, origin/text-edits | Text only |
| 77244a0 | 2026-12-10 | Ch36: restore the WHO palliative care definition… (36.5) | origin/development, origin/text-edits | Text only |
| efd01fc | 2026-12-10 | Ch36: correct the Medicare hospice eligibility… (36.6) | origin/development, origin/text-edits | Text only |

(The four 2026-12-10 commits are not yet on `main`. `origin/development` differs from `main` in 4 Chapter 36 files, 14 lines added and 14 removed. All of those are text changes with no figure lines.)

### Named merges
- **dba47eb** (2026-07-03, "Merge remote-tracking branch 'origin/audit2026' into development")
  - vs. first parent (e1b0ac5): 8 Chapter 36 files changed, 11 lines added and 9 removed. These are only page-title renumbering (36.1→36.2 … 36.5→36.6, Introduction → "36.1 Introduction to…"), an added `## Introduction` heading, and the rename `7_Conclusion.mdx` → `7_Summary.mdx` with the matching `meta.json` update. No image or figure lines.
  - vs. second parent (610a83c): no Chapter 36 differences.
  - No `public/` image files for Chapter 36 were added or removed.
- **d69fbd8** (2026-09-17, "Merge branch 'development' into visual-edits")
  - vs. both parents: no Chapter 36 differences, and no Chapter 36 image files changed.

### Plain commits that deleted image references
None touched Chapter 36: no deleted line anywhere under `content/` ever referenced `/images/36…` or "Figure 36".

### Files in the chapter folder over time
Only the 7 pages and `meta.json` have ever been there. The one rename was `7_Conclusion.mdx` → `7_Summary.mdx` (98% similar). No page was deleted.

## Conclusion
Chapter 36 has no figures now and has never had any, on any branch. That matches the source book ("ZERO figures"). Nothing is broken, missing, duplicated or orphaned. If figures are wanted for this chapter, that would be new content, not a restoration.
