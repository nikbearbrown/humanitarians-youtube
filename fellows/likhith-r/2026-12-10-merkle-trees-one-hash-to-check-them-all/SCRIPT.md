# SCRIPT — Merkle Trees: One Hash to Check Them All

Narration as generated. **AI voice** (Kokoro `am_onyx`), not a recording of Likhith.

**B00 · ASK** — Hi, I am Likhith, and this video is about Merkle trees.

**B01 · BLUF** — In short: one small fingerprint can guard a mountain of data.

**B02 · HOOK** — A single 64-character fingerprint can vouch for millions of files. Change one byte, and it changes. How?

**B03 · FRAMEWORK** — SHA-256 turns any input into a 256-bit fingerprint. Flip one input bit, and about half flip.

**B04 · FRAMEWORK** — Hash each block, then hash pairs of hashes, level by level, down to one: the Merkle root.

**B05 · WORKED_EXAMPLE** — Change one byte, and only the hashes on its path to the root change. Follow them down to find it.

**B06 · EVIDENCE** — To prove an item is included, you need only its siblings on the way up. For a million items, twenty hashes.

**B07 · APPLICATION** — A Git commit ID covers the whole history. Every Bitcoin block carries a root. Browsers check certificate logs this way.

**B08 · FALSIFIABILITY** — The catch: it's only as strong as its hash. SHA-1 broke in 2017, so Git is moving to SHA-256.

**B09 · FALSIFIABILITY** — And it proves data wasn't changed, not that it was ever true.

**B10 · YOUR_TURN** — One small fingerprint guards a mountain of data. Your turn. Ask Claude: build a Merkle tree over my files and prove one is inside.

**B11 · OUTRO** — Merkle trees. At Humanitarians AI.
