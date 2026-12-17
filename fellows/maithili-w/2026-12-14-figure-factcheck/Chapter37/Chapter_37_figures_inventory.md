# Chapter 37 (Cancer Survivorship): Figures Inventory

- **Repo:** medhavi-cancer, local `main` at `c88475d` (same as `origin/main`), clean working tree
- **Scope:** `content/docs/Chapter37/` (6 `.mdx` files plus `meta.json`) and matching files under `public/`
- **Method:** grep for `<img`, markdown images, `src=`, image extensions, "Figure"/"Fig." and indirect wording ("shown", "illustrated", "see below", "graph", "chart", "diagram"), plus `git log`/`git show`/`git diff` history checks. The image files were not opened or viewed. The "real image" check used `file`, the file size and the git blob only.
- **Date:** 2026-12-17

## 1. Figure list (in order)

The chapter has **one figure**.

### Figure 37.1.1

| Field | Value |
|---|---|
| Figure number as written | `Figure 37.1.1` |
| Image path in .mdx | `/images/37-1.jpg` (`<img src="/images/37-1.jpg" alt="Number of Cancer Survivors in the United States" width="80%"/>`) |
| Matching file under public/ | `public/images/37-1.jpg` |
| Exists? | Yes. Tracked in git (blob `55c610ed`), added in `4dec75d` "Uploading images for Chapter 37" (2026-04-20) |
| Real image or stub? | Real image, not a stub: 75,397 bytes, `file` reports "JPEG image data, Exif standard, baseline, precision 8, 835x654, components 3" |
| Alt text | "Number of Cancer Survivors in the United States" |
| File / section | `content/docs/Chapter37/1_Introduction.mdx` (page "37.1 Introduction to Cancer Survivorship"), section `## Introduction`, lines 13–17, after the third paragraph (NCCS definition of survivorship) |
| Text references to "Figure 37.1.1" | **None.** The only occurrence is the caption itself (line 16) |

**Full caption text (line 16–17, verbatim):**

> **Figure 37.1.1: Number of Cancer Survivors in the United States:** The number of cancer survivors has grown dramatically over the past several decades, a trend that is expected to continue as diagnosis and treatments improve. The number of cancer survivors in the United States is projected to grow to 26.1 million by 2040.
> <small>Source: National Cancer Institute (NCI). Public domain.</small>

No other `<img>`, markdown image, `<Image>`/`<figure>` component or "Figure" caption appears in
`2_Long_Term_Side_Effects_of_Treatment.mdx`, `3_Psychosocial_Challenges_for_Survivors.mdx`,
`4_Rehabilitation_and_Reintegration.mdx`, `5_Quality_of_Life_after_Cancer.mdx` or `6_Summary.mdx`.
The only file under `public/` with "37" in its name is `public/images/37-1.jpg`.

## 2. Checks

| Check | Result |
|---|---|
| Numbering gaps | None. Only figure is 37.1.1, which is the correct first number in section 37.1. Sections 37.2–37.5 and the Summary have no figures. That is a lack of figures, not a numbering gap. |
| Duplicate figure numbers | None |
| Text references to figures that don't exist | None. No "Figure"/"Fig." appears anywhere in the chapter text outside the one caption. No indirect references ("shown below", "see the graph/chart/diagram") either. Where "shown"/"showed" appears (37.4 line 25, 37.5 line 47), it means study results. |
| Figures never referred to in the text | **Figure 37.1.1.** The body text never cites it. |
| Repeated / near-duplicate captions | None (only one caption). The caption repeats its title ("…in the United States:" after the bold title), which is a style point. |
| Image path ↔ file mismatch | None. `/images/37-1.jpg` resolves to `public/images/37-1.jpg`. |
| Orphan Chapter 37 images in public/ | None |

