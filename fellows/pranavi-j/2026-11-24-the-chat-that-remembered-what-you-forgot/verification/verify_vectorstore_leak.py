#!/usr/bin/env python3
"""
verify_vectorstore_leak.py — live reproduction of G1 (rag.py's RegulatoryRAG.
build_vectorstore() reusing a stale chromadb collection across chat turns).

Run with the REAL chromadb + langchain-community + langchain-core packages
(not installed in this machine's main interpreter — see FRICTIONAL.md for the
isolated venv used this session):

    python3 -I verification/verify_vectorstore_leak.py

This script does NOT import anything from the mycroft repo (no sys.path
hacks, no live Ollama/HTTP call, no Postgres connection — G1 is an in-process
state bug, not a DB-rooted one, per G1-VERIFICATION.md's own framing). It
reproduces build_vectorstore()'s exact pre-fix and post-fix BODY — copied
verbatim below as two stub methods on StubRAG — using the real
`langchain_community.vectorstores.Chroma` and a real `chromadb.Client()`
built the exact same way `Chroma.__init__` builds one (chromadb.Client(
chromadb.config.Settings()), no client passed), so the SharedSystemClient
caching behavior this bug depends on is the REAL library behavior, not a
mock. The only stand-in: `DeterministicFakeEmbedding` (langchain_core) in
place of the real `HuggingFaceEmbeddings` — same reason G1-VERIFICATION.md's
own harness used a stub embedding: no network access needed to download a
HF model, and FakeEmbedding's determinism makes similarity_search outcomes
reproducible and auditable, while the actual bug (chromadb's
SharedSystemClient collection-caching) lives entirely below the embedding
layer and is untouched by this substitution.

Two simulated chat turns, disjoint feed content, mirroring an ordinary
multi-turn session: Turn 1 selects Feed A only, asks a question. Turn 2
deselects Feed A, selects Feed B only (unrelated content), asks a question.
"""
import subprocess
import sys

from langchain_core.documents import Document
from langchain_core.embeddings import DeterministicFakeEmbedding
from langchain_community.vectorstores import Chroma

FEED_A_TEXT = "Feed A: SEC Rule 10b5-1 insider trading plan amendments, filed 2026-07-14."
FEED_B_TEXT = "Feed B: FINRA Regulatory Notice on margin requirements for crypto ETPs, filed 2026-11-20."

COLLECTION_NAME = "regulatory_feeds"


class StubRAG:
    """Mirrors RegulatoryRAG's exact relevant state and the exact body of
    build_vectorstore() — pre-fix and post-fix versions as separate methods
    so both can be exercised in one process without one fix masking the
    other's test. create_documents()/query()'s prompt-construction/Ollama
    call are NOT reproduced here — out of scope for this bug, per
    G1-VERIFICATION.md's own "What's NOT touched" section."""

    def __init__(self, embeddings):
        self.embeddings = embeddings
        self.vectorstore = None

    def build_vectorstore_PREFIX(self, documents):
        """Verbatim pre-fix body of RegulatoryRAG.build_vectorstore()."""
        self.vectorstore = Chroma.from_documents(
            documents=documents,
            embedding=self.embeddings,
            collection_name=COLLECTION_NAME,
            persist_directory=None,
        )

    def build_vectorstore_POSTFIX(self, documents):
        """Verbatim post-fix body (the committed ae470ff fix) of
        RegulatoryRAG.build_vectorstore()."""
        if self.vectorstore is not None:
            self.vectorstore._client.delete_collection(COLLECTION_NAME)
        self.vectorstore = Chroma.from_documents(
            documents=documents,
            embedding=self.embeddings,
            collection_name=COLLECTION_NAME,
            persist_directory=None,
        )


def run_scenario(label, build_method_name):
    print(f"\n=== {label} ===")
    embeddings = DeterministicFakeEmbedding(size=32)
    rag = StubRAG(embeddings)
    build = getattr(rag, build_method_name)

    # Turn 1: user selects Feed A only, asks a question.
    doc_a = Document(page_content=FEED_A_TEXT, metadata={"feed_id": "A", "title": "Feed A"})
    build([doc_a])
    count_after_turn1 = rag.vectorstore._collection.count()
    print(f"Turn 1 (Feed A selected) — collection count: {count_after_turn1}")

    # Turn 2: user DESELECTS Feed A, selects Feed B only (disjoint, unrelated
    # content), asks a new question. A real chat session, zero overlap.
    doc_b = Document(page_content=FEED_B_TEXT, metadata={"feed_id": "B", "title": "Feed B"})
    build([doc_b])
    count_after_turn2 = rag.vectorstore._collection.count()
    print(f"Turn 2 (Feed A deselected, Feed B selected) — collection count: {count_after_turn2}")

    # The leak check: a Feed-A-specific similarity_search run DURING the
    # Feed-B-only turn. In a correctly isolated turn this must return ONLY
    # Feed B's document — Feed A was explicitly deselected.
    results = rag.vectorstore.similarity_search(FEED_A_TEXT, k=5)
    returned_feed_ids = sorted({d.metadata["feed_id"] for d in results})
    print(f"Feed-A-specific similarity_search during Feed-B-only turn -> "
          f"feed_ids returned: {returned_feed_ids} ({len(results)} doc(s))")

    leaked = "A" in returned_feed_ids
    print(f"Feed A document leaked into Feed-B-only turn's results: {leaked}")
    return count_after_turn1, count_after_turn2, returned_feed_ids, leaked


