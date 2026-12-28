# FACTCHECK — Merkle Trees: One Hash to Check Them All

Status: **first build, 2026-12-10** (layman cut: Likhith chose "60 s, one idea per beat" before the build; dates, the Git version and the RFC number are on-screen captions, not narrated). Claims checked by Claude Code against the sources below and the evidence run. Signed off by Likhith: I watched both the 16:9 and 9:16 cuts, went through each claim below against the linked sources, and I'm satisfied the video is accurate and looks good. The three flagged rows stay as worded: row 2 ("millions of files", true for large Git repos and CT logs, not one Bitcoin block), row 6 (the screen says "CRYPTO '87"; the proceedings are dated 1988) and row 17 (Git "moving to" SHA-256; Git 3.0 makes it the default and is still planned).

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix / note |
|---|---|---|---|---|---|
| 1 | B01 | "One small fingerprint can guard a mountain of data." (typed straight) | PASS (framing) | Rows 2–9 | Plain-language BLUF. No wrong word is typed (Likhith's B01 rule, 2026-12-09) |
| 2 | B02 | "A single 64-character fingerprint can vouch for millions of files." Screen: our 8-block root, 64 hex characters | PASS — **flag** | SHA-256 digest = 256 bits = 64 hex characters (S5 §1, our run). A Git commit ID covers every file in the project (S7); a Bitcoin block root covers all its transactions (S3) | "Millions" is the brief's hook. True for large Git repos (whole history) and CT logs (billions of entries), not for a single Bitcoin block (a few thousand transactions). Shown root is from our 8-block demo, not a real repo |
| 3 | B02 | "Change one byte, and it changes." Screen: the root re-types from 7df61802… to 0cd9cead… | PASS | Our run (§3): one byte in block 5 changes the root | — |
| 4 | B03 | "SHA-256 turns any input into a 256-bit fingerprint." | PASS | S5 (FIPS 180-4 §1: SHA-256 message digest is 256 bits; inputs up to 2⁶⁴ − 1 bits) | "Any input" = any input under 2⁶⁴ bits, i.e. any practical input |
| 5 | B03 | "Flip one input bit, and about half flip." Screen: "Merkle" vs "Merkld" (one bit), 147 of 256 bits flipped; our run: 1,000 one-bit changes, average 127.5 of 256 (49.8 %) | PASS | Our run (evidence/merkle_run.py §1, seed 1979): mean 127.5, std 8.26, min 98, max 160 over 1,000 random 64-byte inputs. "e" (0x65) → "d" (0x64) is one bit | The avalanche effect: expected 128 for an ideal hash |
| 6 | B04 | Screen: "Ralph Merkle · US patent, filed 1979 · paper: CRYPTO '87" | PASS — **flag** | S2: US 4,309,569, filed 1979-09-05, granted 1982-01-05 (read live on Google Patents). S1: presented at CRYPTO '87 (Aug 1987), printed in LNCS 293 (Springer, 1988), pp. 369–378 | The brief says "published it in 1987". The talk was 1987; the proceedings volume is dated 1988. The screen says "CRYPTO '87", which is exact. Springer page not read live (login wall) |
| 7 | B04 | "Hash each block, then hash pairs of hashes, level by level, down to one: the Merkle root." Screen: 8 → 4 → 2 → 1 from our run | PASS | S1, S2 (authentication tree); our run §2 prints every level | Our rule: leaf = SHA-256(block), parent = SHA-256(left‖right). Bitcoin uses double SHA-256 (S3/S8); RFC 6962 adds 0x00/0x01 prefixes (S4 §2.1). Neither changes the shape or the counts shown |
| 8 | B05 | "Change one byte, and only the hashes on its path to the root change." Screen: block 5 "Fay pays Gus 3" → "8"; 4 of 15 hashes changed | PASS | Our run §3: changed (level, index) = (0,5), (1,2), (2,1), (3,0) = 4 of 15 | — |
| 9 | B05 | "Follow them down to find it." Screen: marker walks root → right → left → right = block 5 | PASS | Our run §3: walk compares both children at each level and lands on block 5 | — |
| 10 | B06 | "To prove an item is included, you need only its siblings on the way up." Screen: 3 sibling hashes for block 5; "rebuilds the root: verified" | PASS | Our run §4: siblings (0,4), (1,3), (2,0); genuine block verifies True, tampered block False. S4 §2.1.1 (audit paths) | — |
| 11 | B06 | "For a million items, twenty hashes." Screen: hashes = ⌈log₂ n⌉; 1,000 → 10 · 320 bytes; 1,000,000 → 20 · 640; 1,000,000,000 → 30 · 960; vs 32,000,000 bytes of leaf hashes | PASS | Our run §5 built a real 1,000,000-leaf tree (0.44 s) and verified a 20-hash, 640-byte proof for item 765,432; §6 table, asserted with numpy and math | 32 bytes per SHA-256 hash. "32,000,000 bytes" = the million leaf hashes alone; the data itself is larger |
| 12 | B07 | "A Git commit ID covers the whole history." Screen: Git logo, "a Merkle DAG" | PASS | S7 (Git objects: blobs, trees, commits named by the hash of their content; a commit names its tree and its parents) | Git's structure is a Merkle DAG (a commit can have several parents), not a strict binary tree |
| 13 | B07 | "Every Bitcoin block carries a root." Screen: Bitcoin logo, "every block header holds a Merkle root", "Nakamoto, 2008" | PASS | S3 §7 (Reclaiming Disk Space: transactions hashed in a Merkle tree, only the root in the block header) and §8 (Simplified Payment Verification) | Bitcoin logo redrawn from the public-domain mark (icons/logos/bitcoin/bitcoin-01.svg) |
| 14 | B07 | "Browsers check certificate logs this way." Screen: padlock, "browsers check a certificate was logged", "RFC 6962, 2013" | PASS | S4 (June 2013, Laurie, Langley, Kasper): public append-only logs as Merkle hash trees; audit and consistency proofs | RFC 6962 is obsoleted by RFC 9162 (CT 2.0, 2021) but RFC 6962 logs are what browsers use today. Chrome and Safari require CT for publicly trusted certificates (not re-read live) |
| 15 | B08 | "It's only as strong as its hash." | PASS | A collision in the hash lets two different blocks give the same parent hash, so the root no longer pins the data | — |
| 16 | B08 | "SHA-1 broke in 2017." Screen: two different PDFs → same SHA-1 hash 38762cf7f55934b34d179ae6a4c80cadccbb7f0a; "SHAttered · Stevens et al., 2017" | PASS | S6 (announced 23 Feb 2017, CWI + Google; CRYPTO 2017, LNCS 10401; about 6,500 CPU-years and 100 GPU-years) | The shown hash is the published SHA-1 of both SHAttered PDFs (S6) |
| 17 | B08 | "So Git is moving to SHA-256." Screen: 2017 Git 2.13: collision detection · 2020 Git 2.29: SHA-256 support · next Git 3.0: SHA-256 default, planned | PASS — **flag** | S9 (Git 2.13, May 2017: collision-detecting SHA-1 made the default); S10 (Git 2.29, Oct 2020: experimental `--object-format=sha256`); S8 (hash-function-transition doc); S11 (BreakingChanges: Git 3.0 plans SHA-256 as the default for new repositories; no release date) | As of Dec 2026 Git 3.0 has not shipped; SHA-1 stays the default and SHA-256 repos do not interoperate with SHA-1 ones yet. "Moving to" = planned, which the screen says |
| 18 | B09 | "And it proves data wasn't changed, not that it was ever true." Screen: block 7 "Hal pays Ana 9" verifies, "But did Hal really pay? — the tree can't say" | PASS | Our run §2/§4: any block, true or not, verifies once it is in the tree. A hash commits to bytes, not to their meaning | "Hal pays Ana 9" is a made-up sample line from our run |
| 19 | B10 | "One small fingerprint guards a mountain of data." Viewer prompt: "Build a Merkle tree over my files and prove one is inside." | EXEMPT | Closing line + handoff prompt | — |

## Our run (every number and hash on screen that isn't a citation)

- `evidence/merkle_run.py` (Python 3.12, hashlib SHA-256, numpy; seed 1979). Output: `evidence/run.log`; data: `evidence/merkle.json`; scenes read it only through the generated `runtime/remotion/src/merkleData.ts` (`evidence/make_scene_data.py`).
  1. Avalanche: 1,000 random 64-byte inputs, one random bit flipped each: mean 127.5 of 256 bits (49.8 %), std 8.26, range 98–160. Example "Merkle" → "Merkld": 147 bits.
  2. Tree over 8 sample blocks ("block 0: Ana pays Ben 5" … "block 7: Hal pays Ana 9"), root 7df6180225a46ab8…
  3. One byte in block 5 ("3" → "8"): 4 of 15 hashes change; root becomes 0cd9cead8f8eb3aa…
  4. Proof for block 5: 3 sibling hashes; verifies; the tampered block fails.
  5. A real 1,000,000-leaf tree: 21 levels, proof for item 765,432 = 20 hashes = 640 bytes, verified.
  6. Proof sizes: 10 / 20 / 30 hashes = 320 / 640 / 960 bytes for 10³ / 10⁶ / 10⁹ leaves.

## Sources

- S1 — R. C. Merkle, "A Digital Signature Based on a Conventional Encryption Function", *Advances in Cryptology — CRYPTO '87*, LNCS 293, Springer, 1988, pp. 369–378. doi:10.1007/3-540-48184-2_32 (not read live: login wall)
- S2 — R. C. Merkle, "Method of providing digital signatures", US Patent 4,309,569, filed 5 Sep 1979, granted 5 Jan 1982 (Stanford). https://patents.google.com/patent/US4309569A/en (read live)
- S3 — S. Nakamoto, "Bitcoin: A Peer-to-Peer Electronic Cash System", 31 Oct 2008, §7–8. https://bitcoin.org/bitcoin.pdf
- S4 — B. Laurie, A. Langley, E. Kasper, RFC 6962, "Certificate Transparency", June 2013 (Experimental; obsoleted by RFC 9162). https://www.rfc-editor.org/rfc/rfc6962
- S5 — NIST FIPS 180-4, "Secure Hash Standard (SHS)", Aug 2015. https://doi.org/10.6028/NIST.FIPS.180-4
- S6 — M. Stevens, E. Bursztein, P. Karpman, A. Albertini, Y. Markov, "The first collision for full SHA-1", CRYPTO 2017, LNCS 10401. https://shattered.io · https://www.cwi.nl/en/news/cwi-and-google-announce-first-collision-for-industry-security-standard-sha-1/
- S7 — Pro Git, "Git Internals — Git Objects". https://git-scm.com/book/en/v2/Git-Internals-Git-Objects
- S8 — Git documentation, "hash-function-transition". https://git-scm.com/docs/hash-function-transition
- S9 — GitHub blog, "Git 2.13 has been released", 10 May 2017. https://github.blog/open-source/git/git-2-13-has-been-released/
- S10 — GitHub blog, "Highlights from Git 2.29", 19 Oct 2020; Git 2.29.0 release notes. https://github.blog/open-source/git/git-2-29-released/
- S11 — Git documentation, "BreakingChanges" (Git 3.0). https://git-scm.com/docs/BreakingChanges

Read during the build (2026-12-10): S2 read live; S4, S6, S9, S10, S11 checked through search results quoting the live pages; S1, S3, S5, S7, S8 cited from their standard text, not re-read live.
