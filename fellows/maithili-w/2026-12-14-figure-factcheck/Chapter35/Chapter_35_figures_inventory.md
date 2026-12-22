# Chapter 35 — Figures Inventory

**Chapter:** 35. Rare and Orphan Cancers (`content/docs/Chapter35/`)
**Checked against:** local `main` at `c88475d` (working tree clean). Local remote-tracking refs were also checked (`origin/development` at `109bd5c`, 2026-12-10). No `git fetch` was run, so remote refs may be out of date.
**Method:** Searched every `.mdx` file in the chapter for `<img>`, Markdown images (`![...]`), `/images/` paths, `src=` attributes, and "Figure"/"Fig." followed by a number. Checked image files with `file`, byte size and git metadata only. No image was opened or viewed.
**Date:** 2026-12-17

---

## 1. Summary

| Item | Result |
|---|---|
| Figures in chapter | **1** |
| Image files missing | 0 |
| Stub or placeholder images | 0 |
| Numbering gaps | None (within the Chapter.Section.Number scheme) |
| Duplicate figure numbers | None on `main`. **On `origin/development` the caption text repeats itself** (see §4.5) |
| Text references to figures that don't exist | None |
| Figures never referred to in the text | **1** (Figure 35.2.1) |
| Repeated or near-duplicate captions | None on `main`. Doubled caption on `origin/development` (see §4.5) |
| Figures lost in merges (incl. `dba47eb`, `d69fbd8`) | **None** |
| Figures lost in ordinary commits | **None** |

Sections 35.1, 35.3, 35.4, 35.5, 35.6 and 35.7 have no figures.

---

## 2. Figure list (in order)

### Figure 35.2.1

| Field | Value |
|---|---|
| Figure number as written | `Figure 35.2.1` (bold, in the caption `<strong>`) |
| Image path in .mdx | `/images/35-1.jpg` (`<img src="/images/35-1.jpg" alt="Soft Tissue Sarcoma" width="80%"/>`) |
| Matching file under public/ | `public/images/35-1.jpg` |
| Exists? | Yes. Tracked in git (blob `68f31d24`), not in Git LFS |
| Real image or stub? | **Real image.** `file`: JPEG, JFIF 1.01, baseline, 3 components, **720 × 588 px**, **36,081 bytes**. Not a stub, LFS pointer or zero-byte file |
| File location | `content/docs/Chapter35/35.2_Sarcomas.mdx`, lines 11–15 |
| Section | 35.2 Sarcomas → `## Introduction and Classification`, after the paragraph "Sarcomas are broadly classified into two major categories…" and just before `## Bone Sarcomas` |
| Alt text | "Soft Tissue Sarcoma" |
| Text references to this figure number | **None.** No sentence in the chapter mentions "Figure 35.2.1", "Fig. 35.2.1", or the old number "Figure 35.1" |

**Full caption text (on `main`):**

> **Figure 35.2.1: Soft Tissue Sarcoma:** Drawing showing different types of tissue in the body where soft tissue sarcomas form, including the lymph vessels, blood vessels, fat, muscles, tendons, ligaments, cartilage, and nerves. Soft tissue sarcomas are rare, accounting for approximately 1% of all cancer incidence.
> Source: Illustration by Terese Winslow, National Cancer Institute. U.S. Government has reuse rights.

Note: the last sentence of the caption ("approximately 1% of all cancer incidence") repeats a claim already made in the body text at 35.2 line 7.

---

## 3. Cross-reference checks

### 3.1 Numbering gaps
None. The chapter uses `Chapter.Section.Number`, and its only figure is 35.2.1, the first figure in section 35.2. No other section has figures, so nothing is skipped.

### 3.2 Duplicate figure numbers
None on `main`. On `origin/development` the label "Figure 35.2.1" appears twice inside the same caption (§4.5). This is still one figure, not two.

### 3.3 Text references to figures that don't exist
None. The chapter text never refers to a figure by number. Every match for "figures" in the chapter and its commit messages means statistics ("survival figures" etc.), not illustrations.

### 3.4 Figures never referred to in the text
- **Figure 35.2.1**: the body text never mentions it.

### 3.5 Repeated or near-duplicate captions
None on `main` (there is only one caption). See §4.5 for the doubled caption on `origin/development`.

### 3.6 Image file use
- `public/images/35-1.jpg` is the only Chapter 35 image under `public/` (searched for `35-*`, `35_*`, `ch35*`).
- No Chapter 35 image file exists in `public/` without being used, and no image path points to a missing file.

---

## 4. Git history: were any figures lost?

### 4.1 How the figure got here
| Commit | Date | Author | Change |
|---|---|---|---|
| `f861e89` / `203679a` | 2025-09-09 / 2026-02-20 | — | Chapter 35 files exist (`1_Introduction.mdx` … `7_Conclusion.mdx`). **No images or figure captions** |
| `d41e81e` | 2026-04-20 | risa-samanta | "Uploading images for Chapter 35": adds `public/images/35-1.jpg` (36,081 bytes). **This was the only image ever uploaded for this chapter** |
| `ee3cb52` | 2026-04-20 | risa-samanta | "Mapping images to chapter 35 subsection": adds the `<img>` block and caption to `2_Sarcomas.mdx` as **"Figure 35.1"** |
| `60972ed` | 2026-06-28 | Evin Gultepe | "audit chapter 35": renames files to `35.x_*.mdx`. The figure block is unchanged |
| `dd05398` | 2026-08-19 | risa-samanta | Renumbers the caption from "Figure 35.1" to **"Figure 35.2.1"**. The only change is that label (one line removed, one added) |

