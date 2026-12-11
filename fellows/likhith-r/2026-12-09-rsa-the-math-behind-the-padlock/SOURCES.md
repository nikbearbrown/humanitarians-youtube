# SOURCES — claude-hai-rsa

Full claim-by-claim table and source list: FACTCHECK.md (S1–S12).

Corrections applied while scripting (DOUBLE-CHECK LAW):
- NIST IR 8547: the brief cited the Nov 2024 draft's plan; the final (Oct 2026) supersedes it and keeps "deprecated after 2030 / disallowed after 2035" for RSA (≥ 112-bit). The screen cites the 2026 final.
- RFC 8446 is obsoleted by RFC 9846 (July 2026, same TLS 1.3). The 2018 removal of static RSA key exchange is still correct; noted in FACTCHECK.
- RSA-250: the announcement says "roughly 2700 core-years" against a reference CPU (Xeon Gold 6130, 2.1 GHz), shown as "roughly 2,700 core-years".
- Cocks's note title is "Note on 'Non-Secret Encryption'" (20 Nov 1973).
- "RSA is slow": our pure-Python timing shows RSA's per-block cost. No AES speed is claimed from our run.
- The hook's "every padlock" is kept as the brief's wording and flagged (some certificates are ECDSA).

Evidence run: evidence/rsa_toy.py (seed 1977). Hesitant-writer seed: evidence/build_sheets.py (rsa-v, simulated with evidence/hw_sim.ts).
