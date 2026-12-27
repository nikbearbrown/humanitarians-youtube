# Fact Check: How Idempotency Keys Prevent Duplicate Charges

1. **Duplicate Charge on Network Timeout (B00):**
   - `POST` payment endpoints are not inherently idempotent; if a client times out before receiving the HTTP response and retries, the server may process the charge twice.
2. **Idempotency Key Semantics (B01):**
   - An idempotency key (e.g., `Idempotency-Key` HTTP header) uniquely identifies a logical mutation so retries execute the side effect at most once and return the same result.
3. **Client-Generated UUIDs (B02):**
   - Clients generate a fresh UUIDv4 (or equivalent high-entropy token) per distinct logical operation, reuse it across all retries of that operation, and generate a new key for a new purchase.
4. **Atomic Check-and-Lock (B03):**
   - Before executing side effects, the server atomically inserts `(key, status=IN_PROGRESS)` (e.g., Postgres `INSERT ... ON CONFLICT DO NOTHING` or Redis `SET NX`). Concurrent duplicate requests receive `409 Conflict` or wait rather than racing.
5. **Cached Response Replay (B04):**
   - After completing the mutation, the server persists the HTTP status code and serialized JSON response body with the key. Subsequent retries bypass the ledger and replay the stored response.
6. **Payload Mismatch Protection (B05):**
   - Hashing/fingerprinting the request body alongside the key prevents accidental key reuse with different parameters, returning `422 Unprocessable Entity` (or `400`/`409`) on mismatch.
7. **Key Expiration / TTL (B06):**
   - Production payment APIs (such as Stripe, which automatically prunes keys after 24 hours) apply a TTL to idempotency records to bound storage growth.
8. **Production Pattern (B07):**
   - Stripe, Adyen, and similar payment processors combine atomic in-flight locking, request payload fingerprinting, and cached response replay for safe retries.
