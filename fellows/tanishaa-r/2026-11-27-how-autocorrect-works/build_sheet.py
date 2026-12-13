"""build_sheet.py — writes beat_sheet.json for "How Autocorrect Guesses Your Word" from the
approved SCRIPT.md v1 (approved by Tanishaa 2026-12-12).

Same method as how-gps-works: reveal times are fractions of the beat, taken from
MEASURED word starts (mp3/words.json, faster-whisper on Bella's audio) once the audio
exists; before that, from word position. Nothing on screen runs on its own clock.
Numbers and pictures come from demo/autocorrect_output.json (demo/autocorrect_demo.py).

Run:  python3 build_sheet.py      (re-run after regenerating audio)
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHEET = HERE / "beat_sheet.json"
VOICE = "af_bella"
SPEED = 0.95
HANDLE = "@HumanitariansAI"
TITLE = "How Autocorrect Guesses Your Word"
SHORT_TITLE = "How Autocorrect Guesses"

old = {b["beat_id"]: b for b in json.loads(SHEET.read_text())["beats"]} if SHEET.exists() else {}
timings = json.loads((HERE / "mp3/timings.json").read_text()) if (HERE / "mp3/timings.json").exists() else {}
MEASURED = json.loads((HERE / "mp3/words.json").read_text()) if (HERE / "mp3/words.json").exists() else {}
DEMO = json.loads((HERE / "demo/autocorrect_output.json").read_text())
LEAD_S = 0.2


def words(s):
    return re.findall(r"[A-Za-z0-9'’-]+", s)


def norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))


def at(bid, cue, nudge_s=0.0):
    """Fraction of beat `bid`'s scene at which `cue` is spoken (minus LEAD_S, plus nudge)."""
    c = [norm(x) for x in words(cue)]
    if bid in MEASURED and bid in timings:
        ws = [(norm(x["w"]), x["s"]) for x in MEASURED[bid]]
        ws = [(w, s) for w, s in ws if w]
        for i in range(len(ws) - len(c) + 1):
            if [w for w, _ in ws[i:i + len(c)]] == c:
                scene = timings[bid] + 0.4
                return round(max(0.0, min(0.95, (ws[i][1] - LEAD_S + nudge_s) / scene)), 4)
        raise SystemExit(f"cue {cue!r} not found in measured words for {bid}: {[w for w, _ in ws]}")
    w = [norm(x) for x in words(N[bid])]
    for i in range(len(w) - len(c) + 1):
        if w[i:i + len(c)] == c:
            return round(max(0.0, min(0.95, i / len(w))), 3)
    raise SystemExit(f"cue {cue!r} not found in: {N[bid]}")


N = {
 "B00": "Hi, I am Tanishaa, and this video is about how autocorrect guesses your word. The voice you're hearing is Bella, an AI narrator reading a script Claude drafted and I approved.",
 "B01": "You type T, E, H, and your phone changes it to the. It doesn't understand you. It's making a guess, and the guess is simpler than you'd think.",
 "B02": "First, it checks a list of real words. If what you typed is on the list, it leaves it alone. T, E, H is not on the list, so it needs a guess.",
 "B03": "Next, it tries every small change. Delete a letter, swap two neighbours, replace one, or add one. For T, E, H, that makes a hundred eighty-two different strings.",
 "B04": "Most of them are nonsense. Only eleven are real words, like the, ten, tea and tech.",
 "B05": "Then it picks the most common one. The shows up about fifty-four thousand times in every million words. Ten shows up only a hundred twelve times. So the wins.",
 "B06": "I ran this on words people often misspell: receive with I before E, their with I before E, definitely with an A, and correct with a K. Every one came back fixed, and each was just one edit away.",
 "B07": "One surprise: the web word list I started with already had T, E, H in it, and receive with I before E, because people type them so often. I had to check it against a dictionary first.",
 "B08": "But common isn't always right. Actress, missing its T, became across, even if you meant actress. T, H, E, R became the, even if you meant there.",
 "B09": "And if your typo is a real word, this method can't see it at all. I want to by a book gets through, because by is a word.",
 "B10": "That's why phone keyboards add more. They know which keys sit next to each other, and they read the words around it, to guess what you really meant.",
 "B11": "Three things to keep. Try every small change. Pick the most common real word. And real-word mistakes slip through.",
 "B12": "Your turn. Ask Claude for five misspelled words. Guess what autocorrect would pick for each one, then check the code.",
 "B13": "How autocorrect guesses your word. At Humanitarians AI.",
}

YOUR_TURN = ("Act as my tutor. Give me five misspelled words. For each, have me guess what a simple autocorrect "
             "would pick, then show me the edit-distance code to check.")


