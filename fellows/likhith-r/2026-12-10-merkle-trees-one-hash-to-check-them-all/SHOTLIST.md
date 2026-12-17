# SHOTLIST — Merkle Trees: One Hash to Check Them All (layman cut, 2026-12-10)

Native 16:9 (3840×2160) and 9:16 (2160×3840, `vertical/`). 12 beats · Kokoro `am_onyx` at speed 1.25 · @HumanitariansAI · 60.000 s.
One idea per beat. Hashes and numbers from our run come from `evidence/merkle_run.py` via the generated `runtime/remotion/src/merkleData.ts`. Scenes: `runtime/remotion/src/Merkle.tsx` (each with a `916` twin).

| # | Act | Pattern (→ 916 twin) | Show |
|---|---|---|---|
| B00 | ASK | ClaudeComposerAsk | "Namaskaram, Likhith" (9:16 "Hey, Likhith") · "How can one hash vouch for millions of files?" · 4 lines, first = "narrated by an AI voice" |
| B01 | BLUF | BrutalistHesitantWriter (no trigger) | "One small fingerprint can guard a mountain of data." typed straight |
| B02 | HOOK | MerkleHook | wall of files → one 64-character fingerprint · one file turns red ("1 byte changed") · fingerprint re-types · "How?" |
| B03 | FRAMEWORK | MerkleHash | "Merkle" → SHA-256 → hash · "Merkld" (1 bit different) → new hash · 256-bit grid lights 147 flips · our run: 1,000 changes, average 127.5 of 256 (49.8 %) |
| B04 | FRAMEWORK | MerkleBuild | blocks 0–7 → 8 leaf hashes → 4 → 2 → red Merkle root · steps 1-2-3 · card: Ralph Merkle, US patent filed 1979, paper CRYPTO '87 |
| B05 | WORKED EXAMPLE | MerkleTamper | block 5 "Fay pays Gus 3" → "8" · leaf, parent, grandparent, root turn red with new hashes · "4 of 15 hashes changed" · arrow walks down to block 5 |
| B06 | EVIDENCE | MerkleProof | 3 blue sibling hashes · path rebuilds the root: verified · hashes = ⌈log₂ n⌉ table 10/20/30 hashes, 320/640/960 bytes · vs 32,000,000 bytes · our-run chip |
| B07 | APPLICATION | MerkleUses | Git (commit ID covers the whole history · a Merkle DAG) · Bitcoin (every block header holds a Merkle root · Nakamoto 2008) · Certificate logs (RFC 6962, 2013) |
| B08 | FALSIFIABILITY | MerkleCatch | PDF 1 + PDF 2 → same SHA-1 hash · SHAttered, Stevens et al. 2017 · Git timeline 2017 v2.13 detection · 2020 v2.29 SHA-256 support · next v3.0 default (planned) |
| B09 | FALSIFIABILITY | MerkleTruth | "Hal pays Ana 9" · proof verified · "But did Hal really pay?" the tree can't say · unchanged vs true |
| B10 | YOUR TURN | ClaudeComposerAsk | "Your turn." · prompt read aloud |
| B11 | OUTRO | HaiOutro | HAI mark · "Merkle Trees: One Hash to Check Them All." · Subscribe · "Narrated by an AI voice." |
