# Shotlist: How Distributed Locks Prevent Race Conditions

| Beat | Act | Scene / Pattern | Visual Summary |
|---|---|---|---|
| B00 | PROBLEM | `B00_ConcurrentRaceCondition` | Worker A & B both read `stock = 1` and write `stock = 0` -> Lost Update / Oversold |
| B01 | CONCEPT | `B01_DistributedLockConcept` | App 1, 2, 3 coordinate through Distributed Lock Coordinator; only App 1 enters DB |
| B02 | LEASE_TTL | `B02_LeaseTTLRecovery` | No TTL = permanent deadlock on crash vs TTL lease auto-expiry & recovery |
| B03 | ATOMIC_ACQUIRE | `B03_AtomicAcquireRelease` | `SET key uuid NX PX 30000` acquire + Lua `GET == uuid -> DEL` release |
| B04 | STALE_LOCK_RACE | `B04_StaleWorkerGCPause` | Worker A GC pause > TTL -> B acquires lock -> stale A overwrites DB |
| B05 | FENCING_TOKENS | `B05_FencingTokens` | Token `#33` (A) vs `#34` (B); Storage accepts `#34` and rejects stale `#33` |
| B06 | CONSENSUS_TRADEOFF | `B06_ConsensusVsSingleNode` | Single-node Redis async failover risk vs Raft Quorum (`etcd` / `ZooKeeper`) |
| B07 | PRODUCTION_PATTERN | `B07_ProductionArchitecture` | Three pillars: Heartbeat Leases, Lua Owner Release, Storage Fencing |
| B08 | OUTRO | `ClaudeTitleOutro` | Remotion Humanitarians AI closing card |
