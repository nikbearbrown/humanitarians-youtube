# FACTCHECK — How Your Login Codes Work: One Secret, One Clock

Status: **signed off by Likhith.** First build 2026-12-23; every row and the three reworded rows (4, 12, 14) kept as worded (Likhith chose "60 s, one idea per beat" before the build: RFC numbers, the worked-example values, backup codes and "codes elsewhere" are on screen, not narrated). Claims checked by Claude Code against the sources below and the evidence run. Likhith approved the three wordings that differ from the brief (rows 4, 12, 14) and signed off the rest as-is.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix / note |
|---|---|---|---|---|---|
| 1 | B01 | "One shared secret and one clock, so no messages are needed." | PASS (framing) | S1 §4, rows 4–12 | "No messages" = the phone and server exchange nothing to make the code. You still send the code when you type it |
| 2 | B02 | "Your authenticator shows a new six-digit code every 30 seconds, even in airplane mode." Screen: 927 341 → 737 403 | PASS | S1 §4.1, §5.2 (default step X = 30 s); S2 §5.3 (six digits minimum). Codes: our run, windows 58,908,600 and 58,908,601 | 30 s and 6 digits are the defaults; some services use 60 s or 8 digits. The ring is sped up: the beat shows the last seconds of one window |
| 3 | B03 | "Scanning the QR code gives your phone and the server the same secret." Screen: `otpauth://totp/Demo…?secret=IRCU2TZN…` | PASS | S7 (key URI format: `secret` is required, Base32); S1 §3 R2 (prover and verifier share the same secret) | The server creates the secret and the QR hands the phone its copy. The QR on screen is a drawing, not a scannable code. The secret is fake and labelled "fake demo secret" |
| 4 | B03 | "That's the only time it has to travel." | PASS — wording approved by Likhith, 2026-12-24 | S1 §4: afterwards each side only needs the key and the time | The brief says "the only time it travels". Changed to "has to travel": authenticator apps with cloud backup can copy the secret again (S4 §3.1.4.1 allows exporting it to a sync fabric) |
| 5 | B03 | Screen: "keep it secret" · "save your backup codes" | PASS (advice) | S4 §3.1.4.2 (keys "SHALL be strongly protected"); S1 §5.1 | Backup codes are offered by most services, not defined by the RFC |
| 6 | B04 | "Both sides count time in 30-second windows since 1970." Screen: 1 Jan 2026, 09:00:12 UTC → 1,767,258,012 → T = ⌊1,767,258,012 / 30⌋ = 58,908,600 | PASS | S1 §4.2 (T = (Unix time − T0) / X, floor; T0 = 0 = Unix epoch); our run (b) step 1 | Unix time ignores leap seconds; both sides use the same convention, so it does not matter here |
| 7 | B05 | "Each side feeds the secret and the window into HMAC, a keyed hash." Screen: HMAC-SHA1 → 20 bytes 7c 47 1e … 75 | PASS | S3 (RFC 2104); S1 §4.2 (TOTP = HOTP(K, T)); our run (b) step 2 | SHA-1 is the default and what most apps use; RFC 6238 also allows SHA-256 and SHA-512 (tested in run (a)). SHA-1's collision attacks do not break its use inside HMAC here |
| 8 | B05 | "Same inputs, same output." Screen: "same inputs, 1,000 runs: 1 result" | PASS | Our run (b): 1,000 repeats, 1 distinct result | — |
| 9 | B05 | "Unpredictable without the secret." Screen: one bit of the secret changed → 74 of 160 bits differ | PASS | S2 §6 (the best attack on HOTP is brute force); our run (b): "…REAL" → "…REAM" is one bit; 74 of 160 HMAC bits change | The bit-flip shows scrambling. The unpredictability claim itself rests on S2's analysis, not on this one example |
| 10 | B06 | "A fixed rule picks four bytes, turns them into a number, and keeps the last six digits." Screen: last byte 75 → start at byte 5 → 7e 1e 7d 2d → 2,115,927,341 → 927 341 | PASS | S2 §5.3–5.4; our run (b) steps 3–5; the same code reproduces S2's own §5.4 example (872921) | Bytes are numbered from 0. The rule also clears the top bit of the four bytes; here it is already 0, so the number is unchanged and the step is not shown |
| 11 | B07 | "Same secret, same window, same code." Screen: phone and server both 927 341 | PASS | Our run (b): computed twice from separate copies | — |
| 12 | B07 | "A server may also accept the window before or after, for drifting clocks." Screen: 825 513 · 927 341 · 737 403 | PASS — wording approved by Likhith, 2026-12-24 | S1 §5.2 (RECOMMENDS at most one step for network delay) and §6 (limit can be set forward and backward); S4 §3.1.4.2 (lifetime from expected drift "in either direction") | The brief says servers "usually" do this. No source I read supports "usually" (pyotp's default is the exact window only, S8), so it says "may" |
| 13 | B08 | "One guess has a one-in-a-million chance." | PASS | S2 §6 (Sec = s·v / 10^6 with s = v = 1); our run (c) | RFC 4226 A.4.2: modulo bias makes the best guess 1.00024 in a million. If a server accepts three windows, one guess is 3 in a million |
| 14 | B08 | "Rate limits stop endless guessing." Screen: no limit, 100 guesses a second, one day → 99.98 %; locked after 100 wrong tries in a row (NIST limit) → 0.01 % | PASS — wording approved by Likhith, 2026-12-24 | S4 §3.2.2 ("no more than 100" consecutive failures); S2 §7.3 (throttling); our run (c) | 100 guesses/s is our assumption. 0.01 % is for the exact window; 0.03 % if the neighbours are accepted. **The brief's "few tries per window" limit is weaker than it sounds:** 3 tries per window all day is 0.86 % (2.56 % with neighbours), because it never locks. The screen therefore shows the total-failure lockout; both are in run.log |
| 15 | B08 | "A stolen password alone isn't enough." | PASS | S6 p. 1 (with MFA, a compromised password alone does not give access) | True where the code is required at login. Account recovery can be a weaker path |
| 16 | B09 | "A code typed into a fake site can be relayed to the real one." Screen: "relayed in time" · "NIST SP 800-63B-4: codes are not phishing-resistant" | PASS | S4 §3.2.5: "an impostor verifier could relay an authenticator output to the verifier and successfully authenticate"; S4 §3.1.4: "OTP authentication is not phishing-resistant"; S6 p. 1 (fake portal collects the 6-digit app code) | Domains use the reserved `.example` ending; no real bank is shown |
| 17 | B09 | "Passkeys are tied to the real site." Screen: "wrong site: nothing sent" | PASS | S5: passkeys are "tied to a user's account on a website or application" and "phishing resistant"; S4 §3.2.5 (verifier name binding; WebAuthn/FIDO2 is the example) | Phishing-resistant, not attack-proof: malware on the device or a weak recovery path still matters |
| 18 | B09 | "Use them where offered." Screen: "passkeys where offered · codes elsewhere" | PASS (advice) | S6: phishing-resistant MFA is the "gold standard"; "any form of MFA is better than no MFA"; app codes are among the best options when it is not available | — |
| 19 | B10 | "One secret, one clock, one hash." Prompt: "Make a login code from a fake secret, step by step." | EXEMPT | Closing line + handoff prompt | The prompt says *fake* so nobody pastes a real secret into a chat |

## Our run (every number, byte and code on screen that isn't a citation)

`evidence/totp_run.py`, Python standard library only (hmac, hashlib, struct, base64, fractions), no network, no real accounts. Output `evidence/run.log`, data `evidence/totp.json`; the scenes read it only through the generated `runtime/remotion/src/totpData.ts` (`evidence/make_scene_data.py`).

- **(a) Official vectors.** The expected values are parsed from the saved RFC text, not retyped. RFC 6238 Appendix B: **18/18 PASS** (SHA-1, SHA-256, SHA-512, 8 digits). RFC 4226 Appendix D: 10/10 PASS (HMAC, truncated value and code). RFC 4226 §5.4 example: PASS (872921).
  - RFC 6238's text says all modes use the 20-byte secret, but its table only reproduces with the 32- and 64-byte seeds in its own Appendix A code. The run uses those seeds.
- **(b) Worked example.** Fake secret `DEMO-SECRET-NOT-REAL`; 1 Jan 2026 09:00:12 UTC; window 58,908,600; HMAC 7c471e72db7e1e7d2d31282f961ebfcb820d9f75; offset 5; bytes 7e1e7d2d; 2,115,927,341; code 927341. Neighbours 825513 and 737403.
- **(c) Guessing.**

| Attacker | One 30 s window | A day (2,880 windows) |
|---|---|---|
| 1 try per window | 0.0001 % | 0.29 % |
| 3 tries per window | 0.0003 % | 0.86 % |
| 3 tries per window, server also accepts the neighbours | 0.0009 % | 2.56 % |
| No limit, 100 guesses a second | 0.3 % | 99.98 % |
| Locked after 100 failures in a row | — | 0.01 % in total (0.03 % with neighbours) |

## Sources

- S1 — RFC 6238, "TOTP: Time-Based One-Time Password Algorithm", May 2011. https://www.rfc-editor.org/rfc/rfc6238 (read live 2026-12-23; copy in evidence/sources/)
- S2 — RFC 4226, "HOTP: An HMAC-Based One-Time Password Algorithm", Dec 2005. https://www.rfc-editor.org/rfc/rfc4226 (read live; copy saved)
- S3 — RFC 2104, "HMAC: Keyed-Hashing for Message Authentication", Feb 1997. https://www.rfc-editor.org/rfc/rfc2104 (fetched live; copy saved)
- S4 — NIST SP 800-63B-4, "Digital Identity Guidelines: Authentication and Authenticator Management". https://pages.nist.gov/800-63-4/sp800-63b.html (read live, page dated 26 Aug 2025; copy saved, quotes checked against it)
- S5 — FIDO Alliance, "Passkeys". https://fidoalliance.org/passkeys/ (read live; the site blocks saving a copy from the command line)
- S6 — CISA, "Implementing Phishing-Resistant MFA", Oct 2022. https://www.cisa.gov/sites/default/files/publications/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf (read live; copy saved)
- S7 — Google Authenticator wiki, "Key Uri Format". https://github.com/google/google-authenticator/wiki/Key-Uri-Format (read live)
- S8 — pyotp documentation, `valid_window` default 0. https://pyauth.github.io/pyotp/ (read live)
