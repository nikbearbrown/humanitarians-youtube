# PEDAGOGY — Check the Shape First

**Reel** `weekly_updates/2026-12-04-check-the-shape-first/` · **slug** `claude-sai-check-the-shape-first`
**Subject** LeetCode patterns and the preconditions they rely on · **week of** 2026-12-04 (second reel; built 2026-12-08)
**Host** Sai, in his own name · **Voice** Kokoro `am_onyx` · **Length** ~1.5 min (Sai's pick)

## The ONE idea

> A LeetCode pattern is fast because it assumes something about the input: sorted,
> positive, unweighted, unchanging. The sliding window from LeetCode 209 takes 1,979 steps
> where brute force takes 500,500, and it is never wrong on positive arrays. Allow
> negatives and it misses 284 of 1,000. So check the shape first: read the constraints,
> then pick the pattern.

Sai's brief (2026-12-08): "lets also create another video for that week. how about a 1.5
minute video about leetcode patterns". His picks from one intake round: the angle "patterns
have preconditions", our own code runs with LeetCode problems cited by number (no reference
URL), drawn patterns only (no photos).

## Act structure

| Beat | Act | Pattern | Why |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | LeetCode tags problems by pattern; each one assumes something. |
| B01 | EVERY PATTERN NEEDS A SHAPE | `ClaudeScienceChipGrid` | Six patterns, each with the shape it needs. Each was broken on purpose (window_check.py part 4). |
| B02 | THE WINDOW, MEASURED | `ExecutedData` (4 rows) | 500,500 checks vs 1,979 steps; 0 misses with positives, 284 with negatives. |
| B03 | WHY IT WORKS | `TypesetMath` (3 rows) | n(n+1)/2 vs 2n, and S(l+1, r) = S(l, r) − x_l < S(l, r) only when x_l > 0. |
| B04 | WHERE IT BREAKS | `DivergentFates` | One counterexample: 84, −37, 32, 40, 95 → 167. LeetCode 862 is that problem. |
| B05 | VERDICT | `ClaudeVerdictArtifact` | One page. |
| B06 | HANDOFF | `ClaudeComposerAsk` | Paste a problem's constraints; ask which patterns they allow and for an input that breaks the wrong one. |
| B07 | OUTRO | `LogoOutro` | `@HumanitariansAI`. |

## ILLUSTRATE LAW check
Claude UI at B00, B06 and the verdict only. Body: `ChipGrid → ExecutedData → TypesetMath → DivergentFates`. No repeats.

## 9:16
Every pattern has a `*916` sibling. No plates. Portrait-only edits: none to the sheet; `add_logo.py` badges
`vertical/media/B04.mp4` after its render (bottom-right, below the 862 card). Export status: see item 3 below.

## LOGO LAW
LeetCode had no mark in `icons/logos/`; `leetcode-01` (brand orange) and `-02` (dark ink) were added from Simple Icons'
CC0 path (see `icons/logos/README.md`). None of the five patterns this series uses has an image slot, so the mark
appears as a bottom-right badge on B04, composited onto the rendered clip in both aspects (`add_logo.py`; see below).

<!-- EVIDENCE:BEGIN -->
## Evidence and honesty

- **The three solvers** (`evidence/window_check.py` → `window_check.out`; Python 3.11.5, macOS 27.0.1 arm64, seed
  20261204): brute force checks every subarray (exactly n(n+1)/2); the 209 window counts each pointer move; the 862
  solution (prefix sums + monotonic deque) counts pushes and pops.