def shots():
    D = DEMO
    R = {r["typed"]: r for r in D["results"]}
    teh = R["teh"]
    pm = {c["word"]: c["per_million"] for c in teh["candidates"]}
    return {
     "B00": ("ClaudeComposerAsk", {
        "greeting": "Hi, Tanishaa", "topic": "Irreducibly Human", "segment": SHORT_TITLE,
        "command": "How does my phone know I meant 'the' when I typed 'teh'?",
        "runningText": "thinking…",
        "output": ["It tries every small change to what you typed,", "keeps the real words,",
                   "and picks the most common one."],
        "folderLabel": HANDLE, "modelLabel": "Claude", "effortLabel": "AI narration: Bella", "largeText": True}),
     "B01": ("AcHook", {
        "typed": "teh", "fixed": "the", "typeAt": at("B01", "You type"), "fixAt": at("B01", "changes it"),
        "points": [{"text": "it doesn't understand you", "at": at("B01", "doesn't understand")},
                   {"text": "making a guess", "at": at("B01", "making a guess"), "accent": True}]}),
     "B02": ("AcCheck", {
        "listAt": at("B02", "list of real words"), "words": ["tea", "tech", "ted", "tee", "ten", "the", "then", "they"],
        "typed": "teh", "typedAt": at("B02", "is not on", -0.9), "verdict": "not on the list", "verdictAt": at("B02", "not on the list"),
        "rule": "on the list → leave it alone", "ruleAt": at("B02", "leaves it alone")}),
     "B03": ("AcEdits", {
        "typed": "teh", "headAt": at("B03", "every small change"),
        "edits": [{"name": "delete a letter", "example": "eh", "at": at("B03", "Delete a letter")},
                  {"name": "swap two neighbours", "example": "the", "at": at("B03", "swap two")},
                  {"name": "replace one", "example": "ten", "at": at("B03", "replace one")},
                  {"name": "add one", "example": "tech", "at": at("B03", "add one")}],
        "count": str(teh["one_edit_strings"]), "countLabel": "different strings", "countAt": at("B03", "182")}),
     "B04": ("AcCloud", {
        "strings": D["teh_one_edit_strings"], "real": D["teh_real_words"],
        "fadeAt": at("B04", "nonsense"), "countText": f"only {teh['real_words_found']} are real words", "countAt": at("B04", "only 11"),
        "named": [{"w": "the", "at": at("B04", "like the")}, {"w": "ten", "at": at("B04", "10")},
                  {"w": "tea", "at": at("B04", "10", 0.4)}, {"w": "tech", "at": at("B04", "and", 0.15)}]}),
     "B05": ("AcBars", {
        "headAt": at("B05", "most common"), "head": "the most common one",
        "bars": [{"word": "the", "value": pm["the"], "label": "about 54,000", "at": at("B05", "The shows")},
                 {"word": "ten", "value": pm["ten"], "label": "112", "at": at("B05", "10 shows")},
                 {"word": "tea", "value": pm["tea"], "label": "54", "at": at("B05", "10 shows", 0.6)}],
        "unit": "times in every million words", "unitAt": at("B05", "every million"),
        "winnerAt": at("B05", "So the wins")}),
     "B06": ("ShzRows", {
        "head": "words people often misspell", "headAt": at("B06", "I ran"),
        "rows": [{"left": "recieve", "right": R["recieve"]["chosen"], "at": at("B06", "receive with"), "strike": True},
                 {"left": "thier", "right": R["thier"]["chosen"], "at": at("B06", "there with"), "strike": True},
                 {"left": "definately", "right": R["definately"]["chosen"], "at": at("B06", "definitely with"), "strike": True},
                 {"left": "korrect", "right": R["korrect"]["chosen"], "at": at("B06", "correct with"), "strike": True},
                 {"left": "every one came back fixed", "right": "one edit away", "at": at("B06", "came back fixed"), "rightAt": at("B06", "one edit away"), "accent": True}],
        "footnote": "Real result: demo/autocorrect_demo.py", "mono": True}),
     "B07": ("AcWebList", {
        "head": "the web word list", "headAt": at("B07", "web word list"),
        "items": [{"w": w, "rank": D["typo_rank_in_web_list"][w]} for w in ("teh", "recieve")],
        "itemAt": [at("B07", "already had"), at("B07", "receive with")],
        "fill": ["the", "of", "and", "to", "a", "in", "is", "you", "that", "it"],
        "check": "checked it against a dictionary", "checkAt": at("B07", "check it against"),
        "footnote": f"wordfreq top {D['web_list_size']:,}, checked against /usr/share/dict/words"}),
     "B08": ("ShzRows", {
        "head": "common isn't always right", "headAt": at("B08", "common isn't"),
        "rows": [{"left": "acress", "right": R["acress"]["chosen"], "alt": "actress?", "at": at("B08", "missing its"), "altAt": at("B08", "meant actress"), "strike": True},
                 {"left": "ther", "right": R["ther"]["chosen"], "alt": "there?", "at": at("B08", "became the", -1.4), "altAt": at("B08", "meant there"), "strike": True}],
        "footnote": "", "mono": True}),
     "B09": ("AcSentence", {
        "words": ["I", "want", "to", "by", "a", "book."], "flag": 3, "sentenceAt": at("B09", "I want"),
        "checkAt": at("B09", "because buy"), "point": "can't see it at all", "pointAt": at("B09", "can't see"),
        "pointFirst": True}),
     "B10": ("AcKeys", {
        "typedKey": "e", "keysAt": at("B10", "which keys"), "keysLabel": "which keys sit next to each other",
        "contextAt": at("B10", "the words around"), "contextLabel": "the words around it",
        "sentence": ["I", "want", "to", "by", "a", "book"], "focus": 3,
        "source": "Google’s Gboard decoder (Ouyang et al., 2017): a spatial model of the keys plus a language model"}),
     "B11": ("GpsTakeaway", {
        "artifactTitle": SHORT_TITLE, "artifactHeading": "Three things to keep",
        "artifactLines": ["1. Try every small change.", "2. Pick the most common real word.", "3. Real-word mistakes slip through."],
        "lineAt": [at("B11", "Try every"), at("B11", "Pick the"), at("B11", "mistakes slip", -0.6)]}),
     "B12": ("MjYourTurn", {
        "prompt": YOUR_TURN, "askAt": at("B12", "Ask Claude"),
        "steps": [{"text": "five misspelled words", "at": at("B12", "five misspelled")},
                  {"text": "guess what autocorrect would pick", "at": at("B12", "Guess what")},
                  {"text": "check the code", "at": at("B12", "check the code")}],
        "runAt": 0.99, "runText": ""}),
     "B13": ("HaiTitleOutro", {"title": "Autocorrect", "handle": HANDLE}),
    }


