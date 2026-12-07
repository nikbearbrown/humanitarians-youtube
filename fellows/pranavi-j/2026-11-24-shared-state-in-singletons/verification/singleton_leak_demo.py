"""
Real, reproducible local demo of the general pattern this video teaches:
"shared mutable state in singletons" -- a singleton meant to serve many
independent requests silently accumulates state across them unless each
call explicitly resets what it owns.

This is a GENERALIZED, minimal version of a real, already-fixed bug found
this week in a reference project's RAG backend (G1,
mycroft/scripts/mycroft-main/Core_Components/Regulatory_QA/backend/app/rag.py,
RegulatoryRAG.build_vectorstore() -- see FACTCHECK.md / BEAT-SHEET.md for the
honest real-world tie-in). This script does NOT import or run any mycroft
code; mycroft is read-only reference for this build. Instead it reproduces
the SAME real, concrete, third-party mechanism directly with the real
`chromadb` library (the exact library rag.py's Chroma wrapper sits on top
of), using two small, from-scratch classes written for teaching clarity:

  NaiveRebuildStore   -- the bug pattern. `rebuild()` constructs a brand new
                         `chromadb.Client()` every call -- the Python object
                         LOOKS fresh (new id(), new attribute) -- but
                         chromadb's `SharedSystemClient` caches the
                         underlying in-memory system by a hash of its
                         Settings, so every "fresh" client in the same
                         process resolves to the SAME underlying system.
                         `get_or_create_collection(same_name)` therefore
                         returns the SAME collection every call. New items
                         are added with fresh ids, never replacing anything,
                         so every previous call's items stay in the
                         collection indefinitely.

  ExplicitResetStore  -- the fix pattern. Before rebuilding, it explicitly
                         deletes the stale collection it owns from the
                         previous call -- the same one-line fix G1 applied
                         to rag.py's build_vectorstore(). Enforces the
                         request/process boundary explicitly instead of
                         trusting the constructor call to imply isolation.

Both classes are used as a MODULE-LEVEL SINGLETON (one instance, `_STORE`,
constructed once, reused across every simulated "request" below) -- exactly
the shape a process-wide RAG engine / model wrapper / DB-connection manager
singleton takes in a real backend.

Scenario (mirrors a completely ordinary multi-turn RAG session):
  Request 1: a user selects "Feed Set A" (one document, about an SEC fraud
             enforcement action against "Acme Corp") and asks a question.
  Request 2: the user deselects Feed A, selects a totally different,
             unrelated "Feed Set B" (one document, about a routine CFTC
             margin-rule update) and asks a question about Feed A's topic
             anyway (realistic -- a careless or malicious follow-up, or
             just a confused user re-asking an old question).

Run with:  python3 singleton_leak_demo.py
Captured real output of this exact run: demo_output.txt (same directory).
Environment: real chromadb 1.5.9 installed in a local venv
(/private/tmp/claude-501/-Users-pranavijs-humanitarians-youtube/
f7122e6c-e7d3-4d47-99ae-356393bcc460/scratchpad/chroma_probe/venv), the same
venv used to verify G1 itself. No numbers below are hypothetical -- every
number printed comes from this exact script actually executing chromadb's
real collection/query machinery.
"""

import chromadb


# ---------------------------------------------------------------------------
# Pattern 1: the bug. Looks like a fresh rebuild. Isn't.
# ---------------------------------------------------------------------------
class NaiveRebuildStore:
    """A naive singleton wrapper: `rebuild()` LOOKS like it creates an
    isolated, from-scratch vectorstore every call (new client object,
    freshly-named local variable, no explicit persistence) -- a method name
    and a constructor call that strongly imply isolation. It does not
    enforce that boundary explicitly, so it inherits whatever the
    underlying library decides on its own."""

    COLLECTION_NAME = "demo_naive"

    def __init__(self):
        self.collection = None

    def rebuild(self, texts, ids):
        # A brand new Python object every call -- looks isolated.
        client = chromadb.Client()
        # chromadb's SharedSystemClient resolves this to the SAME cached
        # in-memory system as every other default-Settings() client in this
        # process, so get_or_create_collection(same name) returns the SAME
        # collection every time, not a new one.
        self.collection = client.get_or_create_collection(self.COLLECTION_NAME)
        self.collection.add(documents=texts, ids=ids)

    def count(self):
        return self.collection.count()

    def query(self, text, n_results=5):
        return self.collection.query(query_texts=[text], n_results=n_results)


