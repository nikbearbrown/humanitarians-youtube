# FACTCHECK — Catching the Odd Trade (16:9 + Short)

**Backfill for the week of 22–28 Nov 2026, made on 7 Dec 2026.**

Boopesh M. · checked 2026-12-07 (New York time). No video was submitted for this week at the time; this film was
made on 7 Dec 2026 and is labelled as a backfill. Nothing in this folder was made during 22–28 Nov.

Every number in the film comes from `code/results.json`, written by `code/isolation_forest.py`
(numpy 2.5.5 + scikit-learn 1.9.1, seed 20261128). It was run twice and both outputs were byte-identical
(`code/determinism.txt`). `make_sheet.py` asserts each spoken number against results.json before it writes the
beat sheets, and the scenes read results.json at render time. **The trades are synthetic.** They are drawn from
the distributions written at the top of the script. There are no real trades, prices or accounts in this film.

## Sources

| Source | Status | What it supports |
|---|---|---|
| Liu F. T., Ting K. M., Zhou Z.-H., *Isolation Forest*, Proc. 8th IEEE International Conference on Data Mining (ICDM 2008), pp. 413–422, doi 10.1109/ICDM.2008.17 | ⚠️ **NOT READ.** Every host tried was refused by this machine's network proxy: cs.nju.edu.cn and lamda.nju.edu.cn (author copy `icdm08b.pdf`), feitonyliu.files.wordpress.com, citeseerx.ist.psu.edu, academia.edu, web.archive.org, researchgate.net, ieeexplore.ieee.org. A GitHub search found no copy of the paper (one reproduction repo, `Albermarsol/isolation-forest-reproduction`, holds code only). Title, authors, venue, pages and DOI come from scikit-learn's docstring reference [1] (read, below) and search listings | the B70 line "The method comes from Liu, Ting and Zhou, in 2008", the on-screen "Read more" line, description.txt. **Nothing from the paper is quoted or paraphrased, and no result of theirs is reported.** |
| scikit-learn 1.9.1, `sklearn/ensemble/_iforest.py` (installed at /opt/brut; read) | **Read**: class docstring, `score_samples`, `_compute_score_samples`, `_average_path_length` | the method as run: "randomly selecting a feature and then randomly selecting a split value between the maximum and minimum values of the selected feature"; "the number of splittings required to isolate a sample is equivalent to the path length"; the path length "averaged over a forest of such random trees"; the score `2 ** (-depths / (n_trees · c(max_samples)))` and `c(n) = 2(ln(n−1) + γ) − 2(n−1)/n`; `max_samples="auto"` → min(256, n); height limit ceil(log2 256) = 8; `contamination="auto"` → offset −0.5 |

## Claims

