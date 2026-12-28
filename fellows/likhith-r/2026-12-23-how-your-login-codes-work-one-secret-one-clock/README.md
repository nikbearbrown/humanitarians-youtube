# How Your Login Codes Work: One Secret, One Clock

**Fellow:** Likhith R. · **Week:** 2026-12-21 to 2026-12-27 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second explainer on TOTP, the 6-digit codes in authenticator apps: how your phone and the server share one secret and one clock, how HMAC and a fixed rule turn them into the same 6 digits on both sides with no messages, why guessing fails, and why passkeys are stronger against phishing.

## This week's contribution
- **Question:** How can the 6-digit code on my phone match the server's when the two never talk to each other?
- **Prediction:** I expected servers to usually accept the neighbouring time windows, and a few tries per window to be a strong enough limit. No source supports "usually" (pyotp's default accepts only the exact window), and three tries per window all day still adds up to 0.86 %, so the video says "may" and shows NIST's lockout after 100 wrong tries instead.
- **What I built/tried:** 12 beats: the airplane-mode hook, the shared secret from the QR code, 30-second windows since 1970, HMAC as a keyed hash, the fixed rule that keeps six digits (worked through byte by byte), why both sides match, the odds of guessing, and the catch: codes can be relayed from a fake site, which passkeys prevent. Every number, byte and code on screen comes from `evidence/totp_run.py` (Python standard library only, no network, no real accounts): (a) a from-scratch TOTP that reproduces RFC 6238 Appendix B (18/18), RFC 4226 Appendix D (10/10) and the RFC 4226 §5.4 example; (b) one worked example from an obviously fake secret; (c) guessing arithmetic with and without rate limits. Saved copies of the RFCs, NIST and CISA sources are in `evidence/sources/`. Custom dual-aspect scenes in `scenes/TOTP.tsx`, reading numbers only from `scenes/totpData.ts`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F, L, T (unmodified checker) and V pass on 16:9 and 9:16. On the labelled 9:16 review cut GATE V trips on the burned-in review label (24 frames); the label-free cut and both masters are 0 blocker / 0 major (results in [`evidence/gates.out.txt`](evidence/gates.out.txt), the `gatev*.md` reports and `TYPECHECK.md`).
- **Next experiment:** A follow-up on passkeys: what actually happens when you sign in with one, and why a fake site gets nothing.

## Human and AI work
**My decisions, implementation and verification:**
- Chose the topic and wrote the content brief (the points the beats cover), and set the 12-beat / 60 s / Kokoro `am_onyx` / native 16:9 + 9:16 constraints.
- Chose "60 s, one idea per beat" before the build, so detail goes on screen rather than into the narration.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against the sources, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the evidence code, checked claims against `SOURCES.md`, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- Three wordings differ from my brief (FACTCHECK rows 4, 12 and 14), which I approved: "the only time it travels" became "has to travel", because cloud backup can copy the secret again; servers "usually" accept neighbouring windows became "may"; and the screen shows NIST's lockout after 100 wrong tries rather than "a few tries per window".
- RFC 6238's text says all modes use a 20-byte secret, but its own test table only reproduces with the 32- and 64-byte seeds in its Appendix A code, so the run uses those seeds.
- The QR code on screen is a drawing, not a scannable code, and the secret is labelled "fake demo secret". Phishing domains use the reserved `.example` ending; no real bank is shown.
- The closing prompt says *fake* secret, so nobody pastes a real one into a chat.

**What remains unverified or failed:**
- "100 guesses a second" for an unlimited attacker is an assumption, labelled in the run.
- The FIDO Alliance passkeys page was read live, but the site blocks saving a copy, so it isn't in `evidence/sources/`.
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `TOTP.tsx`, `totpData.ts`, `JevExplainer.tsx`, `HaiOutro.tsx` and `Rsa.tsx` (shared drawing helpers) under `runtime/remotion/src/`, each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920. `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/TOTP.tsx`, `scenes/totpData.ts`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`, `scenes/Rsa.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-totp/`):
  ```bash
  .venv/bin/python -I <reel>/evidence/totp_run.py && .venv/bin/python -I <reel>/evidence/make_scene_data.py   # must print ALL OFFICIAL VECTORS: PASS; regenerates totpData.ts
  python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 1.25
  python3 <reel>/evidence/balance_audio.py                    # frames sum to 1440 (60.000 s)
  python3 runtime/scripts/remotion_scenes.py <reel>
  ./art run <reel>                                              # 16:9 review
  ./art vertical <reel>                                         # then restore vertical/beat_sheet.json from this folder
  python3 runtime/scripts/remotion_scenes.py <reel>/vertical
  ./art final <reel>                                            # 16:9 master (GATE T first)
  ./art final <reel>/vertical --height 3840                     # 9:16 master
  ```
- **Input/source links:** [SOURCES.md](SOURCES.md) · executable evidence in [`evidence/`](evidence/)
- **Approvals and checks:** [FACTCHECK.md](FACTCHECK.md) (signed off by Likhith), [TYPECHECK.md](TYPECHECK.md) and [vertical/TYPECHECK.md](vertical/TYPECHECK.md) (GATE T PASS), [CHECKS-REPORT.md](CHECKS-REPORT.md), [BUILD-LOG.md](BUILD-LOG.md).

## Watch and review
- **Landscape** — [Watch `landscape/TOTPHowYourLoginCodesWork_LikhithR.mp4`](https://drive.google.com/file/d/1eCsI3mpjgYOdCT8JmAKKADdqfIUXm5VZ/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `cd3c041a9594eb5df14b7d7e8511afc0ed0b45c3624bd213e839e3423a8d99e4` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/TOTPHowYourLoginCodesWork_LikhithR.mp4`](https://drive.google.com/file/d/1HG9dV3cxZBTtl5i_RsptiNaV3nMysDwW/view?usp=share_link) — 2160×3840 — 60.0 s — SHA-256 `9261793635b60281de60b088ea8fbbd2f1267a1df5207f638b47ca5bb7afae67` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `CHECKS-REPORT.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, pre-render checks, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` and `Rsa.tsx` hold the shared stage and drawing helpers; `HaiOutro.tsx` is the outro; `totpData.ts` is generated from the evidence run)
- `evidence/` — the executed code and its real output shown on screen
