# SOURCES — claude-hai-totp

Full claim-by-claim table and source list: FACTCHECK.md (S1–S8).

Corrections and notes applied while scripting (DOUBLE-CHECK LAW):
- "That is the only time it travels" → "the only time it **has to** travel": apps with cloud backup can copy the secret again.
- "Servers usually also accept the window just before and after" → "a server **may** also accept": no source read supports "usually"; pyotp's default is exact-only; RFC 6238 recommends at most one step.
- "Rate limiting, a few tries per window": the run shows 3 tries per window all day still gives 0.86 %. The screen shows NIST's limit on consecutive failures (100) instead: 0.01 %.
- RFC 6238 Appendix B's text names one 20-byte secret for all modes; the table needs the 32- and 64-byte seeds from its own Appendix A code.

Evidence run: evidence/totp_run.py (deterministic, no seed). Hesitant-writer seed: totp-b (no trigger), simulated with evidence/hw_sim.ts. The B03 QR is a drawing filled from the example's HMAC bytes; it does not scan.
