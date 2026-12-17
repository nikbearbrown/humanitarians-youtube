# Chapter 22 (Radiation Oncology): figure inventory

- **Repo:** medhavi-cancer, checked read-only on 2026-12-17
- **Working tree:** `main` at `c88475d`, in sync with `origin/main`
- **Also checked:** `origin/development` at `109bd5c`. It carries the 2026-12-10 Ch22 text and fact-check commits (`45cff15` … `1b157fd`), which are not yet on `main`.
- **Scope:** all 6 pages listed in `content/docs/Chapter22/meta.json` (1_Introduction, 2_Principles_of_Radiotherapy_Biological_Effects_on_Cells, 3_Types_of_Radiation_Therapy, 4_Technological_Advances_in_Radiotherapy, 5_Side_Effects_and_Management, 6_Summary)
- **Method:** I searched for `<img`, `![`, `src=`, image file extensions, `Figure` / `Fig.`, capitalised JSX components, and phrases such as "shown below" and "illustrated". I checked image files only with `ls`, `file` and `shasum`. None was opened or viewed.

## Summary

- **The chapter has exactly one figure, Figure 22.3.1.** It is the same on `main` and on `origin/development`: the 5 lines from `<div>` to the caption are byte-identical.
- **The image file is real.** `public/images/21-2-1.jpg` is a 163,333-byte JPEG, 1346×1155, tracked in git (blob `d73ca7a`).
- **Confirmed: `21-2-1.jpg` moved here from the old Chapter 21.** It was first mapped in `1b6bf6e` (2026-04-20, "Mapping images to chapter 21 subsection") into `Chapter21/2_Types_of_Radiation_Therapy.mdx`. The file was then renamed to `Chapter22/3_Types_of_Radiation_Therapy.mdx`, and the figure arrived through merge `dba47eb`. No other chapter uses this image, and no other file in `public/images/` has the same contents.
- **No radiation-oncology figure was lost in any merge or commit.** The old Ch21 radiation chapter had only one figure, and it is here.
- **The old chemotherapy figures left this folder when the chapter was restructured.** Five of the six now live in Chapter 23. The sixth, `22-6-2.jpg` (Radiopharmaceuticals), was deleted with the old Conclusion page. Its exact image (same SHA-1) is used in Chapter 25 as `24-9-5b.jpg` / Figure 25.6. See Merge and history check below.

## Figure inventory

### Figure 22.3.1

| Field | Value |
|---|---|
| Figure number as written | **Figure 22.3.1** |
| Image path in .mdx | `/images/21-2-1.jpg` |
| File under public/ | `public/images/21-2-1.jpg` |
| Exists? | Yes |
| Real image, not a stub? | Yes. `file` reports: JPEG image data, JFIF 1.02, 1346×1155, 3 components; 163,333 bytes. Added in `62a3351` ("Uploading images for chapter 21"). |
| Alt text | "Patient Receiving External Radiation Therapy" |
| File | `content/docs/Chapter22/3_Types_of_Radiation_Therapy.mdx`, lines 21–25 (img on line 22, caption on lines 24–25) |
| Section | **22.3.1 External Beam Radiation Therapy** → "Evolution of External Beam Techniques" → bold sub-heading **"Three-Dimensional Conformal Radiation Therapy (3D-CRT):"**, after the paragraph beginning "The transition from 2D to 3D planning…" and before **"Intensity-Modulated Radiation Therapy (IMRT):"** |
| Text references to "Figure 22.3.1" | **None.** The only place the number appears is the caption itself. No other chapter refers to it either: a repo-wide search for `Figure 22` / `Fig. 22` found nothing outside this caption. |

**Full caption (verbatim):**

> **Figure 22.3.1: Patient Receiving External Radiation Therapy:** External beam radiation therapy comes from a machine that aims radiation at the cancer. EBRT has evolved from simple single-field treatments to sophisticated computer-optimized delivery systems including 3D conformal radiation therapy, intensity-modulated radiation therapy, and volumetric modulated arc therapy.
> <small>Source: NIH Medical Arts, National Cancer Institute. Public domain.</small>

