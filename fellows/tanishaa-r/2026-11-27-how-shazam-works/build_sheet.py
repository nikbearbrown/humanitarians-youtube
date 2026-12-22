"""build_sheet.py — writes beat_sheet.json for "How Shazam Finds a Song" from the
approved SCRIPT.md v1 (approved by Tanishaa 2026-12-12).

Same method as how-gps-works: reveal times are fractions of the beat, taken from
MEASURED word starts (mp3/words.json, faster-whisper on Bella's audio) once the audio
exists; before that, from word position. Nothing on screen runs on its own clock.
Numbers and pictures come from demo/fingerprint_output.json (demo/fingerprint_demo.py).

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
TITLE = "How Shazam Finds a Song"
SHORT_TITLE = "How Shazam Finds a Song"

old = {b["beat_id"]: b for b in json.loads(SHEET.read_text())["beats"]} if SHEET.exists() else {}
timings = json.loads((HERE / "mp3/timings.json").read_text()) if (HERE / "mp3/timings.json").exists() else {}
MEASURED = json.loads((HERE / "mp3/words.json").read_text()) if (HERE / "mp3/words.json").exists() else {}
DEMO = json.loads((HERE / "demo/fingerprint_output.json").read_text())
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
 "B00": "Hi, I am Tanishaa, and this video is about how Shazam finds a song. The voice you're hearing is Bella, an AI narrator reading a script Claude drafted and I approved.",
 "B01": "You hold your phone up in a noisy café, and a few seconds later it names the song. It isn't listening the way you do. It's matching a fingerprint.",
 "B02": "First, it turns sound into a picture called a spectrogram. Time runs left to right, pitch runs bottom to top, and brighter means louder.",
 "B03": "Then it throws almost all of that away. It keeps only the loudest points, a few each second, like stars in the sky. Shazam's own paper calls this a constellation map.",
 "B04": "One star alone is too common, so it pairs them up. Each pair becomes a short code: the first pitch, the second pitch, and the time between them. Thousands of these codes are the fingerprint.",
 "B05": "Café chatter adds sound everywhere, but the loudest notes in the music usually stay the loudest. So many of the same stars survive.",
 "B06": "To search, it looks up every code from your clip. Hits on the wrong songs land at random times. Hits on the right song line up at the same moment, and that line is the answer.",
 "B07": "I built a tiny version. Four public-domain tunes went in, about sixteen hundred codes. A four-second clip of Ode to Joy got a hundred nineteen hits that lined up. The next best song got three.",
 "B08": "Then I buried the clip in noise as loud as the music. Still Ode to Joy, thirty-eight to four. With noise louder than the music, twenty-six to one. And a tune that wasn't in the database got just two hits, so the answer was no match.",
 "B09": "That's also its limit. It matches one exact recording. When I played the same tune higher and faster, like a cover, it got four hits and no match. Humming won't work either.",
 "B10": "Three things to keep. Sound becomes a picture. Keep only the loudest points. And the right matches line up in time.",
 "B11": "Your turn. Ask Claude to pick a song you know and describe what its spectrogram would look like. Then have it quiz you on noise.",
 "B12": "How Shazam finds a song. At Humanitarians AI.",
}

YOUR_TURN = ("Act as my tutor. Pick a song I know and describe what its spectrogram would look like. "
             "Then quiz me on why an audio fingerprint still works in a noisy room.")
IMG = "shazam/"


def survivors():
    """Clean-clip peaks that are still peaks in the noisy clip (same frequency bin, within one frame)."""
    clean = DEMO["clip_spectrogram"]["peaks"]
    noisy = DEMO["noisy_snr_0db"]["peak_points"]
    fs = DEMO["frame_seconds"]
    keep = [any(abs(n["t"] - c["t"]) <= fs * 1.01 and abs(n["hz"] - c["hz"]) < 1 for n in noisy) for c in clean]
    extra = [n for n in noisy if not any(abs(n["t"] - c["t"]) <= fs * 1.01 and abs(n["hz"] - c["hz"]) < 1 for c in clean)]
    return keep, extra


def shots():
    D = DEMO
    C = D["clean"]["per_song"]
    pk = D["clip_spectrogram"]["peaks"]
    keep, extra = survivors()
    spec = {"img": IMG + "clip_spectrogram.png", "peaks": pk, "maxHz": D["clip_spectrogram"]["max_hz"],
            "seconds": D["clip_spectrogram"]["seconds"]}
    ode = C["Ode to Joy"]["hit_pairs_clip_vs_song_s"]
    row = C["Row Your Boat"]["hit_pairs_clip_vs_song_s"]
    return {
     "B00": ("ClaudeComposerAsk", {
        "greeting": "Hi, Tanishaa", "topic": "Irreducibly Human", "segment": SHORT_TITLE,
        "command": "How does Shazam name a song from a few seconds in a noisy café?",
        "runningText": "thinking…",
        "output": ["It turns the sound into a picture,", "keeps only the loudest points,",
                   "and looks for codes that line up in time."],
        "folderLabel": HANDLE, "modelLabel": "Claude", "effortLabel": "AI narration: Bella", "largeText": True}),
     "B01": ("ShzHook", {
        "phoneAt": at("B01", "hold your phone"), "appName": "Shazam", "appSub": "owned by Apple",
        "points": [{"text": "names the song", "at": at("B01", "names the song")},
                   {"text": "matching a fingerprint", "at": at("B01", "matching a fingerprint"), "accent": True}]}),
     "B02": ("ShzSpectro", {**spec, "imgAt": at("B02", "spectrogram"),
        "timeLabel": "time", "timeAt": at("B02", "Time runs"), "pitchLabel": "pitch", "pitchAt": at("B02", "pitch runs"),
        "labels": [{"text": "brighter means louder", "at": at("B02", "brighter means")}],
        "caption": "Ode to Joy, 4 seconds (demo/fingerprint_demo.py)", "captionAt": at("B02", "First")}),
     "B03": ("ShzSpectro", {**spec, "imgAt": 0.0, "fadeImgAt": at("B03", "throws almost"), "peaksAt": at("B03", "loudest points"),
        "timeLabel": "time", "timeAt": 0.0, "pitchLabel": "pitch", "pitchAt": 0.0,
        "labels": [{"text": "the loudest points", "at": at("B03", "loudest points")},
                   {"text": "constellation map", "at": at("B03", "constellation map"), "accent": True}],
        "caption": "Real peaks: the strongest 8 each second", "captionAt": at("B03", "a few each")}),
     "B04": ("ShzPair", {**spec, "pairAt": at("B04", "pairs them up"),
        "parts": [{"text": "the first pitch", "at": at("B04", "the first pitch")},
                  {"text": "the second pitch", "at": at("B04", "the second pitch")},
                  {"text": "the time between them", "at": at("B04", "the time between")}],
        "fingerprint": "the fingerprint", "fingerprintAt": at("B04", "the fingerprint")}),
     "B05": ("ShzSpectro", {**spec, "imgAt": 0.0, "fadeImgAt": 0.0, "peaksAt": 0.0,
        "timeLabel": "time", "timeAt": 0.0, "pitchLabel": "pitch", "pitchAt": 0.0,
        "noise": extra, "noiseAt": at("B05", "adds sound"), "survive": keep, "surviveAt": at("B05", "same stars survive"),
        "labels": [{"text": "the loudest notes stay the loudest", "at": at("B05", "stay the loudest")}],
        "caption": f"Real: {sum(keep)} of {len(keep)} peaks survive noise as loud as the music", "captionAt": at("B05", "same stars survive")}),
     "B06": ("ShzMatch", {
        "lookAt": at("B06", "looks up"),
        "panels": [{"name": "Row Your Boat", "pairs": row, "right": False, "at": at("B06", "wrong songs"),
                    "label": "land at random times"},
                   {"name": "Ode to Joy", "pairs": ode, "right": True, "at": at("B06", "right song"),
                    "label": "line up at the same moment"}],
        "answerAt": at("B06", "that line"), "answer": "that line is the answer",
        "caption": "Real hits from the demo: time in the clip vs time in the song"}),
     "B07": ("ShzRows", {
        "head": "I built a tiny version.", "headAt": at("B07", "I built"),
        "rows": [{"left": "Four tunes", "right": f"{D['database_hashes']:,} codes", "at": at("B07", "tunes went in", -0.9)},
                 {"left": "four-second clip", "right": "Ode to Joy", "at": at("B07", "clip of Ode", -0.8)},
                 {"left": "hits lined up", "right": str(D["clean"]["top_hits"]), "at": at("B07", "119"), "accent": True},
                 {"left": "next best", "right": str(D["clean"]["runner_up_hits"]), "at": at("B07", "next best")}],
        "footnote": "Real result: demo/fingerprint_demo.py (synthesized public-domain tunes)"}),
     "B08": ("ShzRows", {
        "head": "The noise test", "headAt": at("B08", "Then I buried"),
        "rows": [{"left": "noise as loud as the music", "right": f"{D['noisy_snr_0db']['top_hits']} to {D['noisy_snr_0db']['runner_up_hits']}", "at": at("B08", "noise as loud")},
                 {"left": "noise louder than the music", "right": f"{D['noisy_snr_-6db']['top_hits']} to {D['noisy_snr_-6db']['runner_up_hits']}", "at": at("B08", "noise louder")},
                 {"left": "a tune that wasn't in the database", "right": "no match", "at": at("B08", "a tune that"), "rightAt": at("B08", "no match"), "accent": True}],
        "footnote": "White noise at 0 dB and −6 dB signal-to-noise; tune not in database: Mary Had a Little Lamb"}),
     "B09": ("ShzRows", {
        "head": "one exact recording", "headAt": at("B09", "one exact"),
        "rows": [{"left": "same tune, higher and faster", "right": f"{D['cover']['top_hits']} hits", "at": at("B09", "same tune")},
                 {"left": "like a cover", "right": "no match", "at": at("B09", "like a cover"), "rightAt": at("B09", "no match"), "accent": True},
                 {"left": "humming", "right": "won't work", "at": at("B09", "Humming"), "accent": True}],
        "footnote": "Wang (2003): “not expected to generalize to live recordings”"}),
     "B10": ("GpsTakeaway", {
        "artifactTitle": SHORT_TITLE, "artifactHeading": "Three things to keep",
        "artifactLines": ["1. Sound becomes a picture.", "2. Keep only the loudest points.", "3. The right matches line up in time."],
        "lineAt": [at("B10", "Sound becomes"), at("B10", "Keep only"), at("B10", "And the right")]}),
     "B11": ("MjYourTurn", {
        "prompt": YOUR_TURN, "askAt": at("B11", "Ask Claude"),
        "steps": [{"text": "pick a song you know", "at": at("B11", "pick a song")},
                  {"text": "what its spectrogram would look like", "at": at("B11", "what its")},
                  {"text": "quiz you on noise", "at": at("B11", "quiz you")}],
        "runAt": 0.99, "runText": ""}),
     "B12": ("HaiTitleOutro", {"title": "Finding Songs", "handle": HANDLE}),
    }


ACTS = {"B00": "ASK", "B01": "BLUF", "B02": "MECHANISM", "B03": "MECHANISM", "B04": "MECHANISM", "B05": "MECHANISM",
        "B06": "MECHANISM", "B07": "WORKED EXAMPLE", "B08": "WORKED EXAMPLE", "B09": "WHEN NOT TO", "B10": "VERDICT",
        "B11": "YOUR TURN", "B12": "OUTRO"}
EST = {"B00": 12, "B01": 12, "B02": 14, "B03": 15, "B04": 15, "B05": 11, "B06": 16, "B07": 17, "B08": 19,
       "B09": 15, "B10": 10, "B11": 15, "B12": 4}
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
  "title": TITLE, "slug": "how-shazam-works", "topic": "Irreducibly Human", "brand": "claude-hai",
  "skill": "ai-explainer", "audience": "students new to the topic", "register": "Plain",
  "engine": "kokoro", "voice_kokoro": VOICE, "palette": "claude", "channel": HANDLE,
  "greeting": "Hi, Tanishaa", "fellow": "Tanishaa",
  "fellow_intro": "Hi, I am Tanishaa and this video is about how Shazam finds a song (required fellow opening line, B00).",
  "ai_disclosure": "Narration is Kokoro af_bella, an AI voice, disclosed aloud in B00 and on the composer chip.",
  "decisions": [
   "Topic chosen by Tanishaa on 2026-12-12 (Shazam, from four STEM options) for the week of 2026-11-27. Script v1 approved in chat 2026-12-12 (\"Yes, build both\"). One wording fix after the source check: B03 says \"Shazam's own paper\" (Wang 2003) instead of \"Shazam's inventor\".",
   "No Shazam logo exists in icons/logos; the hook names Shazam in text with the Apple mark (Apple completed its purchase of Shazam on 2018-09-24).",
   "Sync rules from her QR and Midjourney notes: every on-screen phrase is Bella's own words, cued to its measured word; each scene's layout shows faintly from the first word; no self-typing text (B11 uses MjYourTurn).",
   "All numbers are real output of demo/fingerprint_demo.py; the tunes are synthesized in code and labelled that way."],
 },
 "beats": beats,
}
if (HERE / "beat_sheet.json").exists():
    prev = json.loads(SHEET.read_text())["metadata"]
    if "build" in prev:
        sheet["metadata"]["build"] = prev["build"]
SHEET.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + "\n")
print(f"wrote {SHEET} — {len(beats)} beats, {sum(len(words(t)) for t in N.values())} words")