### 4.2 Merge `dba47eb` (2026-07-03, "Merge remote-tracking branch 'origin/audit2026' into development")
- Parent 1 `e1b0ac5`: Figure 35.1, `/images/35-1.jpg`
- Parent 2 `610a83c` (audit2026): no figure (that branch started before the image was added)
- Result: Figure 35.1 and `/images/35-1.jpg` kept
- **No loss.** The merge brought in the audit2026 file renames and kept the figure block.

### 4.3 Merge `d69fbd8` (2026-09-17, "Merge branch 'development' into visual-edits")
- Parent 1 `d3e03d6`: Figure 35.1, `/images/35-1.jpg`
- Parent 2 `a4f51ba`: Figure 35.2.1, `/images/35-1.jpg`
- Result: Figure 35.2.1 and `/images/35-1.jpg` kept
- Compared with parent 1, the only change to Chapter 35 is the renumbered caption line. **No loss.**

### 4.4 Every other merge that touched Chapter 35
For each merge, the image refs and figure labels in the result were compared with both parents. None of them dropped a figure:

| Merge | Date | Result keeps the figure? |
|---|---|---|
| `7aadea4` PR #2 | 2026-04-28 | Yes (35.1) |
| `bddb79e` PR #3 | 2026-04-28 | Yes (35.1) |
| `8bc336b` main→development | 2026-07-02 | Yes (35.1) |
| `dba47eb` audit2026 | 2026-07-03 | Yes (35.1) |
| `1c470bc` PR #17 | 2026-07-09 | Yes (35.1) |
| `64ae43d` PR #18 | 2026-07-09 | Yes (35.1) |
| `57e9db8` PR #23 | 2026-07-15 | Yes (35.1) |
| `241550a` PR #42 renumber-all | 2026-08-19 | Yes (35.2.1) |
| `7094ac0` PR #44 | 2026-08-20 | Yes (35.2.1) |
| `d69fbd8` development→visual-edits | 2026-09-17 | Yes (35.2.1) |
| `618b32e` development→text-edits | 2026-09-30 | Yes (35.2.1) |
| `109bd5c` PR #58 text-edits (origin/development only) | 2026-12-10 | Yes, but with the doubled caption (§4.5) |

### 4.5 Ordinary commits that deleted an image or caption line
Every non-merge commit touching `content/docs/Chapter35/` on any ref was checked for removed `<img>`, `/images/` or "Figure 35" lines:

- **No commit ever removed an `<img>` tag or `/images/` path.** No image file under `public/images/35*` was ever deleted or renamed.
- `dd05398` removed and re-added the caption line only to renumber it (35.1 → 35.2.1). Not a loss.
- **`d3f333d`** (2026-12-10, khennyG, "Ch35: correct the sarcoma incidence…", **on `origin/development` / `origin/text-edits`, not on `main`**) rewrote the caption line, and the new version **pastes the caption text in twice**:

  > **Figure 35.2.1: Soft Tissue Sarcoma:** Drawing showing different types of tissue in the body where soft tissue sarcomas form, including the lymph vessels, blood vessels, fat, muscles, tendons, ligaments, cartilage, and nerves. - *Figure 35.2.1: Soft Tissue Sarcoma:* Drawing showing different types of tissue in the body where soft tissue sarcomas form, including the lymph vessels, blood vessels, fat, muscles, tendons, ligaments, cartilage, and nerves. Soft tissue sarcomas are rare, accounting for about 0.7% of new cancer diagnoses in the United States.

  The image and the figure were kept, but the caption now has a repeated label ("- *Figure 35.2.1: …*") and repeated description. It looks like a leftover from a fact-check edit. The statistic also changed from "approximately 1% of all cancer incidence" to "about 0.7% of new cancer diagnoses in the United States". **This should be cleaned up before `development` is promoted to `main`.**

### 4.6 Conclusion on lost figures
Chapter 35 has only ever had **one** image (`35-1.jpg`) and **one** figure. It is present on every branch checked, and **no merge (including `dba47eb` and `d69fbd8`) or ordinary commit lost it.** The only problem in its history is the doubled caption that `d3f333d` added on `origin/development`.

---

## 5. Action items
1. **Fix the doubled caption** on `origin/development` (from `d3f333d`, in `35.2_Sarcomas.mdx`). Keep one label and one description, and choose which statistic to keep (0.7% of new US diagnoses vs ~1% of all cancer incidence) to match the body text.
2. **Optional:** add a mention of Figure 35.2.1 in the 35.2 body text (e.g., "…soft tissue sarcomas (Figure 35.2.1)"), since nothing in the text points to it now.
3. **Optional:** the chapter has only one figure across six content sections. 35.3–35.6 (thymic tumors, GTD, ACC, peritoneal cancers) have no illustrations.
