#!/usr/bin/env python3
"""Author beat_sheet.json for hai-finding-the-right-page — kid-friendly RAG cut.

Subject: a from-scratch retrieval-augmented-generation notebook. 120 invented
products, a 240-question golden set with 30 unanswerable ones, and an evaluation
harness that grades every choice separately: how documents are chunked, keyword
search against a trained bi-encoder, fusing the two, and whether the reader knows
when to say "I don't know". This reel TEACHES.

Two measured surprises carry the reel:

  1. Sentence chunks score ZERO at recall@5, because "it weighs 2.7 kg" names
     nothing. Writing the product name onto every chunk takes it to 71%.
  2. The careful reader is NOT a safety-versus-accuracy trade. It answers none
     of the 30 made-up questions where the eager reader answers almost all of
     them, AND it is more accurate (95% against 93%).

Figures parsed from recorded outputs under assertions. No individual named.
"""
import json
import re
from pathlib import Path

NB = Path(r"C:\Users\sawan\OneDrive\Desktop\dumps + 1\files\rag_from_scratch.ipynb")
OUT = Path(__file__).resolve().parent / "beat_sheet.json"
WPS = 3.00
DENSE_MIN_S = 13.0
DENSE = {"KidStickyNotes", "KidTwoSearchers", "KidBothTogether",
         "KidEagerVsCareful", "KidRagBoard", "ClaudeVerdictArtifact"}

nb = json.loads(NB.read_text(encoding="utf-8"))
ALL = "\n".join(
    "".join("".join(o.get("text", [])) for o in c.get("outputs", [])
            if o.get("output_type") == "stream")
    for c in nb["cells"])


def one(pattern, name, cast=str):
    m = re.search(pattern, ALL, re.M)
    assert m, f"could not parse {name}"
    return cast(m.group(1).replace(",", ""))


def retriever(label):
    """Parse one show() line into whole-percent integers."""
    m = re.search(
        rf"^{re.escape(label)}\s+R@1 (\d+)%\s+R@3 (\d+)%\s+R@5 (\d+)%\s+MRR ([\d.]+)\s+"
        rf"\|\s+R@5 by kind: literal (\d+)%\s+synonym (\d+)%\s+code (\d+)%",
        ALL, re.M)
    assert m, f"could not parse retriever row {label!r}"
    return dict(r1=int(m.group(1)), r3=int(m.group(2)), r5=int(m.group(3)),
                mrr=float(m.group(4)), literal=int(m.group(5)),
                syn=int(m.group(6)), code=int(m.group(7)))


def e2e(label, mode):
    """Parse one row of the end-to-end reader table."""
    m = re.search(rf"^{re.escape(label)}\s+{mode}\s+(\d+)%\s+(\d+)%\s+(\d+)%\s+(\d+)%",
                  ALL, re.M)
    assert m, f"could not parse end-to-end row {label!r}/{mode}"
    return dict(acc=int(m.group(1)), wrong=int(m.group(2)),
                dunno=int(m.group(3)), fake=int(m.group(4)))


# ── corpus and golden set ─────────────────────────────────────────────────
N_PROD = one(r"^(\d+) products\.", "product count", int)
N_CHUNK = one(r"^sentence\s+(\d+) chunks", "sentence chunk count", int)
N_DOC_CHUNK = one(r"^whole document\s+(\d+) chunks", "document chunk count", int)
N_GOLD = one(r"^golden set: (\d+) answerable", "golden set size", int)
N_FAKE = one(r"golden set: \d+ answerable questions \+ (\d+) unanswerable", "fake count", int)
N_TRAIN = one(r"^(\d+) training pairs about products", "training pair count", int)

# ── retrieval ─────────────────────────────────────────────────────────────
SENT = retriever("BM25, sentence")
TITLE = retriever("BM25, sentence + title")
WHOLE = retriever("BM25, whole document")
BM = retriever("BM25")
DN = retriever("dense")
HY = retriever("hybrid RRF")

# ── end to end ────────────────────────────────────────────────────────────
E2E = {(lbl, md): e2e(lbl, md)
       for lbl in ("BM25", "dense", "hybrid RRF") for md in ("naive", "careful")}

