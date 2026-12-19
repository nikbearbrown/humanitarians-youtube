# SOURCES — Little's Law / flow metrics

- Little's Law: L = λ·W, a theorem for any stable queuing system (John D. C. Little, 1961).
  In flow terms: average WIP = throughput × average cycle time.
- Theory of Constraints (Goldratt): system throughput is set by the bottleneck, so adding
  capacity away from the bottleneck does not raise throughput.
- Executable evidence: src/littles_law.py is run live; the before / +hiring / capped numbers
  on screen are its real stdout. See FACTCHECK.md for the arithmetic.

## Editorial notes
- The scenario (throughput 6/week; WIP 24 → 32 → 12) is an illustrative worked example.
- No real team or individual is named.
