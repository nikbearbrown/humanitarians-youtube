# SHOTLIST - How Bloom Filters Prevent Expensive Disk Reads

| Beat | Act | Visual Subject | Motion Type | Primary Source |
|---|---|---|---|---|
| B00 | PROBLEM | Random Disk Seek Bottleneck: Query for non-existent key traversing SSTables on disk causing I/O stall | annotate | manim |
| B01 | CONCEPT | Bloom Filter In-Memory Gatekeeper: RAM gatekeeper intercepting query ahead of physical disk storage | annotate | manim |
| B02 | HASH_MAPPING | Multi-Hash Functions: Input key passing into k independent hash functions (h1, h2, h3) mapping to indices | annotate | manim |
| B03 | BIT_ARRAY | Bit Array Representation: Dense bit array with indexed slots toggling 0 to 1 without raw key storage | annotate | manim |
| B04 | DEFINITE_NEGATIVE | Definite Negative Zero-Disk I/O: Probing bit array finds a 0 bit, aborting lookup with zero disk reads | annotate | manim |
| B05 | FALSE_POSITIVES | False Positive Collision: Absent key probes bits set by other elements, causing controlled false positive | annotate | manim |
| B06 | OPTIMAL_TUNING | Optimal Tuning: Tradeoff formula card showing 10 bits/item and 7 hashes achieving 1% false positive rate | annotate | manim |
| B07 | PRODUCTION_LSM | Production LSM Architecture: MemTable and tiered SSTables shielded by in-memory Bloom filters | hold | manim |
| B08 | OUTRO | Branded Humanitarians AI closing title card | hold | remotion |