# ── assertions that encode the ARGUMENT, not just the values ──────────────
assert SENT["r5"] <= 1, SENT                       # nameless chunks really do score zero
assert TITLE["r5"] - SENT["r5"] >= 60, (SENT, TITLE)   # the title trick is the big one
assert BM["code"] > BM["syn"], BM                  # keyword search: good at codes, weak on synonyms
assert DN["syn"] > DN["code"], DN                  # the embedding model is the exact opposite
assert HY["code"] >= BM["code"], (BM, HY)          # fusion keeps the keyword strength
assert HY["syn"] > BM["syn"], (BM, HY)             # and gains most of the meaning strength
assert HY["r5"] > max(BM["r5"], DN["r5"]), (BM, DN, HY)   # and beats either one alone
assert E2E[("dense", "naive")]["fake"] >= 90, E2E  # the eager reader answers made-up questions
assert E2E[("hybrid RRF", "careful")]["fake"] == 0, E2E   # the careful one answers none
assert (E2E[("hybrid RRF", "careful")]["acc"]
        > E2E[("hybrid RRF", "naive")]["acc"]), E2E       # careful is MORE accurate, not a trade
assert E2E[("BM25", "naive")] == E2E[("BM25", "careful")], E2E
#      ^ BM25's apparent "safety" is identical careful or not: it is a blind spot, not judgement

print(f"[nb] {N_PROD} products · {N_CHUNK} sentence chunks · {N_DOC_CHUNK} whole-document chunks")
print(f"[nb] golden set {N_GOLD} answerable + {N_FAKE} unanswerable · {N_TRAIN} training pairs")
print(f"[nb] BM25 sentence R@5 {SENT['r5']}% → +title {TITLE['r5']}% → whole doc {WHOLE['r5']}%")
print(f"[nb] BM25 code {BM['code']}% / syn {BM['syn']}%  ·  dense code {DN['code']}% / syn {DN['syn']}%")
print(f"[nb] hybrid code {HY['code']}% / syn {HY['syn']}% · R@5 {HY['r5']}% · MRR {HY['mrr']}")
for k, v in E2E.items():
    print(f"[nb] {k[0]:11s} {k[1]:8s} acc {v['acc']}% wrong {v['wrong']}% "
          f"dunno {v['dunno']}% fake {v['fake']}%")

B = []


def add(bid, act, text, pattern, props, motion="illustrate"):
    B.append({
        "beat_id": bid, "act": act, "narration_text": text,
        "shot": {"type": "GRAPHIC", "source": "remotion", "motion": motion,
                 "remotion": {"pattern": pattern, "props": props}},
        "estimated_duration_s": round(len(text.split()) / WPS, 1),
        "audio_file": f"mp3/beat-{bid}.mp3",
    })


def stmt(bid, act, text, eyebrow, headline, kicker="", motion="fade"):
    add(bid, act, text, "IdxStatement",
        {"eyebrow": eyebrow, "headline": headline, "kicker": kicker}, motion)


add("B00", "ASK",
    "Here is a machine that has read an enormous amount, but has never seen your school's rule book. "
    "This is Humanitarians AI. Ask it about that book and it will invent something that sounds exactly right. "
    "Today we fix that by letting it look things up — and the interesting part is everything "
    "that goes wrong on the way.",
    "ClaudeComposerAsk",
    {"greeting": "Let it look things up.", "topic": "FINDING THE RIGHT PAGE",
     "segment": "Finding the Right Page",
     "command": ("Explain retrieval-augmented generation for children. Show me where it actually breaks: "
                 "how the pages are cut up, which search finds them, and whether the answerer knows "
                 "when to say I don't know."),
     "runningText": "opening the notebook…",
     "folderLabel": "@HumanitariansAI",
     "output": ["cut the pages up wrongly and it finds nothing",
                "two searchers, each bad at what the other is good at",
                "the careful answerer is the accurate one too"]},
    "type-on")

