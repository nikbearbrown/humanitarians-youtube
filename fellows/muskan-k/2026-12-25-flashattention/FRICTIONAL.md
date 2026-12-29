# Frictional log — FlashAttention (AI, Explained)

## 2026-12-25 — weekly STEM explainer (concept, framework-first), 16:9 + 9:16
PM: Tanmay Sangam
- **Drive:** https://drive.google.com/drive/folders/1zhv9xw6eNUDYDYet6ezF8uMIOTIlg__G

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md` (GATE P: PASS),
`PROOF-REVIEW.md` (11/12, gate PASS), `_qc/REPORT.md`, `flashattention.mp4`,
`short/flashattention-short.mp4`. (YouTube: TBD.)

**What I was working on.** A dedicated explainer on FlashAttention — the fifth reel in the
serving-infra arc (KV caching → vLLM → continuous batching → PagedAttention → this), but
deliberately one *level* down from all four. The first four live at the serving tier
(what the cache is, system-level memory, scheduling, cache layout). FlashAttention is
inside the attention math itself — the exact `softmax(QKᵀ)V` kernel and its memory-IO
cost. That gave me a clean, non-overlapping angle even though "attention" sounds adjacent
to the KV-cache reels: this one is about *how the computation moves data*, not *where the
cache sits*. The reusable idea the viewer keeps isn't GPU-specific: when a step is slow,
check whether it's bound by moving data rather than by arithmetic — and if so, fuse the
stages, tile to fit fast memory, and recompute cheap things instead of store-and-reload.

**What I tried, and what I expected.**
* I expected the audio to overshoot the Shorts cap (it has on every dense topic in the
  arc), so I pre-trimmed in the draft and budgeted body beats tighter from the start.
* I expected the real teaching risk to be the word "exact" — people hear "FlashAttention
  is faster" and assume it approximates. I wrote B04 and B05 to say *same answer, different
  order* out loud.

**Where it resisted, and what I did next.**
* First audio pass summed to ~3:03 over the cap (183.5s), driven by a long verdict (B05 at
  32.8s). Trimmed B00/B05/B06 in one round → **2:55**, no beat cut. Lighter than
  PagedAttention's three-round fight because I budgeted earlier.
* **One real defect, caught by LOOKING (rule #5):** B04's cell read "N, not N², for the
  scores" and the superscript ² rendered as a tofu box (□) — the italic quote font lacks
  the ² glyph. The × in "N×N" renders fine (B01 proves it), so I swapped "N²" → "N×N",
  re-carded, and recompiled. Clean in both aspects on the recheck. Lesson logged: the PIL
  quote font is missing superscripts — avoid ², use "N×N" or spell it "N squared."
* Everything else ran clean first time: portrait reflow of B03 (two input cards stacked
  above the hub) was legible, and the Short pipeline was correct with `--out short/media`
  from the reel root and the stale `-916.mp4` remotion stubs cleared.

**What Claude contributed, and what I did with it.**
* Mine: the topic, the arc design (this = the kernel/IO view, one level below the four
  serving reels), the decision to make "memory-bound, not compute-bound" the hinge and to
  say "exact" explicitly, GATE P sign-off.
* Claude's: drafted the eight beats under DOUBLE-CHECK (verified against FlashAttention,
  Dao et al. 2022 — memory hierarchy SRAM vs HBM, the N×N materialization is the
  bottleneck, tiling + fusion + online softmax with running max/sum rescale, exact not
  approximate, O(N) vs O(N²) intermediate memory, backward-pass recomputation), caught and
  fixed the ² glyph bug in QC, trimmed once to fit the cap without cutting a beat, built
  both cuts, and ran PROOF (11/12) — flagging B03's online-softmax schematic as the beat to
  expand in a longer cut.

**What I understand now, and what I still do not.**
* Understood: the memory win and the speed win are the same move seen twice. You never
  write the N×N matrix to slow memory, so you spend less bandwidth (faster) *and* less
  space (longer contexts) — one restructuring, two payoffs. And the backward pass choosing
  to *recompute* rather than store is the same IO-aware logic again: recompute is cheaper
  than a round-trip.
* Still open: the arc is now five reels (KV caching, vLLM, continuous batching,
  PagedAttention, FlashAttention) that clearly belong together — three at the serving tier,
  one on cache layout, one on the kernel. A short "serving infra, in one map" capstone
  tying the memory story end to end is the natural next piece.
