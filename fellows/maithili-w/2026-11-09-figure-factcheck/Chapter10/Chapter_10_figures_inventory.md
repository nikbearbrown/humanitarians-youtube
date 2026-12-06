# Chapter 10 — Figures Inventory

- **Chapter:** 10. Apoptosis and Programmed Cell Death in Cancer (`content/docs/Chapter10/`)
- **Repo:** medhavi-cancer, branch `main` @ `84a9122`
- **Generated:** 2026-11-09
- **Files scanned (meta.json order):** 1_Introduction, 2_Pathways_of_Apoptosis_Intrinsic_and_Extrinsic, 3_Evasion_of_Apoptosis_by_Cancer_Cells, 4_Therapeutic_Targeting_of_Apoptosis, 5_Summary
- **Search patterns:** `<img`, `![…]` (Markdown images), `<video>`/`<source>`/`src=`, `Figure`/`Fig.`/`Video` (case-insensitive), image file paths (`/images/10-*`, `/videos/10-*`).

**Total figures: 2** (plus **1 video**, listed separately because it uses its own "Video" numbering)

---

## Figure list

### Figure 10.3.1

| Field | Value |
|---|---|
| Figure number as written | `Figure 10.3.1` |
| Image path in .mdx | `/images/10-2-2.jpg` |
| Matching file under public/ | `public/images/10-2-2.jpg` — **exists** (JPEG, 960×540, ~50 KB) |
| Alt text | `What Are Tumor Suppressor Genes?` |
| File | `content/docs/Chapter10/3_Evasion_of_Apoptosis_by_Cancer_Cells.mdx` (image line 30, caption lines 32–33) |
| Section | 10.3 Evasion of Apoptosis by Cancer Cells › **10.3.2 p53 Mutations and Apoptosis Evasion** |
| References to it in the chapter text | **None** |

**Full caption text:**

> **Figure 10.3.1: What Are Tumor Suppressor Genes?:** In normal cells, tumor suppressor genes prevent cancer by slowing or stopping cell growth. DNA changes that inactivate tumor suppressor genes can lead to uncontrolled cell growth and cancer.
> Source: National Cancer Institute (NCI)

### Figure 10.4.1

| Field | Value |
|---|---|
| Figure number as written | `Figure 10.4.1` |
| Image path in .mdx | `/images/10-3.jpg` |
| Matching file under public/ | `public/images/10-3.jpg` — **exists** (JPEG, 1875×1500, ~297 KB) |
| Alt text | `Lung Cancer Autophagy` |
| File | `content/docs/Chapter10/4_Therapeutic_Targeting_of_Apoptosis.mdx` (image line 8, caption lines 10–11) |
| Section | 10.4 Therapeutic Targeting of Apoptosis › section intro, before **10.4.1 BCL-2 Inhibitors and BH3 Mimetics** |
| References to it in the chapter text | **None** |

**Full caption text:**

> **Figure 10.4.1: Lung Cancer Autophagy:** Autophagy represents a cell's response to chemotherapy and radiation that may be one component of resistance to therapy. H460 non-small cell lung cancer cells were exposed to the antitumor drug etoposide, showing acidic autophagic vacuoles that are extranuclear.
> Source: David A. Gewirtz and Tareq Saleh / NIH National Cancer Institute

### Video 10.4.1 (not a figure; included for completeness)

| Field | Value |
|---|---|
| Number as written | `Video 10.4.1` |
| Media paths in .mdx | `/videos/10-4-4.mp4` (video), `/videos/10-4-4.vtt` (captions track) |
| Matching files under public/ | `public/videos/10-4-4.mp4` — **exists** (~8.0 MB); `public/videos/10-4-4.vtt` — **exists** (~1.5 KB) |
| File | `content/docs/Chapter10/4_Therapeutic_Targeting_of_Apoptosis.mdx` (video lines 47–52, caption line 53) |
| Section | 10.4 › **10.4.4 p53 Restoration Strategies** (end of section) |
| References to it in the chapter text | **None** |

**Full caption text:**

> **Video 10.4.1: Therapeutic Targeting Map — Four Apoptosis Intervention Points**

(No description sentence and no source line, unlike the two figures.)

---

## Checks

