# Pedagogy Review

## Topic
Never More Than Twice: ring all-reduce, the way data-parallel training shares gradients,
built from raw TCP sockets in github.com/Kenny0bi/gradmesh

## Learning Objective
In ring all-reduce each worker sends 2D(N-1)/N bytes, which stays under twice the gradient
however many workers join, while the obvious approach sends D(N-1). The viewer leaves able
to work out both numbers for any gradient size and worker count.

## Audience
General audience with some interest in AI. "Gradient" is introduced as what each machine
has to share after a training step; the formula is built from counting hops.

## Key Findings Reported
Measured on 6 Dec 2026 by running the repo's own test helpers (evidence_run.py):
- 4 workers, 1,000,000 float32 values (4 MB): ring 6,000,000 bytes per worker, naive
  12,000,000. Every worker's result matches the reference sum.
- Ring bytes match 2D(N-1)/N at 2, 3, 4, 5 and 8 workers (4.0, 5.3, 6.0, 6.4, 7.0 MB);
  naive sends 4, 8, 12, 16, 28 MB.
- After 60 steps, 4 workers hold bitwise-identical parameters (203,530 values); the largest
  difference from single-process training is 2.98e-08.
- Bugs from the repo's ledger: the mutual-sendall freeze at 100,003 elements, and the
  socket that connected to itself on macOS.

## Accuracy Gate
See FACTCHECK.md. The README's "138,412 exactly equal" did not reproduce (140,635 on NumPy
2.2.6) and is not used.

## Restraint Gate
- Traffic is the only cost claimed. The video does not claim the ring makes training
  faster; the repo's own scaling results show that depends on compute per step.
- "Same training" is split into its two meanings: identical across workers, and equal to
  single-process training up to float32 addition order.
- The narration is an AI voice. The outro says so on screen.

## Takeaway
For a gradient of D bytes on N workers: the ring sends 2D(N-1)/N per worker, the obvious
way D(N-1).

## VERDICT: PASS
