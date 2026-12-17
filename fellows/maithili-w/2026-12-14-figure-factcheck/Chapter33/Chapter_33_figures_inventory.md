# Chapter 33 (Hematologic Malignancies): Figure Inventory

- **Repo:** medhavi-cancer, `content/docs/Chapter33/`
- **Checked on:** 2026-12-16
- **Branch read:** `main` @ `c88475d` (same as `origin/main`). `origin/development` (`109bd5c`) and `origin/text-edits` (`8fa8b89`) are ahead of `main` by ten Ch33 text-edit commits from 2026-12-08. None of those commits changes a figure: all three branches have the same five image paths and figure numbers.
- **Method:** I read the `.mdx` sources and git history. The image files were **not** opened or viewed. To check that each file is a real image, I used file size, the `file` header check and an md5 duplicate check. So I have not confirmed that any caption matches its image.

## Summary

| # | Figure no. | Image path in .mdx | public/ file | Exists | Real image? | File / section |
|---|---|---|---|---|---|---|
| 1 | 33.1.1 | `/images/33-1-1.jpg` | `public/images/33-1-1.jpg` | Yes | Yes: JPEG, 1050×1001, 240,349 B | `33.1_Introduction_to_Hematologic_Malignancies.mdx`: "Introduction" |
| 2 | 33.2.1 | `/images/33-1-3.jpg` | `public/images/33-1-3.jpg` | Yes | Yes: JPEG, 1350×900, 812,830 B | `33.2_Leukemias.mdx`: "33.2.3 Acute Myeloid Leukemia (AML)" |
| 3 | 33.3.1 | `/images/33-2-2.jpg` | `public/images/33-2-2.jpg` | Yes | Yes: JPEG (greyscale, progressive), 900×1123, 237,093 B | `33.3_Lymphomas.mdx`: "33.3.2 Hodgkin Lymphoma" |
| 4 | 33.3.2 | `/images/33-2-4.jpg` | `public/images/33-2-4.jpg` | Yes | Yes: JPEG, 598×447, 108,293 B | `33.3_Lymphomas.mdx`: "33.3.4 Specific NHL Subtypes" (Burkitt Lymphoma) |
| 5 | 33.8.1 | `/images/33-7-1.jpg` | `public/images/33-7-1.jpg` | Yes | Yes: JPEG, 1350×900, 762,356 B | `33.8_Special_Populations.mdx`: "33.8.1 Pediatric Considerations" |

All five md5 hashes are different, so no two figures share the same file. No other Chapter 33 image (`public/images/33-*`) exists or has ever existed in the repo.

## Figure details

### Figure 33.1.1
- **File / line:** `33.1_Introduction_to_Hematologic_Malignancies.mdx`, lines 10–13; section `## Introduction`
- **Image path:** `/images/33-1-1.jpg` → `public/images/33-1-1.jpg` (exists; real JPEG)
- **Alt text:** "Blood Cells (Normal and Leukemia)"
- **Full caption:** **Figure 33.1.1: Blood Cells (Normal and Leukemia):** A two-panel drawing comparing normal blood cells and blood cells with leukemia. Platelets, red blood cells (RBCs), white blood cells (WBCs), plasma (fluid), and blast cells are labeled, illustrating the key differences between healthy blood composition and leukemic blood. *Source: Alan Hoofring (Illustrator) / NIH National Cancer Institute*
- **Text references:** None.

### Figure 33.2.1
- **File / line:** `33.2_Leukemias.mdx`, lines 36–39; section `## 33.2.3 Acute Myeloid Leukemia (AML)`, between "Pathophysiology and Classification" and "Risk Factors and Secondary AML"
- **Image path:** `/images/33-1-3.jpg` → `public/images/33-1-3.jpg` (exists; real JPEG)
- **Alt text:** "Leukemia (AML)"
- **Full caption:** **Figure 33.2.1: Acute Myeloid Leukemia (AML):** Human cells with acute myelocytic leukemia (AML) in the pericardial fluid, shown with an esterase stain at 400x magnification. This histological image demonstrates the characteristic appearance of AML blast cells. *Source: NIH National Cancer Institute*
- **Text references:** None.

