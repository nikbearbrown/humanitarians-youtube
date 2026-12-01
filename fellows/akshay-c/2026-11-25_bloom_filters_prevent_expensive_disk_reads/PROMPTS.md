# PROMPTS - How Bloom Filters Prevent Expensive Disk Reads

## Project

Creator: Akshay Chavan  
Channel: @HumanitariansAI  
Format: Brutalist technical explainer  
Topic: Bloom Filters & LSM Storage Engine Optimization  
Landscape master: 3840x2160  
Portrait master: 2160x3840  
Frame rate: 24 fps  
Narration engine: Kokoro  
Voice: am_onyx  

## Creative direction

Create a high-contrast system-design explainer illustrating how Bloom Filters act as ultra-compact in-memory gatekeepers to prevent costly random disk seeks in LSM-Tree databases.

Use clean geometric components: DATABASE CLIENT, QUERY COORDINATOR, SSTABLE DISK BLOCKS, DISK IOPS BOTTLENECK, MEMORY BLOOM FILTER GATE, MULTI-HASH FUNCTIONS (H1, H2, H3), DENSE BIT ARRAY (0s and 1s), DEFINITE NEGATIVE 404 FAST PATH, FALSE POSITIVE COLLISION COMPARISON, ERROR RATE VS BIT RATIO FORMULA CARD, and PRODUCTION LSM STORAGE TOPOLOGY (MemTable + Bloom Filters + SSTables).

Maintain a dark Brutalist visual style with large typography, simple geometric boxes and cards, strong contrast, and restrained accent colors (`#111111` BG, `#F2EEE8` FG, `#C46F4B` ACCENT, `#78A083` GOOD, `#B65C5C` BAD, `#5C8BB6` BLUE, `#5D584F` BORDER).

Keep title, primary architecture diagram, annotations, and caption areas visually separated.

Use fixed component positions whenever possible so the viewer can follow the architectural progression between beats.

Do not allow arrows to pass through boxes, labels, titles, captions, or other arrows.

Keep all text well inside safe margins (Title safe insets: Landscape `[192, 3648]`, `[108, 2052]`; Portrait `[108, 2052]`, `[192, 3302]`).

Keep diagrams readable at 4K YouTube viewing sizes with explicit font sizes.

## Beat plan

B00 - Random disk seek bottleneck: queries for missing keys traversing SSTable files on disk causing severe I/O stalls.  
B01 - Bloom filter concept: ultra-compact in-memory probabilistic gatekeeper delivering definite negative or possible positive verdict.  
B02 - Multi-hash function mapping: passing key through k independent uniform hash functions to generate array bit indices.  
B03 - Bit array representation: dense bit array initialized to 0, toggling bit positions to 1 with zero raw data or pointer storage.  
B04 - Definite negative zero-disk path: any 0 bit encountered proves key is absent with 100% mathematical certainty, aborting disk reads.  
B05 - False positive collision tradeoff: hash collisions causing absent key to match all 1s; zero false negatives, controlled false positives.  
B06 - Optimal tuning and bit ratios: formula $m/n = 10$ bits per key and $k=7$ hashes yielding $1\%$ false positive rate, 1M keys in 1.2MB.  
B07 - Production LSM storage architecture: RocksDB, Cassandra, and BigTable fronting every on-disk SSTable with an in-memory Bloom filter.  
B08 - Branded Humanitarians AI closing card.

## Production constraints

- Landscape source resolution: 3840x2160.
- Portrait source resolution: 2160x3840.
- Frame rate: 24 fps.
- Use native Manim graphics for B00-B07.
