# FACTCHECK — Never More Than Twice

Source of record: `github.com/Kenny0bi/gradmesh` at commit `b22ffca`. Every figure measured on
6 Dec 2026 by `evidence_run.py`, which calls the repo's own `tests/test_ring.py::run_world`
and `tests/test_parity.py::run` unmodified: real OS processes on loopback TCP. Output in
`evidence.json`. The repo's own suites (`python tests/test_ring.py`, `python tests/test_parity.py`)
also pass on this machine.

| # | Claim | Beat | Verdict | Measured |
|---|---|---|---|---|
| 1 | Four real processes over TCP, a 4 MB gradient each | B02 | TRUE | world 4, 1,000,000 float32 values |
| 2 | Naive: 12 MB sent per worker | B00, B02 | TRUE | bytes_world4.naive 12,000,000 |
| 3 | Ring: 6 MB per worker | B00, B02 | TRUE | bytes_world4.ring 6,000,000 |
| 4 | Every worker ends with the full sum | B00, B02 | TRUE | all ranks match the reference sum |
| 5 | Ring bytes per worker = 2D(N-1)/N; naive = D(N-1) | B03, B04 | TRUE | `gradmesh/ring.py`: two loops of N-1 hops, one chunk of n/N each; naive sends the full buffer N-1 times |
| 6 | Matched the formula at 2, 3, 4, 5 and 8 workers, to within two bytes | B05 | TRUE | 4,000,000 / 5,333,332 / 6,000,000 / 6,400,000 / 7,000,000. Exact at 2, 4, 5 and 8. At 3 the formula gives 5,333,333.3 and the ring sends 5,333,332, 1.3 bytes short, because a chunk holds whole values (333,333 or 333,334 of them) |
| 7 | At 8 workers: ring 7 MB, naive 28 MB | B05 | TRUE | bytes_world8 |
| 8 | 2D = 8 MB; the ring stays under it | B05 | TRUE | 2D(N-1)/N < 2D for every N |
| 9 | After 60 steps four workers hold bitwise-identical parameters, 203,530 of them | B06 | TRUE | parity_60_steps |
| 10 | Largest gap against one process: about 3 in 100 million | B06 | TRUE | max_abs_diff_vs_single 2.98e-08 |
| 11 | The gap comes from addition order | B06 | TRUE | single-process runs are bitwise repeatable; ring and reference add in different orders |
| 12 | The ring froze at 100,003 values, never at 1,000, with every worker sending | B07 | TRUE | README bug ledger 1; fix in `_exchange` (sender thread) |
| 13 | A worker connected to its own port on macOS | B07 | TRUE | README bug ledger 2; `getsockname() == getpeername()` guard in `Ring.__init__` |

## Algebra check
Reduce-scatter and all-gather are each `range(w - 1)` loops in `Ring.all_reduce`; each hop
sends one chunk of about n/w values. Bytes per worker: 2 (N-1) (D/N) = 2D(N-1)/N. With D = 4 MB
and N = 4: 2 x 4 x 3/4 = 6 MB. Naive (`all_reduce_naive`): N-1 hops of the full D, 3 x 4 = 12 MB.
On screen in B04: ring = 2D(N-1)/N, naive = D(N-1), and 2D x 3/4 = 6.

## Discrepancies in the source repository
- The README says 138,412 of the 203,530 parameters are exactly equal between the world-4 and
  world-1 runs. On NumPy 2.2.6 I measure 140,635, the same on three runs. The count depends on
  the BLAS build. Not used in the video; README corrected.
- The README's "67 values disagreed" at world 3 and 100K reproduces exactly as the count beyond
  a relative tolerance of 1e-5 (21,063 values are not bit-equal). Not used in the video; README
  now says which tolerance.
- The repo's `assets/manim_ring.py` has an em dash in a caption and two captions that overlap
  the ring labels. The copy rendered here moves the captions; the animation is unchanged.

## Deliberately not claimed
- Not that the ring makes training faster. The repo's own scaling runs show that depends on
  the compute per step.