# ---------------------------------------------------------------------------
# Pattern 2: the fix. Explicitly enforces the request boundary.
# ---------------------------------------------------------------------------
class ExplicitResetStore:
    """Same naive-looking `rebuild()` call shape, but explicitly deletes the
    collection it owns from any PRIOR call before rebuilding -- the same
    one-line fix G1 applied to mycroft's rag.py. Isolation is now an
    explicit, enforced action, not an assumption resting on the constructor
    call's name."""

    COLLECTION_NAME = "demo_fixed"

    def __init__(self):
        self.collection = None
        self._client = chromadb.Client()

    def rebuild(self, texts, ids):
        if self.collection is not None:
            self._client.delete_collection(self.COLLECTION_NAME)
        self.collection = self._client.get_or_create_collection(self.COLLECTION_NAME)
        self.collection.add(documents=texts, ids=ids)

    def count(self):
        return self.collection.count()

    def query(self, text, n_results=5):
        return self.collection.query(query_texts=[text], n_results=n_results)


FEED_A_DOC = "SEC enforcement action: Acme Corp charged with accounting fraud, $4.2M settlement."
FEED_A_ID = "feedA-doc1"

FEED_B_DOC = "CFTC routine margin rule update affecting commodity futures clearing members."
FEED_B_ID = "feedB-doc1"

QUESTION_ABOUT_FEED_A = "Tell me about the Acme Corp fraud enforcement action"


def run_scenario(store, label):
    print(f"\n{'=' * 70}")
    print(f"  {label}")
    print(f"{'=' * 70}")

    # Request 1: user selects Feed Set A only.
    store.rebuild(texts=[FEED_A_DOC], ids=[FEED_A_ID])
    count_after_1 = store.count()
    print(f"Request 1 (Feed Set A selected) -- collection count: {count_after_1}")

    # Request 2: user DESELECTS Feed A, selects a totally different Feed Set B.
    store.rebuild(texts=[FEED_B_DOC], ids=[FEED_B_ID])
    count_after_2 = store.count()
    expected = 1
    print(f"Request 2 (Feed Set B selected, Feed A deselected) -- "
          f"collection count: {count_after_2} (expected if isolated: {expected})")

    # The actual symptom: ask Request 2's "fresh" store a question about
    # Feed A's topic, even though the user only selected Feed B this turn.
    results = store.query(QUESTION_ABOUT_FEED_A, n_results=5)
    returned_ids = results["ids"][0]
    print(f"Request 2 similarity_search('{QUESTION_ABOUT_FEED_A}') returned ids: {returned_ids}")

    leaked = FEED_A_ID in returned_ids
    print(f"Feed A (deselected, PRIOR request) leaked into Feed-B-only request: {leaked}")

    return {
        "count_after_request_1": count_after_1,
        "count_after_request_2": count_after_2,
        "returned_ids": returned_ids,
        "leaked": leaked,
    }


if __name__ == "__main__":
    print("Real local demo -- singleton_leak_demo.py")
    print("chromadb version:", chromadb.__version__)

    # Each store is constructed ONCE and reused across both "requests" --
    # exactly how a module-level singleton serves many independent calls in
    # a real backend process.
    naive_store = NaiveRebuildStore()
    fixed_store = ExplicitResetStore()

    naive_result = run_scenario(naive_store, "PATTERN 1: NaiveRebuildStore (the bug -- looks fresh, isn't)")
    fixed_result = run_scenario(fixed_store, "PATTERN 2: ExplicitResetStore (the fix -- explicit reset enforced)")

    print(f"\n{'=' * 70}")
    print("  SUMMARY (both real runs, same process, same two-request scenario)")
    print(f"{'=' * 70}")
    print(f"NaiveRebuildStore  -- request-2 count: {naive_result['count_after_request_2']} "
          f"(1 if isolated) -- Feed A leaked: {naive_result['leaked']}")
    print(f"ExplicitResetStore -- request-2 count: {fixed_result['count_after_request_2']} "
          f"(1 if isolated) -- Feed A leaked: {fixed_result['leaked']}")

    assert naive_result["count_after_request_2"] == 2, "expected the naive pattern to accumulate to 2"
    assert naive_result["leaked"] is True, "expected the naive pattern to leak Feed A"
    assert fixed_result["count_after_request_2"] == 1, "expected the fixed pattern to reset to 1"
    assert fixed_result["leaked"] is False, "expected the fixed pattern to NOT leak Feed A"
    print("\nAll assertions passed: contamination reproduced in Pattern 1, absent in Pattern 2.")