stmt("B01", "PROBLEM",
     "A machine like this only knows what it read while it was being built. "
     "Anything newer, or private to you, it has simply never seen. "
     "And the bad habit is not going quiet. It is answering anyway, "
     "in exactly the same confident voice.",
     "WHAT IT HAS NEVER READ", "It does not go quiet. It makes something up.",
     "and it sounds exactly as sure either way")

stmt("B02", "IDEA",
     "So we turn it into an open book exam. Before it answers anything, we search a pile of documents "
     "for the few bits most likely to hold the answer, paste those onto the question, "
     "and tell it to use those and nothing else. "
     "Almost every company chatbot you have ever used works exactly like this.",
     "AN OPEN BOOK EXAM", "Find the right page first. Then answer from it.",
     "search, then read — never read from memory")

stmt("B03", "SETUP",
     f"To test it honestly we need facts no machine could possibly know already, "
     f"so the notebook invents {N_PROD} products for a company that does not exist. "
     f"Each one gets a short page: what it costs, how long the battery lasts, where it is made. "
     f"Then {N_GOLD} questions whose right answer and right page are both known in advance, "
     f"plus {N_FAKE} questions about products that were never invented at all.",
     "A WORLD IT HAS NEVER SEEN", f"{N_PROD} made-up products. {N_GOLD} questions with known answers.",
     f"and {N_FAKE} questions about things that do not exist")

add("B04", "CHUNK",
    "Now the first real decision, and it is the one people get wrong. "
    "The pages have to be cut into small pieces before we can search them. "
    "So cut each page into single sentences — small, neat, precise. "
    "And look what happens. One of those pieces says, it weighs two point seven kilograms. "
    "That is the answer. But the piece no longer says what weighs two point seven kilograms. "
    f"All {N_PROD} products have a sentence exactly like it, and nothing tells them apart.",
    "KidStickyNotes",
    {"bare": f"{SENT['r5']}%", "titled": f"{TITLE['r5']}%",
     "sample": "it weighs 2.7 kg .", "owner": "aurora lamp", "revealed": False},
    "stagger")

add("B05", "ZERO",
    f"The score for that is {SENT['r5']} percent. Not low. Zero. "
    "Out of two hundred and forty questions, the right piece almost never reaches the top five. "
    "Now change one thing: write the product's name at the top of every single piece. "
    f"Nothing else. Same search, same questions. It goes from {SENT['r5']} to {TITLE['r5']} percent.",
    "KidStickyNotes",
    {"bare": f"{SENT['r5']}%", "titled": f"{TITLE['r5']}%",
     "sample": "it weighs 2.7 kg .", "owner": "aurora lamp", "revealed": True},
    "stagger")

add("B06", "SEARCH",
    "With that fixed, how should we actually search? There are two ways, and they are genuinely different. "
    "The first matches letters: it hunts for the rare words the question and the page have in common. "
    "The second matches meaning: it was trained until questions and their answers sat close together, "
    "so it knows that guaranteed and warranty are the same idea even though they share no letters at all. "
    "Each one is excellent, and each one has a hole in it.",
    "KidTwoSearchers",
    {"wordCode": f"{BM['code']}%", "wordSyn": f"{BM['syn']}%",
     "meanCode": f"{DN['code']}%", "meanSyn": f"{DN['syn']}%",
     "wordCodeN": BM["code"] / 100, "wordSynN": BM["syn"] / 100,
     "meanCodeN": DN["code"] / 100, "meanSynN": DN["syn"] / 100},
    "stagger")

stmt("B07", "OPPOSITE",
     f"The letter matcher finds things by product code {BM['code']} percent of the time, because a code "
     f"is the rarest word there is — but only {BM['syn']} percent when the question uses different words. "
     f"The meaning matcher is the mirror image: {DN['syn']} percent on different words, "
     f"and only {DN['code']} percent on codes, because a code is a jumble it was never taught. "
     "They are not better and worse. They are bad at opposite things.",
     "MIRROR IMAGES", "Each one is blind exactly where the other can see.",
     "which is the most useful thing you can learn about two tools")

