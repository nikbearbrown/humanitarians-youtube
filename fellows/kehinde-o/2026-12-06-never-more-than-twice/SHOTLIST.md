# SHOTLIST — Never More Than Twice

| Beat | Act | Pattern | What it shows |
|---|---|---|---|
| B00 | ASK | ClaudeComposerAsk | The ask, with the required intro line |
| B01 | BLUF | BrutalistHesitantWriter | "adds traffic" corrected to "barely adds traffic" |
| B02 | MEASURED | BenchmarkBars | Naive 12 MB against ring 6 MB per worker |
| B03 | THE DANCE | Manim (my RingDance) | Reduce-scatter, then all-gather, on four workers |
| B04 | COUNT IT | TypesetMath | 2D(N-1)/N, D(N-1), and the four-worker case |
| B05 | MORE WORKERS | BenchmarkBars | Ring bytes at 2, 4 and 8 workers, naive in the notes |
| B06 | THE SAME? | BinaryBranch | Identical across workers; a residue against one process |
| B07 | THE SOCKETS | CriteriaCard | What broke, and what fixed it |
| B08 | VERDICT | ClaudeVerdictArtifact | What I keep |
| B09 | HANDOFF | ClaudeComposerAsk | Work out the ring and naive traffic for 100 MB on 10 workers |
| B10 | OUTRO | HaiTitleOutro | Title, handle, AI narration disclosed |

B03 is my own Manim scene: `pantry/manim_ring.py` for 16:9 and `pantry/manim_ring_916.py`, the
same scene laid out for 2160x3840, for 9:16. B06 becomes a CriteriaCard916 in the 9:16 sheet.
