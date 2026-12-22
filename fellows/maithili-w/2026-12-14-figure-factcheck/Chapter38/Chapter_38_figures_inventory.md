# Chapter 38 Figure Inventory
**Chapter:** 38. Health Economics and Access to Cancer Care
**Repo:** medhavi-cancer, checked out on `main` at c88475d (clean). Also checked `origin/development` at 109bd5c (2026-12-10).
**Date of check:** 2026-12-17
**Method:** Searched the text with grep and git only. No image files were opened or viewed.

## Result: Chapter 38 has no figures

| Figure # | Image path in .mdx | File under public/ | Exists / real image | Caption | File & section | Text references |
|---|---|---|---|---|---|---|
| none | none | none | n/a | n/a | n/a | n/a |

### Files checked (from meta.json, in page order)
1. `1_Introduction.mdx`: 38.1 Introduction. No images.
2. `2_Drug_Pricing_and_Affordability.mdx`: 38.2. No images.
3. `3_Global_Disparities.mdx`: 38.3. No images.
4. `4_Ethical_and_Policy_Considerations.mdx`: 38.4. No images.
5. `5_Summary.mdx`: 38.5. No images.

Search patterns used (case-insensitive): `<img`, `<Image`, `![`, `.png`, `.jpg`, `.jpeg`, `.svg`, `.webp`, `.gif`, `Figure N`, `Fig. N`, `caption`.
- The only match was a false positive: the word "fight" in 38.3 matched the pattern `fig`.
- Every "figure" in the prose means a number or amount, not an illustration. Examples: "the figure for low- and middle-income…" (38.3/38.5) and "five-figure annual exposure" (38.2).

### public/ assets
- No file in `public/` has a path containing "38". `public/images/` holds 220 files and none start with `38-`. The nearest are `35-1.jpg` and `37-1.jpg`, which belong to other chapters.
- No other chapter refers to "Figure 38.x" or `images/38…`.
- No commit has ever added or deleted `public/images/38*`.

## Flags
| Check | Result |
|---|---|
| Numbering gaps | None (there are no figures) |
| Duplicate figure numbers | None |
| Text references to figures that don't exist | None. No "Figure 38.x" or "Fig." references appear anywhere. |
| Figures never referred to in the text | None |
| Repeated or near-duplicate captions | None |
| Orphan Chapter 38 images in public/ | None |

## Were any figures lost in merges or commits?
**No.** Chapter 38 has never had an image reference in any commit on any branch.

- **Full history:** I ran `git grep` for image and figure patterns over all 8 commits that touched `content/docs/Chapter38` (all branches). Nothing matched. The commits:
  - f861e89 (initial)
  - 203679a
  - ab313dc "audit 38"
  - da7baac, d02f964, 56bf531, cd7ec3c, 9e1883b (Ch38 fact-check edits)

  The `git log -G` hits on f861e89, d02f964 and 56bf531 were all prose. They were "figure" meaning a number, or "fight".
- **dba47eb** (merge of origin/audit2026 into development; on main): changed 6 Ch38 files, with 21 lines added and 19 removed.
  - It renamed `5_Conclusion.mdx` to `5_Summary.mdx` and updated `meta.json`.
  - The text it removed contained no image or figure references.
  - Note: it did remove prose. In 38.4 the "## Future Directions and Sustainability" section and a stray "RECOMMENDATION." label were dropped, and the 38.4 frontmatter title was changed from "38.3". This was text, not figures.
- **d69fbd8** (merge of development into visual-edits; on main): made no changes to Chapter 38 compared with either parent.
- **Every other merge in the repo:** I checked each merge against each of its parents for removed Ch38 lines with image or figure syntax. None were found.
- **Ordinary commits that deleted an image reference:** none for Chapter 38.

## Branch note
`main` (checked out) is behind `origin/development` for Chapter 38. The fact-check commits da7baac through 9e1883b are on development and text-edits but not on main yet, so 5 Ch38 files differ. `origin/development` also contains no figures or image references for Chapter 38.