add("B08", "FUSE",
    "Which gives you the obvious move. Do not choose. Run both searches, and for every page add up "
    "how near the top each searcher put it. Anything one of them loved rises, "
    "and it needs no tuning and no clever weighting at all.",
    "KidBothTogether",
    {"rows": [
        {"label": "matching the letters", "code": f"{BM['code']}%", "syn": f"{BM['syn']}%",
         "codeN": BM["code"] / 100, "synN": BM["syn"] / 100, "hero": False},
        {"label": "matching the meaning", "code": f"{DN['code']}%", "syn": f"{DN['syn']}%",
         "codeN": DN["code"] / 100, "synN": DN["syn"] / 100, "hero": False},
        {"label": "both, added together", "code": f"{HY['code']}%", "syn": f"{HY['syn']}%",
         "codeN": HY["code"] / 100, "synN": HY["syn"] / 100, "hero": True}],
     "r5": f"{HY['r5']}%"},
    "stagger")

stmt("B09", "BEST",
     f"And it keeps almost everything. Codes go up to {HY['code']} percent — better than the letter "
     f"matcher managed alone. Different wording stays at {HY['syn']} percent, nearly all of what the "
     f"meaning matcher had. Overall the right page is in the top five {HY['r5']} percent of the time, "
     "against seventy-one and eighty-eight for the two on their own.",
     "BETTER THAN EITHER ONE", f"The right page is there {HY['r5']}% of the time.",
     "this is what almost every real system does")

stmt("B10", "HALF",
     "But finding the right page is only half of it. Something still has to read those pages and answer. "
     "That half goes wrong in a much worse way, because it is the half "
     "the person actually sees and believes.",
     "NOW THE READING", "A found page still has to be read honestly.",
     "and this is where confident nonsense comes from")

add("B11", "FAKE",
    "So here is the cruellest test in the whole notebook. We ask about a product that does not exist. "
    "There is no page for it anywhere. The eager reader takes the best page it was handed, sees a price "
    "on it, and reports that price — because it only ever asked, is there a price here. "
    "The careful reader asks one more question first: is this page actually about the thing I was asked about. "
    "It is not. So it says, I do not know.",
    "KidEagerVsCareful",
    {"question": "how much does the zephyr kettle cost ?",
     "grabbed": "194 dollars",
     "grabbedFrom": "[aurora lamp xw-1146] it costs 194 dollars .",
     "eagerFake": f"{E2E[('hybrid RRF', 'naive')]['fake']}%",
     "carefulFake": f"{E2E[('hybrid RRF', 'careful')]['fake']}%"},
    "stagger")

stmt("B12", "GAP",
     f"That one extra check is the difference between {E2E[('hybrid RRF', 'naive')]['fake']} percent "
     f"and {E2E[('hybrid RRF', 'careful')]['fake']}. Out of thirty questions about products nobody ever made, "
     "the eager reader confidently priced almost every one of them. "
     "The careful reader priced none. Not a few. None.",
     "THE ONE EXTRA QUESTION",
     f"{E2E[('hybrid RRF', 'naive')]['fake']}% becomes {E2E[('hybrid RRF', 'careful')]['fake']}%.",
     "is this page about the thing I was asked about?")