## Flags

| Check | Result |
|---|---|
| Numbering gaps | **None within the scheme.** The chapter has one figure, numbered 22.3.1 (Chapter.Section.Number, first figure in section 22.3). Sections 22.1, 22.2, 22.4, 22.5 and 22.6 have no figures. |
| Duplicate figure numbers | None |
| Text references to figures that don't exist | None. The chapter text never says "Figure"/"Fig." outside the one caption. |
| Figures never referred to in the text | **Figure 22.3.1 is never referred to in the body text.** |
| Repeated or near-duplicate captions | None within the chapter, since there is only one caption. Across the book, no other caption uses this image or this title. |
| Other observations (not errors) | (a) The filename `21-2-1.jpg` still carries the old Chapter 21 numbering. It is cosmetic and the path resolves. (b) The caption describes EBRT in general but sits inside the 3D-CRT sub-block. That is acceptable, since the caption mentions 3D-CRT, IMRT and VMAT. (c) Separate from figures: on `main` the working-tree text of this file still contains mojibake (e.g. `â€”` on line 16). That is fixed on `origin/development` by `45cff15`. The caption lines are unaffected. |

## Merge and history check

### How the figure reached Chapter 22

| Step | Commit | What happened to figures in `content/docs/Chapter22/` |
|---|---|---|
| Radiation figure created (old Ch21) | `1b6bf6e` 2026-04-20 | `<img src="/images/21-2-1.jpg">` added to `Chapter21/2_Types_of_Radiation_Therapy.mdx` under "21.2.1 External Beam Radiation Therapy", captioned **Figure 21.1** |
| Audit restructuring (audit2026 branch) | `859afbd` 2026-06-26, `47dacbd` 2026-06-29 | The new radiation pages in Chapter22 were added **without** the figure: 0 `<img>` at `47dacbd` / `610a83c` |
| **Merge `dba47eb`** 2026-07-03 (audit2026 → development) | parents `e1b0ac5` (development) and `610a83c` (audit2026) | **Gained** the 21-2-1 figure block (+6 lines compared with the audit2026 parent) through the rename of `Chapter21/2_Types_of_Radiation_Therapy.mdx` → `Chapter22/3_Types_of_Radiation_Therapy.mdx`, still captioned "Figure 21.1". Dropped the 6 chemo `<img>` lines, which were moving to Ch23 (see the next table). **No radiation figure lost.** |
| Renumbering | `dd05398` 2026-08-19 | Caption changed from "Figure 21.1" to **"Figure 22.3.1"**. Image line unchanged. |
| **Merge `d69fbd8`** 2026-09-17 (development → visual-edits) | parents `d3e03d6` (visual-edits) and `a4f51ba` (development) | Ch22 at the merge is identical to the development parent. Compared with the visual-edits parent, the only change is that one caption line goes from 21.1 to 22.3.1. **No figure lost.** |
| Text and fact-check commits | `45cff15`, `9846430`, `adea5eb`, `216becf`, `128fec1`, `bafa18b`, `41bc525`, `1b157fd` (2026-12-10, on `origin/development`) | No `<img>` or caption lines added or removed |

### Every merge in the repo, checked automatically

I compared the set of `<img>` lines under `content/docs/Chapter22/` in each of the 66 merge commits (all refs) against the union of its parents. Only four merges differ:

