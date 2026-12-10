# PROMPTS - How Write-Ahead Logs Guarantee Database Durability

## Project

Creator: Akshay Chavan  
Channel: @HumanitariansAI  
Format: Brutalist technical explainer  
Topic: Write-Ahead Logging (WAL) & Database Durability  
Landscape master: 3840x2160  
Portrait master: 2160x3840  
Frame rate: 24 fps  
Narration engine: Kokoro  
Voice: am_onyx  

## Creative direction

Create a high-contrast system-design explainer illustrating how Write-Ahead Logs (WAL) guarantee ACID durability and fast sequential writes in modern databases.

Maintain a dark Brutalist visual style with large typography, simple geometric boxes and cards, strong contrast, and restrained accent colors (`#111111` BG, `#F2EEE8` FG, `#C46F4B` ACCENT, `#78A083` GOOD, `#B65C5C` BAD, `#5C8BB6` BLUE, `#5D584F` BORDER).

Keep title, primary architecture diagram, annotations, and caption areas visually separated.

Do not allow arrows to pass through boxes, labels, titles, captions, or other arrows.

Keep all text well inside safe margins (Title safe insets: Landscape `[192, 3648]`, `[108, 2052]`; Portrait `[108, 2052]`, `[192, 3302]`).

Keep diagrams readable at 4K YouTube viewing sizes with explicit font sizes (`font="Georgia"`, minimum 26pt).

## Beat plan

B00 - Volatile memory crash: dirty pages in RAM lost on power failure before reaching disk.  
B01 - Write-Ahead Log concept: sequential append-only log written before modifying in-memory pages.  
B02 - WAL record anatomy: LSN, transaction ID, page delta, and CRC32 checksum fields.  
B03 - fsync durability boundary: flushing WAL buffer past OS cache to physical disk before client ACK.  
B04 - Redo crash recovery: scanning WAL forward from checkpoint to replay committed records and skip uncommitted ones.  
B05 - Checkpointing and truncation: flushing dirty pages to advance checkpoint LSN and recycle old WAL segments.  
B06 - Group commit batching: coalescing concurrent transactions into one sequential write and single fsync.  
B07 - Production WAL architecture: primary engine durability plus real-time WAL streaming to standby replicas.  
B08 - Branded Humanitarians AI outro card.
