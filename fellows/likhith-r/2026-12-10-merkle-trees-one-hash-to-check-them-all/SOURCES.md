# SOURCES — claude-hai-merkle-trees

Full claim-by-claim table and source list: FACTCHECK.md (S1–S11).

Corrections and notes applied while scripting (DOUBLE-CHECK LAW):
- Merkle "published it in 1987": the CRYPTO '87 talk was Aug 1987; the LNCS 293 proceedings are dated 1988. Screen says "CRYPTO '87".
- Patent: filed 5 Sep 1979, granted 5 Jan 1982 (the brief's "1982, filed 1979" is right).
- Git and SHA-256: added (experimental) in Git 2.29, Oct 2020. Git 3.0, which plans SHA-256 as the default, has not shipped (Dec 2026); the screen marks it "planned". Git 2.13 (May 2017) made collision-detecting SHA-1 the default.
- RFC 6962 is obsoleted by RFC 9162; cited as the brief asks because it is the version deployed logs use.
- "Millions of files" (hook) is kept and flagged in FACTCHECK row 2.

Evidence run: evidence/merkle_run.py (seed 1979). Hesitant-writer seed: merkle-v (no trigger), simulated with evidence/hw_sim.ts.
