# SCRIPT — How Your Login Codes Work: One Secret, One Clock

Narration as generated. **AI voice** (Kokoro `am_onyx`), not a recording of Likhith.

**B00 · ASK** — Hi, I am Likhith, and this video is about how your login codes work.

**B01 · BLUF** — In short: one shared secret and one clock, so no messages are needed.

**B02 · HOOK** — Your authenticator shows a new six-digit code every 30 seconds, even in airplane mode. How does the server know?

**B03 · FRAMEWORK** — Scanning the QR code gives your phone and the server the same secret. That's the only time it has to travel.

**B04 · FRAMEWORK** — Both sides count time in 30-second windows since 1970.

**B05 · FRAMEWORK** — Each side feeds the secret and the window into HMAC, a keyed hash: same inputs, same output, unpredictable without the secret.

**B06 · WORKED_EXAMPLE** — A fixed rule picks four bytes, turns them into a number, and keeps the last six digits.

**B07 · EVIDENCE** — Same secret, same window, same code. A server may also accept the window before or after, for drifting clocks.

**B08 · FALSIFIABILITY** — One guess has a one-in-a-million chance, rate limits stop endless guessing, and a stolen password alone isn't enough.

**B09 · FALSIFIABILITY** — Here is the catch: a code typed into a fake site can be relayed to the real one. Passkeys are tied to the real site. Use them where offered.

**B10 · YOUR_TURN** — One secret, one clock, one hash. Your turn. Ask Claude: make a login code from a fake secret, step by step.

**B11 · OUTRO** — Login codes. At Humanitarians AI.