add("B13", "BOARD",
    "And now the thing I did not expect. Being careful is usually a trade — safer, but you give up "
    "something to get it. Here you give up nothing. Look along the rows. "
    f"The careful reader is also the most accurate one on the board, {E2E[('hybrid RRF', 'careful')]['acc']} percent "
    f"against {E2E[('hybrid RRF', 'naive')]['acc']}. Checking whose page it is did not cost accuracy. "
    "It was where some of the accuracy was hiding.",
    "KidRagBoard",
    {"rows": [
        {"label": "letters only, eager reader",
         "acc": f"{E2E[('BM25', 'naive')]['acc']}%", "accN": E2E[("BM25", "naive")]["acc"] / 100,
         "wrong": f"{E2E[('BM25', 'naive')]['wrong']}%", "dunno": f"{E2E[('BM25', 'naive')]['dunno']}%",
         "fake": f"{E2E[('BM25', 'naive')]['fake']}%", "fakeN": E2E[("BM25", "naive")]["fake"] / 100,
         "hero": False},
        {"label": "meaning only, eager reader",
         "acc": f"{E2E[('dense', 'naive')]['acc']}%", "accN": E2E[("dense", "naive")]["acc"] / 100,
         "wrong": f"{E2E[('dense', 'naive')]['wrong']}%", "dunno": f"{E2E[('dense', 'naive')]['dunno']}%",
         "fake": f"{E2E[('dense', 'naive')]['fake']}%", "fakeN": E2E[("dense", "naive")]["fake"] / 100,
         "hero": False},
        {"label": "meaning only, careful reader",
         "acc": f"{E2E[('dense', 'careful')]['acc']}%", "accN": E2E[("dense", "careful")]["acc"] / 100,
         "wrong": f"{E2E[('dense', 'careful')]['wrong']}%", "dunno": f"{E2E[('dense', 'careful')]['dunno']}%",
         "fake": f"{E2E[('dense', 'careful')]['fake']}%", "fakeN": E2E[("dense", "careful")]["fake"] / 100,
         "hero": False},
        {"label": "both searchers, eager reader",
         "acc": f"{E2E[('hybrid RRF', 'naive')]['acc']}%", "accN": E2E[("hybrid RRF", "naive")]["acc"] / 100,
         "wrong": f"{E2E[('hybrid RRF', 'naive')]['wrong']}%", "dunno": f"{E2E[('hybrid RRF', 'naive')]['dunno']}%",
         "fake": f"{E2E[('hybrid RRF', 'naive')]['fake']}%", "fakeN": E2E[("hybrid RRF", "naive")]["fake"] / 100,
         "hero": False},
        {"label": "both searchers, careful reader",
         "acc": f"{E2E[('hybrid RRF', 'careful')]['acc']}%", "accN": E2E[("hybrid RRF", "careful")]["acc"] / 100,
         "wrong": f"{E2E[('hybrid RRF', 'careful')]['wrong']}%", "dunno": f"{E2E[('hybrid RRF', 'careful')]['dunno']}%",
         "fake": f"{E2E[('hybrid RRF', 'careful')]['fake']}%", "fakeN": E2E[("hybrid RRF", "careful")]["fake"] / 100,
         "hero": True}]},
    "stagger")

stmt("B14", "TRAP",
     "One row on that board is a trap, and I nearly fell into it. The letter matcher never answers a "
     "made-up question either, and its eager and careful rows are identical. That looks like wisdom. "
     "It is not. The questions say cost, the pages say costs — so for a product that does not exist "
     "it never finds a price to misuse in the first place.",
     "A SAFETY THAT IS NOT ONE", "It is not being careful. It simply cannot see.",
     "identical whether it checks or not — that is the tell")

stmt("B14b", "TRAP",
     "And the very same blindness is why it misses so many real questions. "
     "Do not mistake a blind spot for good judgement. "
     "Note what actually did the work, too: not handing the reader more pages, "
     "which only gives an eager one more to grab by mistake. The checking.",
     "WHAT ACTUALLY FIXED IT", "The checking fixed it. Not more pages to read.",
     "give an eager reader more and it only gets bolder")

add("B16", "VERDICT",
    "So here is the whole thing on one card. A machine that cannot possibly know your documents, "
    "an open book exam to fix that, and three separate places it falls over quietly on the way there. "
    "Cut the pages up badly and the search finds nothing at all. Pick only one kind of search and you "
    "are blind to half the questions people actually ask. And let the answerer skip one small check, "
    "and it will happily put a price on something that was never made. "
    "Three traps, and every one of them measured rather than guessed at.",
    "ClaudeVerdictArtifact",
    {"artifactTitle": "Finding the right page",
     "artifactHeading": "What happened",
     "artifactLines": [
         f"The problem: it only knows what it read. Ask about anything else and it invents a confident answer.",
         f"The fix: search {N_PROD} pages first, paste the best few onto the question, answer only from those.",
         f"Trap one: cut pages into bare sentences and the score is {SENT['r5']}%. Write the name on each piece: {TITLE['r5']}%.",
         f"Trap two: letters find codes ({BM['code']}%) and miss rewording ({BM['syn']}%). Meaning does the exact opposite.",
         f"The fix for that: run both and add the rankings. Codes {HY['code']}%, rewording {HY['syn']}%, right page found {HY['r5']}%.",
         f"Trap three: an eager reader priced {E2E[('hybrid RRF', 'naive')]['fake']}% of products that do not exist. One check took it to {E2E[('hybrid RRF', 'careful')]['fake']}%.",
         f"The surprise: that check cost nothing. The careful reader is the most accurate too — {E2E[('hybrid RRF', 'careful')]['acc']}% against {E2E[('hybrid RRF', 'naive')]['acc']}%."]},
    "stagger")