| Check | Result |
|---|---|
| Numbering gaps | None within the convention (Chapter.Section.Number): 10.3.1 is the first figure in 10.3, 10.4.1 the first in 10.4. Sections 10.1, 10.2 and 10.5 have no figures. **But see the merge check: 10.2 used to have two figures that were lost.** |
| Duplicate figure numbers | None. (Video 10.4.1 and Figure 10.4.1 share the digits but are in separate Figure/Video series.) |
| Text references to figures that don't exist | None. The body text never mentions "Figure", "Fig." or "Video" outside the captions. |
| Figures never referred to in the text | **All of them: Figure 10.3.1, Figure 10.4.1 and Video 10.4.1.** |
| Repeated / near-duplicate captions | None. The two captions and the video title are all different. |
| Missing image files | None. Every path used in the .mdx exists under `public/`. |
| Unused Chapter 10 images in public/ | **2:** `public/images/10-1-1.png` (1024×1024) and `public/images/10-1-2.png` (2048×2048). These are the two figures lost in merge dba47eb (see below). |
| References from other chapters | None. No `.mdx` outside Chapter 10 mentions `Figure 10.x`, `Video 10.x` or any `10-*` image/video file. |

### Other observations (not errors as such)

1. **Filenames don't match figure numbers:** `10-2-2.jpg` is Figure 10.3.1, `10-3.jpg` is Figure 10.4.1, and `10-4-4.mp4` is Video 10.4.1. The filenames come from older section numbering (the chapter's sections moved up by one when the audit2026 branch added an Introduction as 10.1). They still render correctly.
2. **Both figure captions have two colons** ("Figure 10.3.1: What Are Tumor Suppressor Genes?:" and "Figure 10.4.1: Lung Cancer Autophagy:"). Check this against the house caption style.
3. **Figure 10.3.1 is generic for where it sits.** It explains tumor suppressor genes in general and doesn't mention p53 or apoptosis, even though it sits in 10.3.2 (p53 and apoptosis evasion).
4. **Figure 10.4.1 is about autophagy,** which the chapter text never discusses. It sits in the 10.4 intro, which is about apoptosis-based therapy.
5. **`public/images/10-1-2.png` is actually a JPEG file** (the `file` command reports JFIF data) with a `.png` extension. Browsers usually render it anyway, but rename it or convert it to PNG if the figure is restored.
6. **Numbering history:** commit `dd05398` (2026-08-19, "Renumber figures, videos and tables to Chapter.Section.Number format") renamed Figure 10.1 → 10.3.1, Figure 10.2 → 10.4.1, and Video 10.1 → 10.4.1.

---

## Merge dba47eb check

`dba47eb` (2026-07-03, dhruv0206, "Merge remote-tracking branch 'origin/audit2026' into development")
- Parent 1 (development): `e1b0ac5`
- Parent 2 (audit2026): `610a83c`
- Merge base: `29776bc`