### Figure 33.3.1
- **File / line:** `33.3_Lymphomas.mdx`, lines 17–20; section `## 33.3.2 Hodgkin Lymphoma`, after "Epidemiology and Pathological Features"
- **Image path:** `/images/33-2-2.jpg` → `public/images/33-2-2.jpg` (exists; real JPEG, greyscale)
- **Alt text:** "Lymph Nodes Illustration"
- **Full caption:** **Figure 33.3.1: Lymphatic System:** Illustration of the lymphatic system (neck to upper thigh shown), which is part of the body's immune system. Hodgkin's disease is a type of lymphoma. Clusters of lymph nodes are found in the underarm, groin, neck, and abdomen. *Source: NIH National Cancer Institute*
- **Text references:** None.

### Figure 33.3.2
- **File / line:** `33.3_Lymphomas.mdx`, lines 52–55; section `## 33.3.4 Specific NHL Subtypes`, under "Burkitt Lymphoma"
- **Image path:** `/images/33-2-4.jpg` → `public/images/33-2-4.jpg` (exists; real JPEG)
- **Alt text:** "Burkitt Lymphoma"
- **Full caption:** **Figure 33.3.2: Burkitt Lymphoma:** Malignant B-cell lymphocytes seen in Burkitt lymphoma, stained with hematoxylin and eosin (H&E) stain. The characteristic "starry sky" pattern results from interspersed macrophages among the rapidly proliferating tumor cells. *Source: Louis M. Staudt (Photographer) / NIH National Cancer Institute*
- **Text references:** None.

### Figure 33.8.1
- **File / line:** `33.8_Special_Populations.mdx`, lines 14–17; section `## 33.8.1 Pediatric Considerations`, after "Treatment Approaches"
- **Image path:** `/images/33-7-1.jpg` → `public/images/33-7-1.jpg` (exists; real JPEG)
- **Alt text:** "Pediatric Patients Receiving Chemotherapy"
- **Full caption:** **Figure 33.8.1: Pediatric Patients Receiving Chemotherapy:** Two young girls with acute lymphocytic leukemia (ALL) receiving chemotherapy. The girl on the left has an IV tube in the neck, the other girl's IV is in her arm. They are demonstrating some of the procedures and techniques used with chemotherapy in pediatric cancer treatment. *Source: Bill Branson (Photographer) / NIH National Cancer Institute*
- **Text references:** None.

## Flags

### Numbering gaps
- **None.** The chapter numbers figures as Chapter.Section.Number, set in commit `dd05398`. Each section that has figures starts at 1 and runs without gaps: 33.1.1; 33.2.1; 33.3.1, 33.3.2; 33.8.1. Sections 33.4–33.7, 33.9 and 33.10 have no figures. Under this scheme that is not a gap.
- The middle number is the **page/section file** (33.2 = Leukemias), not the subsection heading. For example, Figure 33.2.1 sits under subsection 33.2.3, and Figure 33.3.2 sits under 33.3.4. This follows the scheme, but a reader might confuse the two.

### Duplicate figure numbers
- **None.**

### Text references to figures that don't exist
- **None.** The prose never mentions a figure number. I searched for "Figure", "Fig.", "see figure/below/above", "shown below/above", "illustrat*", "image", "picture" and "diagram". The only matches outside the captions are the word "Illustrator" in the 33.1.1 source line and "illustrating"/"Illustration" inside the captions themselves.

### Figures never referred to in the text
- **All five** (33.1.1, 33.2.1, 33.3.1, 33.3.2, 33.8.1). None is mentioned in the body text. This appears to be the house pattern, but it means no figure has an in-text citation.

### Repeated or near-duplicate captions
- **No repeated or near-duplicate captions.** Each caption describes a different subject.
- Smaller points worth a check:
  - **Alt text and caption title differ for 33.3.1:** alt is "Lymph Nodes Illustration", caption is "Lymphatic System". For 33.2.1, alt is "Leukemia (AML)", caption is "Acute Myeloid Leukemia (AML)".
  - **Terms in captions differ from the chapter text:** 33.2.1 says "acute myelocytic leukemia", while the chapter uses "acute myeloid". 33.8.1 says "acute lymphocytic leukemia", while the chapter uses "acute lymphoblastic". 33.3.1 says "Hodgkin's disease", while the chapter uses "Hodgkin lymphoma".
  - **Interpretive sentences added to captions, not verified against the images (images not viewed):** 33.2.1 says "demonstrates the characteristic appearance of AML blast cells". 33.3.2 says the "starry sky" pattern is shown. 33.1.1 says "blast cells are labeled". Someone needs to check these against the actual images.
