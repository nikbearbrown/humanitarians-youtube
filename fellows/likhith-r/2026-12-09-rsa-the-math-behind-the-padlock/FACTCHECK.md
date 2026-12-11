# FACTCHECK — RSA: The Math Behind the Padlock

Status: **layman rebuild, 2026-12-09** (Likhith chose option A: one idea per beat, held long enough to read). Claims checked by Claude Code against the sources below and the evidence runs. Signed off by Likhith: I watched both the 16:9 and 9:16 cuts, went through each claim below against the linked sources, and I'm satisfied the video is accurate and looks good. The two flagged rows stay as worded: row 1 ("every browser padlock", the hook; some sites use ECDSA certificates) and row 10 ("real keys have 617 digits"; 2,048 bits is the common size and some keys are longer).

Dropped from screen and narration in this cut (still true, still sourced below, available for a longer version): the RSA paper card and 1973/1976/1997 history (S1, S2, S5), the p/q/φ/e/d derivation (S1), the Pollard's rho bar chart, the TLS 1.3 key-exchange change (S8) and OAEP padding (S9), and the FIPS algorithm names (S12).

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix / note |
|---|---|---|---|---|---|
| 1 | B02 | "Every browser padlock relies on math from 1977." Screen: padlock + "math from 1977" | PASS (framing) — **flag** | RSA dates to 1977 (S5). HTTPS certificates are signed with RSA or ECDSA (S8 §4.2.3 lists both) | "Every" is the brief's hook. Some sites use ECDSA certificates, so "every" overstates. Reword to "Your browser's padlock…" if Likhith prefers (one beat of audio) |
| 2 | B01/B02 | Two strangers can share a secret in public / while anyone listens | PASS | S2 (secure communication over an insecure channel with no prior shared key) | B01 is now typed straight; the false "cannot" never appears (Likhith, 2026-12-09) |
| 3 | B03 | Analogy: open padlocks handed to everyone (public key); anyone can snap one shut; only your key opens it (private key) | PASS (analogy) | S1 abstract: "publicly revealing an encryption key does not thereby reveal the corresponding decryption key" | Standard teaching analogy for public-key encryption |
| 4 | B04 | "The padlock is clock math: past the top, start again." Screen: 10 + 5 on a 12-mark clock lands on 3 | PASS | Modular arithmetic: (10 + 5) mod 12 = 3 (asserted in evidence/rsa_layman.py) | "Clock math" = arithmetic mod n, the operation RSA uses (S1) |
| 5 | B04 | "Our clock has 5,561 marks." Screen: 5561 = 83 × 67 | PASS | Our run: n = p × q = 83 × 67 = 5561 | The modulus n is the clock size |
| 6 | B05 | Lock R, coded 82: multiply thirteen copies around the clock; it lands on 4,647. Screen: public key "clock 5,561 · 13 copies", c = 82¹³ mod 5561 = 4647 | PASS | S1 (c = mᵉ mod n); our run: all 13 landing spots 82, 1163, 829, … 4647 (layman.log) | "R" = 82 (ASCII). The public key is (n, e) = (5561, 13). Textbook RSA, for teaching only (S9) |
| 7 | B06 | 4,647 looks random; your secret number 1,249 turns it back into 82. Screen: private key 1,249 copies, m = 4647¹²⁴⁹ mod 5561 = 82 | PASS | S1 (m = cᵈ mod n); our run: the 1,249-step trace ends at 82 (layman.log) | d = 1249 from rsa_toy.py (13 × 1249 = 16237 = 3 × 5412 + 1) |
| 8 | B07 | "The secret comes from 83 times 67." Screen: "the secret 1,249 is worked out from 83 and 67" | PASS | S1: d = e⁻¹ mod φ with φ = (p − 1)(q − 1) = 82 × 66 = 5412, so d needs p and q | Simplified: strictly it is computed from 82 and 66, which come from 83 and 67 |
| 9 | B07 | Multiplying is instant; undoing it is a search. Screen: 83 × 67 = 5561 instant; 5561 = ? × ? found after 19 tries (2, 3, 5 … 67) | PASS | Our run (rsa_layman.py): trial division by primes in order reaches 67 on the 19th prime. rsa_toy.py: multiplying a 60-bit p × q takes 83 ns, while factoring time rises ×1,449 from 20 to 60 bits | "Search" = trial division here; better methods exist, but none is fast at real key sizes (S6) |
| 10 | B07 | "Real keys have 617 digits." Screen: all 617 digits of a real 2,048-bit modulus from our run | PASS — **flag** | Our run: a seeded 2,048-bit modulus, 617 decimal digits (every 2,048-bit number has 617 digits; asserted). 2,048 bits as the common size / floor: NIST SP 800-57 Part 1 (112-bit security), consistent with S10 Table 2 | SP 800-57 was **not re-read live**. Some keys are longer (3,072 or 4,096 bits = 925 or 1,234 digits). Change to "at least 617 digits" if Likhith prefers |
| 11 | B07 | Screen: "record crack: RSA-250 (250 digits), about 2,700 core-years, 2020" | PASS | S6 (28 Feb 2020): "roughly 2700 core-years, using Intel Xeon Gold 6130 CPUs as a reference (2.1GHz)"; S7: RSA-250 = 829 bits | — |
| 12 | B08 | "Online, RSA proves the site is really your bank." Screen: certificate "this really is your bank", "signed with RSA" | PASS | S8 §4.4.3 (CertificateVerify: proof the endpoint holds the certificate's private key; "RSA signatures MUST use an RSASSA-PSS algorithm"); §4.2.3 (RSA signatures in certificates) | Same ECDSA caveat as row 1: many sites sign with RSA, some with ECDSA |
| 13 | B08 | "A faster cipher scrambles the data." Screen: "your data: scrambled by AES", "AES: a faster cipher" | PASS | S8 §9.1: TLS_AES_128_GCM_SHA256 MUST be implemented; §1.2 AEAD-only ciphers. Our run: one 2,048-bit RSA decryption takes 15.6 ms per 256 bytes (not shown on screen) | — |
| 14 | B09 | "A big quantum computer could undo it fast." Screen: Shor, FOCS 1994 card; "on a big quantum computer: 5561 = 83 × 67 found fast" | PASS | S11 | "Could": no quantum computer has done this at RSA sizes |
| 15 | B09 | "NIST plans to retire RSA by 2035." Screen: NIST IR 8547 (2026): 2024 new standards FIPS 203–205 · 2030 RSA deprecated · 2035 RSA disallowed | PASS | S10 (final, Oct 2026) Table 2: RSA "Deprecated after 2030 Disallowed after 2035"; S12: FIPS 203, 204, 205 published 13 Aug 2024 | The final IR 8547 keeps the draft's dates |
| 16 | B10 | "Easy one way, hard the other." Viewer prompt: "Walk me through RSA with two primes I pick." | EXEMPT | Closing line + handoff prompt | — |

## Our run (every number on screen that isn't a citation)

- `evidence/rsa_layman.py` (layman cut; Python 3.12.13 big integers, numpy 2.5.3). Output: `evidence/layman.log`, data: `evidence/rsa_layman.json`. Clock 10 + 5 → 3 on 12; the 13 lock landings ending 4647; the 1,249 unlock landings ending 82; trial division of 5561 (19 primes tried, 67 × 83); a seeded (2048) 2,048-bit modulus with 617 digits.
- `evidence/rsa_toy.py` (seed 1977). Output: `evidence/run.log`, data: `evidence/rsa_toy.json`. Tiny key p = 83, q = 67, n = 5561, φ = 5412, e = 13, d = 1249; "R" = 82 → 4647 → 82. Timings for 512/1,024/2,048-bit keys (2,048-bit keygen 0.50 s, decryption 15.6 ms) and Pollard's rho 20 → 60 bits (×1,449) are kept as evidence; the layman cut no longer shows the chart.

## Sources

- S1 — R. L. Rivest, A. Shamir, L. Adleman, "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems", *Communications of the ACM* 21(2):120–126, Feb 1978. doi:10.1145/359340.359342 · PDF: https://people.csail.mit.edu/rivest/Rsapaper.pdf
- S2 — W. Diffie, M. E. Hellman, "New Directions in Cryptography", *IEEE Trans. Information Theory* IT-22(6):644–654, Nov 1976. https://ee.stanford.edu/~hellman/publications/24.pdf
- S5 — GCHQ / Cocks history: https://en.wikipedia.org/wiki/Clifford_Cocks (C. C. Cocks, "Note on 'Non-Secret Encryption'", CESG, 20 Nov 1973; declassified 1997)
- S6 — F. Boudot et al., "Factorization of RSA-250", 28 Feb 2020. https://caramba.loria.fr/rsa250.txt
- S7 — RSA numbers table: https://en.wikipedia.org/wiki/RSA_numbers
- S8 — RFC 8446, "The Transport Layer Security (TLS) Protocol Version 1.3", Aug 2018. https://www.rfc-editor.org/rfc/rfc8446 (obsoleted by RFC 9846, July 2026)
- S9 — RFC 8017, "PKCS #1: RSA Cryptography Specifications Version 2.2", Nov 2016. https://www.rfc-editor.org/rfc/rfc8017
- S10 — NIST IR 8547, "Transition to Post-Quantum Cryptography Standards", final, Oct 2026 (initial public draft Nov 2024). https://csrc.nist.gov/pubs/ir/8547/final
- S11 — P. W. Shor, "Algorithms for quantum computation: discrete logarithms and factoring", Proc. 35th FOCS, 1994, pp. 124–134. doi:10.1109/SFCS.1994.365700
- S12 — NIST, "NIST Releases First 3 Finalized Post-Quantum Encryption Standards", 13 Aug 2024 (FIPS 203, 204, 205). https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards

Read during the build (2026-12-09). S1, S2 and S10 were read from their PDFs; S6, S8 and S9 from the live pages through a page reader; S5, S7, S11 and S12 from the live pages. Not read live: the ACM landing page (403), IEEE Xplore (empty responses) and NIST SP 800-57 (row 9).
