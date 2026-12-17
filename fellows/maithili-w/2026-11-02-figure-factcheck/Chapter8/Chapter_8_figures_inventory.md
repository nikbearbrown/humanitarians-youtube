# Chapter 8 (Cancer Etiology): Figures Inventory

- **Repo:** medhavi-cancer, branch `main` @ `84a9122`
- **Scope:** `content/docs/Chapter8/*.mdx` (7 pages, order from `meta.json`)
- **Date:** 2026-11-08

## Summary

- **4 figures** in 2 of 7 pages (`3_Radiation_Carcinogenesis.mdx` and `4_Viral_Carcinogenesis.mdx`). Pages 1, 2, 5, 6 and 7 have none.
- All 4 image files exist under `public/images/`. No broken paths.
- Figures are numbered per page (`8.<page>.<n>`). No gaps or duplicates within that scheme.
- **The text never refers to any figure.** The only "Figure" strings in the chapter are the 4 caption labels. No other chapter refers to a Figure 8.x either.
- No repeated captions. Two near-overlaps are noted below: Figure 8.3.2's caption repeats a sentence from the body text, and 8.4.1 and 8.4.2 both cover HIV.
- **Merge `dba47eb`: no figures lost.** All 4 figures were present before the merge on the development side, and all 4 are in the merge result, with the same image paths and captions. The only change since then is the renumbering from 8.1–8.4 to 8.3.1–8.4.2.

## Figure list (in reading order)

### Figure 8.3.1
| Field | Value |
|---|---|
| Image path in .mdx | `/images/8-2-2.jpg` |
| File under public/ | `public/images/8-2-2.jpg`: **exists** (984,203 bytes) |
| Alt text | Oncogene Activation |
| Location | `3_Radiation_Carcinogenesis.mdx`, lines 31–35. Section **8.3.2 Mechanisms of Radiation Carcinogenesis → DNA Damage** |
| Text references | **None** |

**Caption:** *Figure 8.3.1: Oncogene Activation:* This illustration explains how a normal cell becomes a cancer cell. An oncogene in a normal cell regulates and influences cell growth and division. When a cancer-causing agent affects a cell's DNA and the oncogene is activated, a cancer cell develops. *Source: Illustration by Jane Hurd, National Cancer Institute. Public domain.*

### Figure 8.3.2
| Field | Value |
|---|---|
| Image path in .mdx | `/images/8-2-3.jpg` |
| File under public/ | `public/images/8-2-3.jpg`: **exists** (356,237 bytes) |
| Alt text | Melanoma |
| Location | `3_Radiation_Carcinogenesis.mdx`, lines 53–57. Section **8.3.3 Evidence from Human Studies → UV Radiation and Skin Cancer** |
| Text references | **None** |

**Caption:** *Figure 8.3.2: Melanoma:* Scanning electron micrograph of human melanoma, a type of skin cancer (magnification x130). Solar radiation is an established carcinogen in humans, causing cutaneous malignant melanoma and non-melanocytic skin cancer. *Source: National Cancer Institute. Public domain.*

### Figure 8.4.1
| Field | Value |
|---|---|
| Image path in .mdx | `/images/8-3-1.jpg` |
| File under public/ | `public/images/8-3-1.jpg`: **exists** (208,588 bytes) |
| Alt text | Electron Micrographs of HTLV Family |
| Location | `4_Viral_Carcinogenesis.mdx`, lines 15–19. Section **8.4.1 Overview of Oncogenic Viruses → Major Oncogenic Viruses** |
| Text references | **None** |

**Caption:** *Figure 8.4.1: Electron Micrographs of HTLV Family:* Electron micrographs of the family of retroviruses that reproduce in T-lymphocytes. The first two human retroviruses discovered, HTLV-I and HTLV-II, have been associated with adult T-cell leukemia and hairy cell leukemia respectively. HTLV-III is the AIDS virus, now called HIV-1. Epidemiologic studies show that HTLV-I infection and T-cell malignancy cluster in certain geographic areas and populations. *Source: National Cancer Institute. Public domain.*

### Figure 8.4.2
| Field | Value |
|---|---|
| Image path in .mdx | `/images/8-3-1-2.jpg` |
| File under public/ | `public/images/8-3-1-2.jpg`: **exists** (408,698 bytes) |
| Alt text | HIV infecting a human cell |
| Location | `4_Viral_Carcinogenesis.mdx`, lines 67–71. Section **8.4.4 Other Oncogenic Viruses → Immunosuppression and Viral Carcinogenesis** |
| Text references | **None** |

**Caption:** *Figure 8.4.2: HIV Infecting a Human T Cell:* This human T cell (blue) is under attack by HIV (yellow), the virus that causes AIDS. HIV specifically targets T cells, which play a critical role in the body's immune response. The most common AIDS-related cancers are Kaposi sarcoma, non-Hodgkin lymphoma, and cervical cancer. *Source: Seth Pincus, Elizabeth Fischer, and Austin Athman, National Cancer Institute. Public domain.*

## Flags

### Numbering gaps
- **None within the per-page scheme:** 8.3.1–8.3.2; 8.4.1–8.4.2.
- Pages 8.1, 8.2, 8.5, 8.6 and Summary have no figures. Under per-page numbering that is not a gap, but those pages are text-only.

### Duplicate figure numbers
- **None.**
- Possible ambiguity: figure labels use the same `8.x.y` format as section headings, and they don't line up:

  | Figure | Sits in section |
  |---|---|
  | 8.3.1 | 8.3.2 |
  | 8.3.2 | 8.3.3 |
  | 8.4.1 | 8.4.1 (matches) |
  | 8.4.2 | 8.4.4 |

  A reader could take a figure number for a section number.