| Snapshot | `<img>` / figure captions in Chapter10 |
|---|---|
| Merge base `29776bc` | 0 figures with `10-1-*` images (the two pathway figures weren't added yet) |
| Parent 1 `e1b0ac5` (development) | **4** — `10-1-1.png` "Figure 10.1: Intrinsic Apoptotic Pathway" and `10-1-2.png` "Figure 10.2: Extrinsic Apoptotic Pathway" (file 2), `10-2-2.jpg` "Figure 10.1: What Are Tumor Suppressor Genes?" (file 3), `10-3.jpg` "Figure 10.2: Lung Cancer Autophagy" (file 4) |
| Parent 2 `610a83c` (audit2026) | 2 — `10-2-2.jpg` and `10-3.jpg` only |
| Merge result `dba47eb` | **2** — same as parent 2 |

- Diffing the merge against parent 1 shows **two removed figure blocks** in `2_Pathways_of_Apoptosis_Intrinsic_and_Extrinsic.mdx`: the `<img>` tag, caption and source line for each pathway figure.
- Against parent 2 the merge changes nothing in Chapter 10 (`git diff 610a83c dba47eb -- content/docs/Chapter10` is empty). The conflict in Chapter 10 was resolved by taking the audit2026 version of every file wholesale.
- The figures were added in commit `5564201` (2026-06-01, risa-samanta, "Mapping images to chapter 10 subsection"; +12 lines in file 2). That commit came into development through `f5be53b` (2026-07-02), one day before the merge. Neither commit is an ancestor of the audit2026 side, so audit2026 never had these figures, and taking its version dropped them.
- The loss reached `main` in `57e9db8` (2026-07-15, "Merge pull request #23 from Medhavy/development"). Until then `main` still had the figures.
- The same merge also dropped a sentence on death-receptor resistance from file 3 (the audit version has a rewritten paragraph in its place). That is a text change, not a figure.

**Conclusion: Chapter 10 lost 2 figures in merge dba47eb.** Both image files are still in `public/` and no page uses them:

### Lost figure 1 (was "Figure 10.1"; would now be Figure 10.2.1)

| Field | Value |
|---|---|
| Image path | `/images/10-1-1.png` → `public/images/10-1-1.png` — **exists** (PNG, 1024×1024, ~1.2 MB) |
| Alt text | `Intrinsic Apoptotic Pathway` |
| Former location | `2_Pathways_of_Apoptosis_Intrinsic_and_Extrinsic.mdx`, end of "10.1.1 The Intrinsic Apoptotic Pathway" (now **10.2.1**), after the "Molecular Mechanism" paragraph |

> **Figure 10.1: Intrinsic Apoptotic Pathway:** The intrinsic apoptotic pathway is initiated by DNA damage or cellular stress, which activates BH3-only proteins (Bid, Bim, PUMA, Noxa) via p53. These proteins activate Bax/Bak at the outer mitochondrial membrane, forming a pore that releases cytochrome c into the cytoplasm. Cytochrome c assembles with Apaf-1 and ATP to form the apoptosome, which activates caspase-9. Caspase-9 then cleaves and activates executioner caspases-3 and -7, culminating in apoptosis.
> Source: Humanitarians AI / Medhavi Cancer Textbook

### Lost figure 2 (was "Figure 10.2"; would now be Figure 10.2.2)

| Field | Value |
|---|---|
| Image path | `/images/10-1-2.png` → `public/images/10-1-2.png` — **exists** (2048×2048, ~1.8 MB; actually JPEG data despite the `.png` name) |
| Alt text | `Extrinsic Apoptotic Pathway` |
| Former location | `2_Pathways_of_Apoptosis_Intrinsic_and_Extrinsic.mdx`, end of "10.1.2 The Extrinsic Apoptotic Pathway" (now **10.2.2**), after the "Molecular Mechanism" paragraph |

> **Figure 10.2: Extrinsic Apoptotic Pathway:** The extrinsic apoptotic pathway is initiated when death ligands (FasL/TNF) bind death receptors (FAS/TNFR) on the cell surface. This recruits the adaptor protein FADD and aggregates procaspase-8 into the death-inducing signaling complex (DISC), generating active caspase-8. Caspase-8 directly activates effector caspases-3 and -7 (direct route), and can also cleave Bid to tBid, which connects to the intrinsic pathway via mitochondrial cytochrome c release, amplifying the apoptotic signal.
> Source: Humanitarians AI / Medhavi Cancer Textbook

**Notes if these are restored:**
- Under the current convention they'd be **Figure 10.2.1** and **Figure 10.2.2**. The existing figures 10.3.1 and 10.4.1 keep their numbers.
- Section 10.2 was rewritten in audit2026, so fact-check the captions against the current text before restoring them. Two things to check: the intrinsic caption says BH3-only proteins are activated "via p53", but only PUMA and Noxa are p53-induced (Bid is cleaved by caspase-8, Bim is not p53-driven in the text). The extrinsic caption's tBid sentence overlaps with the new 10.2.3 type I/type II paragraph.
- Nothing in the current text refers to either figure, so a "see Figure 10.2.x" pointer would need to be added as well.

The block that was removed, from `e1b0ac5`, file 2, lines 25–29 and 47–51:

```mdx
<div align="center">
<img src="/images/10-1-1.png" alt="Intrinsic Apoptotic Pathway" width="80%"/>
</div>
<p style={{textAlign: "justify"}}><em><strong>Figure 10.1: Intrinsic Apoptotic Pathway:</strong> … culminating in apoptosis.
<small>Source: Humanitarians AI / Medhavi Cancer Textbook</small></em></p>

<div align="center">
<img src="/images/10-1-2.png" alt="Extrinsic Apoptotic Pathway" width="80%"/>
</div>
<p style={{textAlign: "justify"}}><em><strong>Figure 10.2: Extrinsic Apoptotic Pathway:</strong> … amplifying the apoptotic signal.
<small>Source: Humanitarians AI / Medhavi Cancer Textbook</small></em></p>
```
