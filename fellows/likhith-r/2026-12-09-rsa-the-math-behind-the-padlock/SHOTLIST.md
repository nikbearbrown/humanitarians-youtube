# SHOTLIST — RSA: The Math Behind the Padlock (layman cut, 2026-12-09)

Native 16:9 (3840×2160) and 9:16 (2160×3840, `vertical/`). 12 beats · Kokoro `am_onyx` (B00, B01, B11 at speed 1.25 from the first build; B02–B09 regenerated at 1.25; B10 at 1.3) · @HumanitariansAI · 60.000 s.
One idea per beat. Numbers from our run come from `evidence/rsa_toy.py` and `evidence/rsa_layman.py` via the generated `runtime/remotion/src/rsaData.ts`. Equations are MathML.

| # | Act | Pattern (→ 916 twin) | Show |
|---|---|---|---|
| B00 | ASK | ClaudeComposerAsk | "Namaskaram, Likhith" (9:16 "Hey, Likhith") · "How does RSA let two strangers share a secret?" · 4 lines, first = "narrated by an AI voice" |
| B01 | BLUF | BrutalistHesitantWriter (no trigger) | "Two strangers can share a secret in public." typed straight, no wrong word |
| B02 | HOOK | RsaPadlock | padlock address bar · "math from 1977" · laptop ↔ server · "anyone on the wire can listen" · "How do strangers share a secret?" |
| B03 | IDEA | RsaHandout | your key (private key: yours alone) · open padlocks fly out (public key) · one snaps shut on "a secret" · your key opens it |
| B04 | FRAMEWORK | RsaClock | 12-mark clock: 10 + 5 lands on 3 · our clock: 5,561 marks = 83 × 67 |
| B05 | WORKED EXAMPLE | RsaTurn (lock) | R → 82 · public key: clock 5,561 · 13 copies · hand hops 13 times, counter + landing · 4647 · c = 82¹³ mod 5561 = 4647 |
| B06 | WORKED EXAMPLE | RsaTurn (unlock) | 4647 "what listeners see" · private key 1,249 copies · counter to 1,249 · 82 → R · m = 4647¹²⁴⁹ mod 5561 = 82 |
| B07 | EVIDENCE | RsaSearch | the secret 1,249 comes from 83 and 67 · 83 × 67 = 5561 instant · 5561 = ? × ? search: 2, 3, 5 … 67 (19 tries) · all 617 digits of a real 2,048-bit key · RSA-250 record pill |
| B08 | FALSIFIABILITY | RsaProof | browser ↔ your bank · certificate "this really is your bank", signed with RSA · padlock closes · data scrambled by AES, a faster cipher |
| B09 | CATCH | RsaDeadline | Shor FOCS 1994 card · on a big quantum computer: 5561 = 83 × 67 found fast · NIST IR 8547 timeline 2024 → 2030 deprecated → 2035 disallowed |
| B10 | YOUR TURN | ClaudeComposerAsk | "Your turn." · prompt read aloud |
| B11 | OUTRO | HaiOutro | HAI mark · "RSA: The Math Behind the Padlock." · Subscribe · "Narrated by an AI voice." |
