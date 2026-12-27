# Shotlist: How Idempotency Keys Prevent Duplicate Charges

| Beat | Act | Scene / Pattern | Visual Summary |
|---|---|---|---|
| B00 | PROBLEM | `B00_DuplicateChargeChaos` | Client timeout + retry on `POST /charge $50` -> `$100` Double Charge |
| B01 | CONCEPT | `B01_IdempotencyKeyConcept` | `Idempotency-Key: uuid-9f3a` deduplicates retries -> Charged Once (`$50`) |
| B02 | CLIENT_UUID | `B02_ClientGeneratedUUID` | Order `#101` retries reuse `uuid-A`; Order `#102` uses fresh `uuid-B` |
| B03 | ATOMIC_LOCK | `B03_AtomicCheckAndLock` | Atomic `INSERT` sets `IN_PROGRESS`; concurrent retry gets `409 Conflict` |
| B04 | CACHED_REPLAY | `B04_CachedResponseReplay` | Stored `200 OK` JSON replayed on retry without hitting ledger |
| B05 | PAYLOAD_GUARD | `B05_PayloadMismatchGuard` | Same key with `$99` vs `$50` payload hash mismatch -> `422 Error` |
| B06 | TTL_EXPIRY | `B06_KeyTTLExpiration` | `24h TTL` auto-purges expired keys to keep store bounded |
| B07 | PRODUCTION_PATTERN | `B07_ProductionIdempotencyFlow` | Three pillars: Atomic Lock, Payload Hash, Cached Replay |
| B08 | OUTRO | `ClaudeTitleOutro` | Remotion Humanitarians AI closing card |