| Beat | Claim (as spoken / shown) | Verdict | Evidence |
|---|---|---|---|
| B00 | "this is an AI voice reading my script" | ✓ | Kokoro `am_onyx`; approval in `metadata.approvals.voice` (Boopesh, recorded by the coordinator 2026-12-08 00:05 UTC = 7 Dec 19:05 New York) |
| B00 | composer output "flag the 20 shortest paths: 14 planted, 6 false alarms" | ✓ code | `top_k.20`: caught 14, false_alarms 6 |
| B10 | "You don't have to describe what fraud looks like. Cut the data at random instead." | ✓ | the model is fit on all 2,000 trades with no labels (`IsolationForest.fit(X)`); the split rule is the sklearn docstring's |
| B20 | 2,000 synthetic trades, "not real market data"; size and price gap | ✓ code | `params.n_trades` 2000; two columns: log10 size, gap in % |
| B20 | "Most sit in one big cloud"; 20 block trades "rare but legitimate"; 20 planted "without telling the model which" | ✓ code | 1,960 everyday (log10 size N(4.3, 0.3), gap 0.08·t₄); 20 block (log10 size N(5.7, 0.12)); 20 planted (8 off-price, 4 huge + off, 4 tiny + off, 4 quiet); labels are kept only for scoring after the fit. "Legitimate" is how the block trades are defined in this simulation |
| B30 | the cut rule: pick size or price gap, a random point between lowest and highest, keep the side with the trade, repeat until alone | ✓ code | `isolate()` in the script; the same rule as the sklearn docstring |
| B30 | "In this random tree, a planted trade far off the market price was alone after seven cuts. A trade from the middle of the cloud took fourteen." | ✓ code | `demo.odd.cuts` (7) and `demo.normal.cuts` (14). One numpy tree, drawn to the end (no height limit), on a random sample of 256 trades that contains both. The odd trade is the first off-price planted trade in row order (gap +1.244%); the middle trade is the everyday trade nearest the everyday median. **Not cherry-picked:** it is the first tree drawn with seed 20261129. Over 1,000 such trees the averages are 3.84 vs 16.06 cuts (`demo.mean_cuts_over_trees`), so this tree is less extreme than average for the odd trade |
| B40 | "a hundred trees, each cut from two hundred fifty-six random trades" | ✓ code | `n_estimators=100`, `max_samples=256` (sklearn default "auto" gives the same) |
| B40 | "The planted trades that sit off the cloud average about five. Everyday trades average about thirteen." | ✓ code | `groups.loud_planted.mean_path` 4.66 (16 trades); `groups.everyday.mean_path` 13.19. On screen: 4.7, 6.0 (block), 13.2 |
| B40 | path length = average cuts | ✓ code | E[h(x)] = −log2(−score_samples)·c(256); recomputed from every tree's decision path (edges + c(leaf size)); max difference 3.6e−15 (`path_check_max_abs_diff`) |
| B50 | "Flag twenty … fourteen are planted trades, and six are false alarms." | ✓ code | `top_k.20`: caught 14 (all off-cloud), false alarms 6 (4 block, 2 everyday) |
| B50 | "Flag forty, and all sixteen planted trades that sit off the cloud are caught … twenty-four false alarms, and nineteen of them are those big, honest block trades." | ✓ code | `top_k.40`: caught_loud 16, false_alarms 24, false_alarms_block 19. The last off-cloud trade ranks 36th (`all_loud_caught_at`) |
| B60 | "Four planted trades look ordinary in size and price … None of them made the top four hundred." | ✓ code, by construction | the 4 quiet trades are drawn exactly like everyday trades; ranks 483, 1,372, 1,629, 1,841 of 2,000 (`quiet_ranks`). The limitation is built into the data on purpose, to show it; it is stated that way in the narration ("what makes them odd isn't in these two columns") |
| B60 | "The forest can only isolate what looks different in the data you give it." | ✓ | follows from the method (splits use only the given columns) and the ranks above; AUC for the quiet ones alone is 0.337, below chance (`auc.quiet_only`) |
| B70 | "finds trades that look different, fast, and without labels" | ✓ | unsupervised fit; the whole script runs in about 2 s on this machine. "Fast" is a characterisation |
| B70 | "It flags rare, honest trades, and it misses odd trades that look ordinary" | ✓ code | B50 and B60 above |
| B70 | "The method comes from Liu, Ting and Zhou, in twenty oh-eight." On screen: "Read more: Liu, Ting & Zhou, Isolation Forest, IEEE ICDM 2008" | ⚠️ bibliographic only | see Sources: attribution from scikit-learn's reference [1]; paper not read |
| B80 | the viewer's task (add a third column, trade hour; plant odd trades at 3 a.m.) | n/a | a suggestion, not a claim. Not run here; the answer is the viewer's to find |
| Short B20–B40 | the same numbers as B30, B50, B60 (7 and 14 cuts; 14 of 20; all 16 off-cloud at 40; 19 block false alarms; the 4 quiet ones rank far down) | ✓ code | as above |

## Math (one formula on screen, B40)

s(x) = 2^(−E[h(x)] / c(n)), typeset by `code/make_formula.py` (toolkit `typeset_math.py`, MathText → SVG).

- Source: the code that was run (scikit-learn 1.9.1 `score_samples` and `_average_path_length`), not the unread paper.
- Domain: n = 256 (the trades in each tree's sample); E[h(x)] ≥ 0 is the average path length over the 100 trees;
  c(n) = 2(ln(n − 1) + γ) − 2(n − 1)/n with γ ≈ 0.5772, so c(256) = 10.2448 (`params.c_psi`).
- Range: s ∈ (0, 1]. A short path gives s near 1; E[h] = c(n) gives s = 0.5.
- Worked numbers: everyday mean path 13.19 → s ≈ 2^(−1.29) ≈ 0.41; off-cloud mean 4.66 → s ≈ 2^(−0.45) ≈ 0.73.
- Check: E[h] recovered from s matches a direct walk of every tree to within 3.6e−15.
- On screen the caption reads "score near 1 = few cuts = odd" and "c(n): average path, n = 256".

## Honest notes

- The data design (sizes, gaps, the four planted kinds, the block trades) was written before the first run and
  was not changed after seeing results. The narration was written to the first run's numbers.
- The B30 demo tree is a separate numpy tree drawn to the end, so a trade can take more than 8 cuts there. The
  forest in B40–B60 is scikit-learn's, whose trees stop at depth 8 and add c(leaf size) for the trades left
  together. Both use the same random split rule.
- With scikit-learn's own default threshold (`contamination="auto"`, s > 0.5) the forest flags 189 trades:
  all 16 off-cloud trades and 173 false alarms, including all 20 block trades. The film uses "flag the shortest
  20 / 40" instead, because those match the number planted; the default is reported here so it is not hidden.
- ROC AUC (shorter path = more odd): 0.866 for all 20 planted, 0.999 for the 16 off-cloud ones alone.
- Two columns and one seed. Real trade surveillance uses many more columns (account, time, venue, history),
  and real anomalies are not labelled. This is a teaching example, not a detector.