def _run_in_subprocess(scenario):
    """chromadb's SharedSystemClient cache (the mechanism this whole bug
    depends on) is keyed and held at PROCESS scope, not instance scope — a
    first honest run of this script (kept in FRICTIONAL.md) ran both
    scenarios back-to-back in ONE process and caught this concretely: the
    POST-FIX scenario's own turn-1 collection came back with 3 documents,
    not 1, because the PRE-FIX scenario's leftover 2 documents were still
    sitting in the SAME process-wide shared collection — a fresh StubRAG
    instance (self.vectorstore = None) does NOT get a fresh chromadb
    collection, which is exactly the bug's point. That is correct, real
    chromadb behavior, not a test bug — but it would make the two scenarios'
    numbers interfere with each other, so each scenario below runs in its
    OWN subprocess (a new interpreter -> a new process -> chromadb's
    SharedSystemClient cache starts genuinely empty), matching how the real
    bug actually manifests across independent backend process lifetimes
    while keeping this script's two demonstration runs cleanly isolated
    from each other."""
    proc = subprocess.run(
        [sys.executable, "-I", __file__, "--scenario", scenario],
        capture_output=True, text=True, check=True,
    )
    print(proc.stdout, end="")
    if proc.stderr.strip():
        sys.stderr.write(proc.stderr)
    lines = [l for l in proc.stdout.splitlines() if l.startswith("RESULT:")]
    assert len(lines) == 1, f"expected exactly one RESULT line, got {lines!r}"
    c1, c2, ids_csv, leaked = lines[0].split(":")[1:]
    ids = ids_csv.split(",") if ids_csv else []
    return int(c1), int(c2), ids, leaked == "True"


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--scenario":
        scenario = sys.argv[2]
        method = "build_vectorstore_PREFIX" if scenario == "prefix" else "build_vectorstore_POSTFIX"
        c1, c2, ids, leaked = run_scenario(scenario.upper(), method)
        print(f"RESULT:{c1}:{c2}:{','.join(ids)}:{leaked}")
        return

    assertions = []

    print("#" * 70)
    print("PRE-FIX reproduction (build_vectorstore_PREFIX — real committed bug body)")
    print("#" * 70)
    c1_pre, c2_pre, ids_pre, leaked_pre = _run_in_subprocess("prefix")

    assertions.append(("pre-fix turn1 collection count == 1", c1_pre == 1))
    assertions.append(("pre-fix turn2 collection count == 2 (NOT reset — the bug)", c2_pre == 2))
    assertions.append(("pre-fix Feed-B-turn query returns Feed A's doc (the leak)", "A" in ids_pre))
    assertions.append(("pre-fix leaked flag is True", leaked_pre is True))

    print()
    print("#" * 70)
    print("POST-FIX reproduction (build_vectorstore_POSTFIX — the committed ae470ff fix)")
    print("#" * 70)
    c1_post, c2_post, ids_post, leaked_post = _run_in_subprocess("postfix")

    assertions.append(("post-fix turn1 collection count == 1", c1_post == 1))
    assertions.append(("post-fix turn2 collection count == 1 (correctly reset)", c2_post == 1))
    assertions.append(("post-fix Feed-B-turn query returns ONLY Feed B (['B'])", ids_post == ["B"]))
    assertions.append(("post-fix leaked flag is False", leaked_post is False))

    print()
    print("#" * 70)
    print("ASSERTIONS")
    print("#" * 70)
    passed = 0
    for description, ok in assertions:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {description}")
        passed += int(ok)

    total = len(assertions)
    print(f"\n{passed} / {total} assertions pass")

    print("\nSUMMARY TABLE")
    print(f"{'scenario':<10} {'turn1_count':<12} {'turn2_count':<12} {'feed_ids_returned':<20} {'leaked'}")
    print(f"{'pre-fix':<10} {c1_pre:<12} {c2_pre:<12} {str(ids_pre):<20} {leaked_pre}")
    print(f"{'post-fix':<10} {c1_post:<12} {c2_post:<12} {str(ids_post):<20} {leaked_post}")

    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