### Text references to figures that don't exist
- **None.** The text never refers to any figure, whether by "Figure", "Fig." or a phrase like "see figure", "shown below" or "illustrated above". The words "shown", "above" and "illustrates" do appear, but never about a figure.

### Figures never referred to in the text
- **All 4** (8.3.1, 8.3.2, 8.4.1, 8.4.2).

### Repeated or near-duplicate captions
- **No two captions repeat each other.**
- **Figure 8.3.2's caption repeats the body text.** Its second sentence ("Solar radiation is an established carcinogen in humans, causing cutaneous malignant melanoma and non-melanocytic skin cancer") nearly matches `3_Radiation_Carcinogenesis.mdx` line 51 two lines above it ("…solar radiation is carcinogenic to humans, causing cutaneous malignant melanoma and non-melanocytic skin cancer").
- **8.4.1 and 8.4.2 overlap on topic.** Both cover HIV/AIDS: 8.4.1 says "HTLV-III is the AIDS virus, now called HIV-1", and 8.4.2 is an HIV image. They make different points (the HTLV family vs. HIV attacking T cells and AIDS-related cancers), so this is not a duplicate.
- Minor: the alt text for 8.4.2 ("HIV infecting a human cell") is less specific than the caption title ("…Human T Cell").

### Other observations
- **Image filenames don't match figure numbers.** They are one section behind, which looks like a leftover from an older layout:

  | Figure | File | Originally uploaded as (`ce71760`, 2026-04-08) |
  |---|---|---|
  | 8.3.1 | `8-2-2.jpg` | `8-7-1.jpg` |
  | 8.3.2 | `8-2-3.jpg` | `8-8-1.jpg` |
  | 8.4.1 | `8-3-1.jpg` | `8-13-1.jpg` |
  | 8.4.2 | `8-3-1-2.jpg` | `8-13-2.jpg` |

  This has no effect on rendering. It only matters if someone tries to match figures to files by name. The upload names (`8-7-1`, `8-8-1`, `8-13-x`) were probably figure numbers from a source document, and they were renamed the same day.
- **No `8-2-1` file exists, and none ever did.** The file names start at `8-2-2`, but no `8-2-1.*` was ever committed under `public/images/`, so this is not a lost file.
- **No orphaned images.** `public/images/` holds exactly these four `8-*` files, and all are used. The four deleted `8-*` paths in history (`8-7-1`, `8-8-1`, `8-13-1`, `8-13-2`) were renames to the current files, not removals, and no .mdx ever pointed to them.
- **All 4 figures have a source line** (all NCI, public domain).
- **Points for the content fact-check** (outside inventory scope; noted only):
  - 8.3.1 says "an oncogene in a normal cell regulates… cell growth". Strictly, the normal-cell gene is a *proto-oncogene*. The body text on line 29 does use "proto-oncogenes".
  - 8.4.1 links HTLV-II with "hairy cell leukemia". That link came from a single early case (a T-cell variant) and is not well established, so it is worth checking against the current NCI wording.
  - 8.4.1 is placed under the overview list, which names HTLV-1 and HIV-1, but the chapter has no HTLV subsection.

## Merge dba47eb check

`dba47eb`: "Merge remote-tracking branch 'origin/audit2026' into development" (2026-07-03).
- Parent 1 (`e1b0ac5`, development, 2026-07-03), parent 2 (`610a83c`, audit2026, 2026-06-29), merge base `29776bc`.

| Commit | Figures in Chapter 8 |
|---|---|
| merge base `29776bc` | **0**. No images had been placed in the chapter yet. |
| parent 1 (development) | **4**: "Figure 8.1" Oncogene Activation (`8-2-2.jpg`), "Figure 8.2" Melanoma (`8-2-3.jpg`), "Figure 8.3" HTLV Family (`8-3-1.jpg`), "Figure 8.4" HIV/T cell (`8-3-1-2.jpg`), in `3_Radiation_Carcinogenesis.mdx` and `4_Viral_Carcinogenesis.mdx` |
| parent 2 (audit2026) | **0**. The image commits were never on this branch, and neither were the image files. |
| **merge result `dba47eb`** | **4: same as parent 1**, same paths and captions. 3_Radiation lines 32/34 and 54/56; 4_Viral lines 16/18 and 68/70. |
| current HEAD `84a9122` | 4 (listed above). Same images and captions, renumbered 8.3.1, 8.3.2, 8.4.1, 8.4.2. |

**Conclusion: the merge lost no figures.**
- The figures were added only on the development side: commits `a1a88ad` (Radiation) and `f9c2e0b` (Viral), "Mapping images to chapter 8 subsection", 2026-04-08. The image files came from `ce71760` plus the same-day renames.
- audit2026 never touched them, so the 3-way merge kept them. `git diff 610a83c dba47eb` for Chapter 8 shows only the 12 figure lines in each of the two pages and the four image files being *added*.
- The merge did change text in Chapter 8 (audit edits to pages 1–5 and 7; `7_Conclusion.mdx` renamed to `7_Summary.mdx`). In `6_Multifactorial_Nature_of_Carcinogenesis.mdx` it dropped a trailing "Future Directions and Integration" section with Primary/Secondary Prevention paragraphs. That section had **no figures**, so this was text loss only, not figure loss.
- Only three commits in the whole history ever touched an `<img>` or "Figure 8" line in Chapter 8: `a1a88ad`, `f9c2e0b` (adding them) and `dd05398` (2026-08-19, renumbering to Chapter.Section.Number). No figure has ever been removed.
