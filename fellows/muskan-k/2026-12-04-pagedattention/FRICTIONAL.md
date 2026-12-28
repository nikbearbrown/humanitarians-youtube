# Frictional log — PagedAttention (AI, Explained)

## 2026-12-04 — weekly STEM explainer (concept, framework-first), 16:9 + 9:16

- **Drive:** https://drive.google.com/drive/folders/1zhv9xw6eNUDYDYet6ezF8uMIOTIlg__G

Evidence in this folder: `beat_sheet.json`, `PEDAGOGY.md` (GATE P: PASS),
`PROOF-REVIEW.md` (11/12, gate PASS), `_qc/REPORT.md`, `pagedattention.mp4`,
`short/pagedattention-short.mp4`. (YouTube: TBD.)

**What I was working on.** A dedicated explainer on PagedAttention — the fourth reel in a
serving-infra arc (KV caching → vLLM → continuous batching → this). The recurring
challenge in this arc is distinctness: I'd already *named* PagedAttention inside the vLLM
reel. So I made a clean division of labour: the vLLM reel is the *system* (memory +
batching), continuous batching is *scheduling*, and this one is the *data structure* —
blocks, a block table, copy-on-write sharing, and the OS virtual-memory analogy made
rigorous rather than gestured at. The reusable idea the viewer keeps isn't even about
GPUs: when you must allocate a resource whose final size you can't predict, don't reserve
the worst case contiguously — page it, and the indirection buys you sharing.

**What I tried, and what I expected.**
* I expected the audio to overshoot the Shorts cap — it has for three reels running — so
  this time I pre-trimmed the narration in the draft, budgeting the body beats tighter
  from the start.

**Where it resisted, and what I did next.**
* The pre-trim wasn't enough: first pass still came in at **3:17**, the longest yet, because
  this topic is genuinely the densest — three wastes, the OS analogy, the block/table
  mechanism, *and* sharing-plus-cost. I trimmed in two rounds (five beats, then B01 and B04
  again) and landed at **2:54**, no beat cut. Lesson logged: for a mechanism this dense,
  the honest move is fewer ideas per beat, not faster narration — a candidate for a longer-
  form cut someday where B03's mechanism gets two beats instead of one.
* Everything else ran clean: cards legible first try (B03's four-line answer box is tight
  but inside its border; I accepted it), and the Short pipeline was correct first time
  with `--out short/media` from the reel root and the stale `-916.mp4` stubs cleared.

**What Claude contributed, and what I did with it.**
* Mine: the topic, the arc design (this = the data structure, distinct from the three
  prior reels), the decision to anchor on the OS virtual-memory analogy, GATE P sign-off.
* Claude's: drafted the eight beats under DOUBLE-CHECK (verified against the PagedAttention
  SOSP'23 paper — three wastes, 16 tokens/block, block-table logical→physical, one-partial-
  block internal fragmentation, COW sharing, custom kernel, block-size tradeoff), trimmed
  twice to fit the cap without cutting a beat, built both cuts, and ran PROOF (11/12, the
  highest in the arc) — flagging B04 (sharing-via-indirection + its cost) as the beat that
  earns the piece and B03's text density as the one thing to split in a longer cut.

**What I understand now, and what I still do not.**
* Understood: PagedAttention and copy-on-write block sharing are *one* consequence of a
  single decision — route every access through a table. The memory win and the sharing win
  are the same indirection seen twice, exactly like an OS page table.
* Still open: the arc now has four reels (KV caching, vLLM, continuous batching,
  PagedAttention) that clearly belong together. A short "serving infra, in one map" overview
  tying them is the natural capstone.
