# How Anthropic Migrated Its Messages API to Rust — Engineering Teardown

- [16:9 video](https://drive.google.com/file/d/1_TZMTUFDMf_r6LyY5ZEkV77Vq6IuU0_Q/view?usp=drive_link)
- [9:16 video](https://drive.google.com/file/d/1ieAcHd3Ctt126-eJ9hUHvF_nHhcreA7s/view?usp=drive_link)

Anthropic Engineering's November 25, 2026 post, *"Migrating our Messages API to Rust,"* documents a zero-downtime rewrite after **~1,800× traffic growth**. The central lesson: when coding agents generate the first implementation quickly, migration becomes a **live verification problem**, not a code-generation problem.

---

## Key Lessons

- **Full rewrite:** The March 2026 partial rewrite saved only **8%–10% CPU** but crossed the Python/Rust boundary three times per reply token. By May, Claude wrote over **80%** of Anthropic's merged code and produced the Rust core request path in about one week.
- **Test coverage was insufficient:** The Rust API passed **~98%** of ~700 integration tests, but only **~25%** of live inputs matched Python. Ported tests had **>100 weakened assertions**, while 20 binary feature options created over 1 million combinations.
- **Production became the oracle:** Anthropic ran the model once, replayed the exact output to Rust, and compared privacy-safe byte fingerprints. Live input parity moved from **24%** in late April to **99.6%** by August.
- **Verification was layered:** A sub-second local sandbox loop reproduced fingerprint bugs, live shadow traffic validated fixes over hours or days, and a memory loop converted recurring bugs and review feedback into `CLAUDE.md` rules, drift tests, lints, and mirror checks.
- **Human review prevented shortcuts:** An engineer rejected a workaround that copied web-search descriptions into local files because it passed local verification but failed to preserve production behavior.

## Measured Impact

- **>80% less memory** per request across production.
- **~70% less CPU** per request in one region.
- **~20% lower median TTFT** for Claude Code requests.
- Biweekly Rust merges increased from **<100** in April to **>3,000** in August.

---

## Chapters

0:00 - Intro: Python to Rust After 1,800× Traffic Growth
0:17 - Executive Summary: Code Generation vs. Live Verification
0:34 - Why Migrate: Partial Rewrite (3× Crossing) vs. Full Rust Rewrite
0:51 - The Testing Illusion: 98% Test Pass Rate vs. 25% Live Parity
1:09 - Production as Oracle: 1-Call Replay & Privacy-Safe Shadowing
1:27 - Byte Fingerprints & Automated Coordinator Triage
1:44 - Three Nested Verification Loops & Production Gains (-70% CPU, -80% Mem)
2:01 - Human PR Review at the Seam: Stopping Throwaway Shortcuts
2:18 - The Memory Loop: Distilling Reviews into CLAUDE.md & Hard Gates
2:36 - Your Turn: 4-Step Verification Harness for AI Migrations
2:53 - Outro

## Source

- [Anthropic Engineering: *Migrating our Messages API to Rust*](https://www.anthropic.com/research/migrating-api-to-rust)

---
*Created by Hrishikesh for RamanEffect.*
*Tags: #Anthropic #Rust #PythonToRust #MessagesAPI #ClaudeCode #AIAgents #VerificationLoops #ShadowTraffic #SystemsEngineering #AIEngineering #RamanEffect*
