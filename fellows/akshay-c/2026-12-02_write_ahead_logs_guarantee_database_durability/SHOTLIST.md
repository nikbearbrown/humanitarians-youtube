# SHOTLIST - How Write-Ahead Logs Guarantee Database Durability

| Beat | Act | Visual Subject | Motion Type | Primary Source |
|---|---|---|---|---|
| B00 | PROBLEM | Volatile Memory Crash: Dirty pages in RAM lost on power failure before reaching disk | annotate | manim |
| B01 | CONCEPT | Write-Ahead Log Concept: Sequential append-only log written before modifying in-memory pages | annotate | manim |
| B02 | LOG_RECORD | WAL Record Anatomy: Monotonic LSN, Transaction ID, byte delta, and CRC32 checksum | annotate | manim |
| B03 | DURABILITY | fsync Durability Boundary: Flushing WAL buffer past OS page cache to disk before ACK | annotate | manim |
| B04 | CRASH_RECOVERY | Redo Crash Recovery: Scanning WAL forward from checkpoint to replay committed records | annotate | manim |
| B05 | CHECKPOINTING | Checkpointing & Truncation: Flushing dirty pages to advance checkpoint LSN and recycle WAL | annotate | manim |
| B06 | GROUP_COMMIT | Group Commit Batching: Coalescing concurrent transactions into one sequential write and fsync | annotate | manim |
| B07 | PRODUCTION_WAL | Production WAL Architecture: Primary DB durability plus real-time WAL streaming to replicas | hold | manim |
| B08 | OUTRO | Branded Humanitarians AI closing title card | hold | remotion |