- **`dba47eb`:** gained `21-2-1.jpg`; dropped the 6 chemo images.
- **`1c470bc`** (PR #17), **`64ae43d`** (PR #18) and **`57e9db8`** (PR #23): each drops the same 6 chemo images. This is the restructure propagating to `main`, and the rename `Chapter21/2_Types… → Chapter22/3_Types…` appears in `1c470bc`.

No merge dropped `21-2-1.jpg` or any other radiation image.

### Every ordinary (non-merge) commit touching Chapter22

I scanned `git log --all --no-merges -p` for removed `<img>` lines. Removals appear only in:

- **`859afbd`** ("chapter 22 audit", 2026-06-26): the chemo files were renumbered (lines removed and re-added), and **`22-6-2.jpg` (Radiopharmaceuticals) was removed outright** when `6_Conclusion_and_Clinical_Significance.mdx` was deleted.
- **`47dacbd`** ("audit restructuring", 2026-06-29): removed the remaining 5 chemo image lines from Chapter22 (`22-1-4`, `22-2-3`, `22-2-4`, `22-4-4`, `22-5-4`), as the chemo content left the folder.
- **`900a0a0`** (2026-03-16): removed `22-1-4.jpg`. It was re-added the same day in `7bec301`.

### Where the old chemo-era Chapter 22 figures are now

These belonged to the pre-audit Chapter 22 (Chemotherapy), not to the radiation chapter. I list them because they disappeared from this folder.

| Old fig | Image | Alt / title | Now |
|---|---|---|---|
| 22.1 | `22-1-4.jpg` | Treating Triple-Negative Breast Cancer | `Chapter23/2_Principles_of_Chemotherapy_Mechanism_of_Action.mdx:172` |
| 22.2 | `22-2-3.jpg` | ATR-Induced Damage | `Chapter23/3_Classes_of_Chemotherapeutic_Agents.mdx:218` |
| 22.3 | `22-2-4.jpg` | Taxol Molecule | `Chapter23/3_Classes_of_Chemotherapeutic_Agents.mdx:318` |
| 22.4 | `22-4-4.jpg` | How Adaptive Cancer Therapy Works | `Chapter23/5_Drug_Resistance.mdx:314` |
| 22.5 | `22-5-4.jpg` | Testing for Cardiotoxicity | `Chapter23/6_Side_Effects_and_Supportive_Care.mdx:141` |
| 22.6 | `22-6-2.jpg` | Radiopharmaceuticals | **Not used anywhere.** `public/images/22-6-2.jpg` is now an orphan file (35,134 bytes, real JPEG, 850×638). Its contents are **byte-identical** (SHA-1 `e4c914b5…`) to `public/images/24-9-5b.jpg`, which Chapter 25 uses as **Figure 25.6: Radiopharmaceuticals** (`Chapter25/11_Summary.mdx:120`). |

**Old caption of the deleted figure** (from `cbcf394`, `Chapter22/6_Conclusion_and_Clinical_Significance.mdx`, section 22.6.2 Contemporary Clinical Applications):

> **Figure 22.6: Radiopharmaceuticals:** NCI-supported cancer researchers are developing a new class of drugs called radiopharmaceuticals, which deliver radiation therapy directly and specifically to cancer cells. Radiopharmaceuticals consist of a radioactive molecule, a targeting molecule, and a linker that joins the two.
> <small>Source: National Cancer Institute (NCI)</small>

**Possible improvement:** the current Chapter 22 has a section **22.3.5 Systemic Radioisotope Therapy** (`3_Types_of_Radiation_Therapy.mdx`, line 219 on `main`), and it has no figure. The Radiopharmaceuticals image would fit there topically. However, the same image already appears as Figure 25.6, so reusing it would duplicate a figure across chapters. The editors should decide.

## Conclusion

Chapter 22 has one figure, Figure 22.3.1, backed by a real image (`21-2-1.jpg`, carried over from the old radiation chapter). It is correctly numbered and captioned, with no gaps, duplicates or dangling references. Its only weakness is that the body text never cites it. No radiation-oncology figure was lost in merges `dba47eb` or `d69fbd8`, or in any other commit. The only image dropped from the book in this chapter's history is the chemo-era Radiopharmaceuticals figure (`22-6-2.jpg`), whose identical image survives in Chapter 25.