- **Duplicated text near a figure (not a caption):** The paragraph just above Figure 33.8.1 ("Children who are suspected of having acute lymphoblastic leukemia should be referred…") is word for word the same as the "Treatment Approaches" paragraph in `33.2_Leukemias.mdx` §33.2.2. This is on `main`. Commit `9ff2eae` ("correct pediatric ALL induction…in 33.8") on `origin/development` edits the 33.8 text.

### Image file names don't match figure numbers
The file names follow an older source numbering and no longer match the figure numbers. This is not broken, but it is easy to confuse:

| Figure | File |
|---|---|
| 33.1.1 | 33-1-1.jpg |
| 33.2.1 | 33-1-3.jpg |
| 33.3.1 | 33-2-2.jpg |
| 33.3.2 | 33-2-4.jpg |
| 33.8.1 | 33-7-1.jpg |

The gaps in file names (33-1-2, 33-2-1, 33-2-3, 33-3-*…33-6-*) do **not** point to lost files. Only these five 33-* images were ever added to the repo, all in `a5cf542` "Add files via upload" (2026-02-26). No 33-* image has ever been deleted.

## Did the chapter lose figures in any merge or commit?

**No. No figure, image reference or image file has been lost from Chapter 33 at any point in the repo's history.**

### Timeline of Chapter 33 figures
| Commit | Date | Event |
|---|---|---|
| `f861e89`, `203679a` | 2025-09-09, 2026-02-20 | Chapter text added. No figures. |
| `a5cf542` | 2026-02-26 | The five images 33-1-1, 33-1-3, 33-2-2, 33-2-4, 33-7-1 uploaded to `public/images/` |
| `0ceb7c7` | 2026-02-26 | Fig 33.1 (33-1-1.jpg) added to Introduction |
| `ceb1ba1` | 2026-02-26 | Fig 33.2 (33-1-3.jpg) added to Leukemias |
| `e846679` | 2026-02-26 | Figs 33.3 (33-2-2.jpg) and 33.4 (33-2-4.jpg) added to Lymphomas |
| `0f1ae49` | 2026-02-26 | Fig 33.5 (33-7-1.jpg) added to Special Populations |
| `fe224d7` "33 audit" | 2026-06-28 | Chapter restructured from 12 files to 10. Removed `10_Future_Directions.mdx` and `11_Clinical_Implications_for_Healthcare_Providers.mdx`, neither of which had figures. All five figures kept. |
| `dd05398` | 2026-08-19 | Renumbering: 33.1→33.1.1, 33.2→33.2.1, 33.3→33.3.1, 33.4→33.3.2, 33.5→33.8.1. Image paths and caption text unchanged. |
| `3da88ba`…`40cb59d` | 2026-12-08 | Ten Ch33 text-edit commits, on `origin/development` and `origin/text-edits` only. None touches a figure. |

### Ordinary commits that deleted an image reference
I searched every non-merge commit on all branches that touches `content/docs/Chapter33`. **No commit ever removed an `<img>`, `src=` or `![…]` line.** The only removed "Figure" lines are the five caption lines in `dd05398`, and each was replaced one-for-one with its renumbered version.

### Merge commits
All 66 merge commits in the repo (all branches) were checked. For each one I compared the set of Ch33 image paths and figure labels in the merge result against each parent.

- **`dba47eb`** (2026-07-03, "Merge remote-tracking branch 'origin/audit2026' into development"): **no loss.** Both parents and the result have the same five image paths and Figures 33.1–33.5. This merge brought in the "33 audit" restructure (17 Ch33 files changed). All figure blocks survived.
- **`d69fbd8`** (2026-09-17, "Merge branch 'development' into visual-edits"): **no loss.** Parent `d3e03d6` had the old labels (33.1–33.5). Parent `a4f51ba` and the result have the new labels (33.1.1…33.8.1). All five image paths are in both parents and in the result. The 5 lines changed against the first parent are just the caption renumbering.
- Three other merges have the same old-to-new label change and **no image-path loss**: `241550a` (PR #42 renumber-all), `7094ac0` (PR #44), and `618b32e` (development into text-edits).
- No merge dropped any `/images/33-*` path.

## Bottom line
Chapter 33 has 5 figures, all present, all real JPEGs, numbered consistently with no gaps or duplicates. None is mentioned in the body text. Nothing was lost in `dba47eb`, `d69fbd8` or any other commit. What needs follow-up:
1. No figure has an in-text citation.
2. Image file names don't match the figure numbers.
3. Alt text and caption terms differ slightly from the chapter text.
4. Interpretive caption sentences need someone to check them against the images.