add("B17", "YOURTURN",
    "Your turn, and this one you can use on anything. Next time something answers you with real "
    "confidence, ask it the smallest version of the question in this video: which page did that come from. "
    "Not because the answer is probably wrong. Most of the time it is fine. "
    "But a thing that can show you where it looked, and a thing that cannot, are two completely "
    "different kinds of thing — and the difference only shows up when you ask.",
    "ClaudeComposerAsk",
    {"greeting": "Ask where it looked.", "topic": "WHICH PAGE DID THAT COME FROM",
     "segment": "Your turn",
     "command": "Where did that answer come from? Show me the exact page.",
     "runningText": "the question that separates the two…",
     "folderLabel": "@HumanitariansAI",
     "output": ["a thing that can point at the page",
                "a thing that cannot",
                "they look identical until you ask"]},
    "type-on")

add("B18", "OUTRO",
    "Finding the right page. If you like the part where the clever fix turns out to be writing "
    "the name on the sticky note, subscribe. Humanitarians AI.",
    "ClaudeTitleOutro",
    {"title": "Finding the Right Page", "handle": "@HumanitariansAI"},
    "fade")

short = [(b["beat_id"], b["shot"]["remotion"]["pattern"], b["estimated_duration_s"])
         for b in B if b["shot"]["remotion"]["pattern"] in DENSE
         and b["estimated_duration_s"] < DENSE_MIN_S]
assert not short, f"dense scenes with too little narration: {short}"
print(f"[audit] all dense scenes >= {DENSE_MIN_S}s projected narration")

sheet = {
    "metadata": {
        "title": "Finding the Right Page",
        "slug": "hai-finding-the-right-page",
        "topic": "FINDING THE RIGHT PAGE",
        "register": "Teardown",
        "audience": "HAI",
        "brand": "claude",
        "voice": "HumanitariansAI",
        "engine": "kokoro",
        "palette": "claude",
        "style_preset": "claude",
        "ground": "#FAF9F5",
        "voice_kokoro": "af_bella",
        "channel": "humanitarians-ai",
        "handle": "@HumanitariansAI",
        "note": ("KID-FRIENDLY explainer of a from-scratch RAG notebook. TEACHES — the notebook "
                 "measures retrieval and reading SEPARATELY on a golden set, so the reel can show "
                 "that bare sentence chunks score 0% and that the careful reader is both more "
                 "honest and more accurate. 11 assertions, eight of which encode the argument; "
                 "one asserts that BM25's apparent safety is identical careful or not, i.e. a "
                 "blind spot rather than judgement. NO INDIVIDUAL NAMED. Bella."),
        "tags": ["RAG", "retrieval augmented generation", "BM25", "embeddings",
                 "hybrid search", "chunking", "hallucination", "golden set",
                 "explain like I'm ten", "kids", "Humanitarians AI"],
    },
    "beats": B,
}
OUT.write_text(json.dumps(sheet, indent=2, ensure_ascii=False), encoding="utf-8")

words = sum(len(b["narration_text"].split()) for b in B)
print(f"\nwrote {OUT}")
print(f"{len(B)} beats · {words} words · projected {words/WPS:.0f}s = {int(words/WPS)//60}m{int(words/WPS)%60:02d}s")
banned = ["chinmay", "chinmai", "chinme", "sawant", "savant"]
hits = [x for x in banned if x in json.dumps(sheet, ensure_ascii=False).lower()]
assert not hits, f"NAME CHECK FAILED: {hits}"
print("NAME CHECK: CLEAN")
print("animated scenes:", sum(1 for b in B if b["shot"]["remotion"]["pattern"].startswith("Kid")), "of", len(B))