ACTS = {"B00": "ASK", "B01": "BLUF", "B02": "MECHANISM", "B03": "MECHANISM", "B04": "MECHANISM", "B05": "MECHANISM",
        "B06": "WORKED EXAMPLE", "B07": "SURPRISE", "B08": "WHEN NOT TO", "B09": "WHEN NOT TO", "B10": "REAL WORLD",
        "B11": "VERDICT", "B12": "YOUR TURN", "B13": "OUTRO"}
EST = {"B00": 12, "B01": 11, "B02": 12, "B03": 16, "B04": 11, "B05": 15, "B06": 16, "B07": 15, "B08": 14,
       "B09": 13, "B10": 14, "B11": 10, "B12": 15, "B13": 4}
QC = {}
SHOTS = shots()
beats = []
for bid, text in N.items():
    pattern, props = SHOTS[bid]
    o = old.get(bid, {})
    d = timings.get(bid) or o.get("actual_duration_s") or EST[bid]
    props = {**props, "durationSeconds": round(float(d) + 0.4, 2)}
    b = {"beat_id": bid, "act": ACTS[bid], "narration_text": text, "voice": VOICE, "engine": "kokoro",
         "speed": SPEED, "estimated_duration_s": EST[bid],
         "shot": {"type": "REMOTION", "source": "own", "remotion": {"pattern": pattern, "props": props}}}
    if bid in QC:
        b["qc"] = QC[bid]
    for k in ("audio_file", "actual_duration_s"):
        if k in o:
            b[k] = o[k]
    if bid in timings:
        b["actual_duration_s"] = timings[bid]
    beats.append(b)

sheet = {
 "metadata": {
  "title": TITLE, "slug": "how-autocorrect-works", "topic": "Irreducibly Human", "brand": "claude-hai",
  "skill": "ai-explainer", "audience": "students new to the topic", "register": "Plain",
  "engine": "kokoro", "voice_kokoro": VOICE, "palette": "claude", "channel": HANDLE,
  "greeting": "Hi, Tanishaa", "fellow": "Tanishaa",
  "fellow_intro": "Hi, I am Tanishaa and this video is about how autocorrect guesses your word (required fellow opening line, B00).",
  "ai_disclosure": "Narration is Kokoro af_bella, an AI voice, disclosed aloud in B00 and on the composer chip.",
  "decisions": [
   "Topic chosen by Tanishaa on 2026-12-12 (autocorrect, from four STEM options) for the week of 2026-11-27. Script v1 approved in chat 2026-12-12 (\"Yes, build both\").",
   "Sync rules from her QR and Midjourney notes: every on-screen phrase is Bella's own words, cued to its measured word; each scene's layout shows faintly from the first word; no self-typing text (B12 uses MjYourTurn).",
   "All numbers are real output of demo/autocorrect_demo.py (wordfreq frequencies, filtered through /usr/share/dict/words)."],
 },
 "beats": beats,
}
if (HERE / "beat_sheet.json").exists():
    prev = json.loads(SHEET.read_text())["metadata"]
    if "build" in prev:
        sheet["metadata"]["build"] = prev["build"]
SHEET.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + "\n")
print(f"wrote {SHEET} — {len(beats)} beats, {sum(len(words(t)) for t in N.values())} words")
