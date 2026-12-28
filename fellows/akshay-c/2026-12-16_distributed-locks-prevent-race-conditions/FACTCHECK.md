# Fact Check: How Distributed Locks Prevent Race Conditions

1. **Read-Modify-Write Race Condition (B00):**
   - Concurrent read-modify-write sequences across independent application servers without mutual exclusion can read the same stale value and overwrite each other's updates (lost update anomaly).
2. **Local Mutex vs Distributed Lock (B01):**
   - Process-local mutexes (e.g., `pthread_mutex`, `threading.Lock`) only synchronize threads within a single OS process/host. Coordinating across multiple hosts requires an external shared lock service.
3. **Leases / TTL (B02):**
   - Holding a lock without a Time-To-Live (TTL) causes indefinite deadlock if the lock-holding process crashes or disconnects before releasing. Leases ensure automatic expiration.
4. **Atomic Acquire & Owner-Verified Release (B03):**
   - Redis `SET resource_name my_random_value NX PX 30000` atomically sets the key only if it does not exist (`NX`) with a millisecond expiration (`PX`).
   - Releasing requires an atomic Lua script that checks `redis.call("get", KEYS[1]) == ARGV[1]` before `DEL`, preventing a slow worker from deleting another worker's newly acquired lock.
5. **GC Pause / Stale Lock Hazard (B04):**
   - As documented by Martin Kleppmann ("How to do distributed locking"), a long stop-the-world GC pause or network delay can cause a client's lease to expire while it still believes it holds the lock, leading to concurrent writes.
6. **Fencing Tokens (B05):**
   - A monotonically increasing integer (fencing token) issued by the lock service on every grant allows the downstream storage layer to reject any write with a token smaller than the highest token it has already processed.
7. **Single-Node vs Consensus (B06):**
   - Asynchronous primary-replica Redis failover can lose an acknowledged lock if the primary crashes before replication. Consensus-backed coordinators (e.g., etcd, ZooKeeper using Raft/Zab) replicate state across a quorum before acknowledging.
8. **Production Pattern (B07):**
   - Combine short leases with background renewal heartbeats (watchdog), unique random owner tokens verified via Lua on release, and storage-layer fencing tokens for safety.