### Things to look at (not structural errors)
- **Caption and body give different projections.** The body (line 7) says US survivors are "projected to reach more than 22.1 million by January 1, 2030". The caption says "26.1 million by 2040". These do not contradict each other, but the 2040 figure appears only in the caption, so a fact-checker should source it.
- **The source credit is generic.** "National Cancer Institute (NCI). Public domain." names no specific NCI page or report, and no year for the data shown.
- **The body never cites the figure.** Something like "(Figure 37.1.1)" could be added after the survivor-count sentence in paragraph 1.

## 3. Git history: were any figures lost?

**Conclusion: Chapter 37 has not lost any figure, image reference or image file in any merge or ordinary commit, on any branch.** It has only ever had one image (`37-1.jpg`) and one figure caption.

### Timeline of the figure
| Commit | Date | What happened |
|---|---|---|
| `203679a` | 2026-02-20 | Chapter 37 text imported (`1_Introduction` … `6_Conclusion`). **No images and no figure wording.** |
| `4dec75d` | 2026-04-20 | `public/images/37-1.jpg` added (the only image file ever committed for Ch37) |
| `0dc2696` | 2026-04-20 | `<img src="/images/37-1.jpg">` and caption "**Figure 37.1**: …" added to `1_Introduction.mdx`, along with the NCI source line |
| `0c68e7e` | 2026-06-28 | "audit 37" on `audit2026`: text edits only. This branch was cut before the image was added, so it never had the figure. |
| `dba47eb` | 2026-07-03 | Merge `origin/audit2026` → development (see below). Figure kept. |
| `dd05398` | 2026-08-19 | Renumbered caption `Figure 37.1` → `Figure 37.1.1` |
| `241550a`, `7094ac0`, `618b32e`, `d69fbd8` | 2026-08 to 2026-09 | Merges that brought in the renumbering (see below). Figure kept. |

### Merge `dba47eb` (Merge remote-tracking branch 'origin/audit2026' into development)
- Parent 1 (`e1b0ac5`, development): has the `<img>` and Figure 37.1 caption.
- Parent 2 (`610a83c`, audit2026): has **no** image or caption, because it branched before `0dc2696`.
- Result: **keeps the `<img>` and caption** (2 matches, same as parent 1). The diff against parent 1 changes text only (7 Ch37 files, +15/−11, including `6_Conclusion.mdx` → `6_Summary.mdx` and `meta.json`). No image line was removed. The image is not lost.

### Merge `d69fbd8` (Merge branch 'development' into visual-edits)
- Both parents have the image and caption.
- The diff against parent 1 is a single line: caption `Figure 37.1` → `Figure 37.1.1` (renumbering from development). `<img>`, file path and source line unchanged. Not lost.

### Every commit that deleted an image/figure line (all branches, merges diffed against each parent)
`git log --all -m -p` over `content/docs/Chapter37` and `public/images/37-*` finds removed lines matching `<img`, `![`, `src=` or `Figure 37` in only five commits: `dd05398`, `241550a`, `7094ac0`, `d69fbd8` and `618b32e`. In every one, the removed line is the old `Figure 37.1:` caption and it is replaced by the identical `Figure 37.1.1:` caption. That is renumbering, not a deletion. No commit removes an `<img>` line, and no commit deletes any `public/images/*37*` file.

### Other branches
- `origin/development` (`109bd5c`, 98 commits ahead of `main`) has the same figure block: `<img src="/images/37-1.jpg">` at line 14 and the `Figure 37.1.1` caption at line 16, with no diff in image or caption lines against `main`. Its Ch37 text edits (e.g. `b248959`, which replaces the global survivor count in 37.1 line 7) do not touch the figure.

## 4. Summary
- 1 figure (Figure 37.1.1, `1_Introduction.mdx`, `/images/37-1.jpg`, which exists and is a real 835×654 JPEG)
- 0 numbering gaps, 0 duplicates, 0 broken references, 0 duplicate captions
- 1 figure never referred to in the text (37.1.1)
- 0 figures lost in history, including `dba47eb` and `d69fbd8`