- **Work** (part 1): one array of 1,000 random integers in 1..10⁴ (209's range), target 100,000: brute force 500,500
  checks, window 1,979 steps, deque 1,980, all three answer 15. At n = 10,000: 50,005,000 vs 19,980 (not narrated).
- **Agreement** (part 2): 1,000 random arrays, length 1–30, target 1–60. Values 1..20: window wrong 0 times. Values
  −20..20: window wrong 284 times; the deque wrong 0 times. The 284 depends on that distribution; the reel says
  "random arrays" and gives the count, not a general rate.
- **The counterexample** (part 3): [84, −37, 32, 40, 95], target 167. Brute force 3, window 5, deque 3. Sums 214 → 130
  after dropping 84 (window stops) → 167 after dropping −37 too. A constructed example, not a LeetCode test case.
- **The chips** (part 4): one smallest break per chip. Two pointers on [3, 4, 1, 2] misses 3 + 4 = 7; bisect can't find
  1 in [3, 1, 2]; BFS picks a 1-hop route costing 10 over a 2-hop route costing 2; Dijkstra reports 2 where a path
  through a −2 edge costs 1; a prefix table built before an update reports 6 where the array now says 42.
- **LeetCode's own words** (`evidence/leetcode_problems.out`, public GraphQL endpoint, 2026-12-08): 209 "Given an
  array of positive integers…" with 1 ≤ nums[i] ≤ 10⁴; 862 allows −10⁵ ≤ nums[i] ≤ 10⁵; 167 "already sorted in
  non-decreasing order". 209 is tagged Sliding Window, 167 Two Pointers. Only first sentences and constraint lines
  were kept.

### For Sai — found while building, not narrated
1. LeetCode tags 862 "Sliding Window" as well as "Monotonic Queue". The reel says the *plain* 209 window fails on 862,
   which is what the run shows; the deque solution is a window variant. If a viewer points at the tag, that's why.
2. "Binary search · monotone" on the chip, "a yes or no that flips once" in the voice: the same precondition. The
   part-4 run breaks it with an unsorted array, the simplest case.
3. **The 9:16 export is blocked by GATE T, here and on the 12-04 project reel.** Since the 12-01 merge, GATE T's
   size floor is 1.9 % of frame *height*: 72 px on a 2160 × 3840 frame. The stock portrait patterns draw their
   secondary text at 28–47 px (DivergentFates916 notes, ExecutedData916 rows, TypesetMath916 conditions, ChipGrid916
   caption, LogoOutro916 handle), so `./art final … --height 3840` refuses. The 12-04 reel's `vertical/TYPECHECK.md`
   fails the same way, which is why that folder has no vertical master: it was never exported. The portrait
   renders themselves look right by eye (`_qc/lookv/`). Whether to export the vertical anyway is your call.

## Review checklist
- [ ] B01's six preconditions read fairly for a 15-second beat (each is the textbook condition, shown broken in part 4)
- [ ] B02/B04: the 284 is "out of 1,000 random arrays", not a rate for all inputs
- [ ] B03 checked in both aspects (FACTCHECK.md)
<!-- EVIDENCE:END -->

<!-- NARRATION:BEGIN (generated by fill_narration.py) -->

### B00 · ASK — `ClaudeComposerAsk` · 11.1s measured (31 words)

> This is Sai. LeetCode tags its problems by pattern: two pointers, sliding
> window, binary search. Each one is fast because it assumes something about its
> input. What happens when that's false?

### B01 · EVERY PATTERN NEEDS A SHAPE — `ClaudeScienceChipGrid` · 15.4s measured (42 words)

> Each pattern needs a shape. Two pointers needs sorted input; a sliding window
> on sums, positive numbers; binary search, a yes or no that flips once. BFS
> needs unweighted edges, Dikestra no negative ones, and prefix sums an array
> that never changes.

### B02 · THE WINDOW, MEASURED — `ExecutedData` · 15.1s measured (45 words)

> We ran the window from LeetCode two oh nine against brute force on a thousand
> numbers: five hundred thousand five hundred checks, against one thousand nine
> hundred seventy-nine steps. On a thousand random positive arrays it never
> missed. With negatives, it missed two hundred eighty-four.

### B03 · WHY IT WORKS — `TypesetMath` · 13.5s measured (46 words)

> Why it works. Brute force checks every subarray: n times n plus one, over two.
> The window moves each end at most n times: two n. And with positive numbers,
> dropping one from the left always lowers the sum, so the left end never comes
> back.

### B04 · WHERE IT BREAKS — `DivergentFates` · 17.7s measured (44 words)

> One break: 84, minus 37, 32, 40, 95, and a target of 167. The window drops the
> 84, falls to 130 and stops. Dropping the minus 37 too reaches 167 with three
> numbers. That's LeetCode eight sixty-two, solved with prefix sums and a deque.

### B05 · VERDICT — `ClaudeVerdictArtifact` · 9.6s measured (32 words)

> So check the shape first. A pattern is fast because it assumes something. Read
> the constraints before you choose one, and when an assumption fails, pick a
> pattern that doesn't need it.

### B06 · HANDOFF — `ClaudeComposerAsk` · 9.7s measured (31 words)

> Your turn. Paste a problem's constraints into an assistant. Ask which patterns
> they allow, and for one small input that breaks the wrong one. Then run it,
> and check the answer.

### B07 · OUTRO — `LogoOutro` · 2.4s measured (5 words)

> Check the shape first. Sai.

**Total: 276 words** → 94.3s measured (1:34). Audio remains the master clock.

<!-- NARRATION:END -->

---

VERDICT: __________ — reviewer: ___ date: ___
