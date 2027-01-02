"""build_sheets.py — authors beat_sheet.json (16:9) and vertical/beat_sheet.json (9:16) for
claude-hai-totp from one spec, so the two aspects never drift. Re-run after editing narration;
it preserves measured audio fields (audio_file, actual_duration_s) already in the sheets.
Numbers from our run are NOT in the sheets: they live in runtime/remotion/src/totpData.ts, generated
from evidence/totp.json by make_scene_data.py.
"""
import json
import pathlib

REEL = pathlib.Path(__file__).resolve().parents[1]
SLUG = "claude-hai-totp"
TITLE = "How Your Login Codes Work: One Secret, One Clock"
TOPIC = "Irreducibly Human"
HAI = "@HumanitariansAI"

B00_OUT = [
    "narrated by an AI voice",
    "a shared secret, set up once",
    "a shared clock, in 30-second steps",
    "a keyed hash turns both into 6 digits",
]
B10_PROMPT = "Make a login code from a fake secret, step by step."
SEED_B01 = "totp-b"  # evidence/hw_sim.ts: done at 2.63 s (16:9) / 2.87 s (9:16) of 3.607 s; typed straight, no trigger (Likhith 2026-12-09 rule)

beats = [
    dict(id="B00", act="ASK", role="COLD OPEN + fellow's opening line (verbatim).",
         text="Hi, I am Likhith, and this video is about how your login codes work.",
         pattern="ClaudeComposerAsk", show=[("0.02", "composer"), ("0.10", "greeting"), ("0.25", "ask types"),
                                            ("0.65", "running"), ("0.78", "result lines; first discloses the AI narration")]),
    dict(id="B01", act="BLUF", role="EXECUTIVE-SUMMARY LAW — the BLUF, typed straight (no wrong word on screen, Likhith 2026-12-09).",
         text="In short: one shared secret and one clock, so no messages are needed.",
         pattern="BrutalistHesitantWriter",
         show=[("0.1", "'One shared secret and one clock: no messages needed.' (9:16: 'One secret, one clock, no messages.') types, no wrong word"), ("0.85", "line holds")]),
    dict(id="B02", act="HOOK", role="Point 1 — a new 6-digit code every 30 s, even in airplane mode; how does the server know it's right without talking to the phone?",
         text="Your authenticator shows a new six-digit code every 30 seconds, even in airplane mode. How does the server know?",
         pattern="TotpHook", show=[("0.03", "phone in airplane mode shows 927 341 with a 30-second ring"),
                                   ("0.30", "the ring runs out; the code flips to 737 403"),
                                   ("0.45", "a server on the right; the link between them is crossed out: 'no messages'"),
                                   ("0.75", "'How does it know?'")]),
    dict(id="B03", act="FRAMEWORK", role="Point 2 — scanning the QR code gives phone and server the same secret key; the only time it has to travel. Keep it secret; save backup codes (on screen).",
         text="Scanning the QR code gives your phone and the server the same secret. That's the only time it has to travel.",
         pattern="TotpSetup", show=[("0.03", "a QR code; under it what it carries: otpauth://… secret=IRCU2TZN… (fake demo secret)"),
                                    ("0.25", "two arrows: one copy of the secret lands on the phone, one on the server"),
                                    ("0.55", "'it travels once, at setup'"),
                                    ("0.75", "pills: 'keep it secret' · 'save your backup codes'")]),
    dict(id="B04", act="FRAMEWORK", role="Point 3 — both sides count 30-second windows since 1 Jan 1970 UTC: T = floor(Unix time / 30). Worked example clock (our run).",
         text="Both sides count time in 30-second windows since 1970.",
         pattern="TotpClock", show=[("0.03", "clock: 1 Jan 2026, 09:00:12 UTC = 1,767,258,012 seconds since 1 Jan 1970"),
                                    ("0.30", "typeset: T = ⌊1,767,258,012 / 30⌋ = 58,908,600"),
                                    ("0.55", "a strip of windows …599 | 600 | 601…, a needle 12 s into window 600"),
                                    ("0.75", "phone and server both read 'window 58,908,600'")]),
    dict(id="B05", act="FRAMEWORK", role="Point 4 — HMAC (keyed hash) of secret + window → 20 scrambled bytes; same inputs → same output; without the secret, unpredictable (our run).",
         text="Each side feeds the secret and the window into HMAC, a keyed hash: same inputs, same output, unpredictable without the secret.",
         pattern="TotpHmac", show=[("0.03", "secret chip (fake) + window chip 58,908,600 slide into an HMAC-SHA1 box"),
                                   ("0.25", "20 bytes pour out: 7c 47 1e 72 …"),
                                   ("0.50", "'same inputs, 1,000 runs: 1 result'"),
                                   ("0.60", "beside it, the secret with one bit changed → 20 different bytes: '74 of 160 bits differ'")]),
    dict(id="B06", act="WORKED_EXAMPLE", role="Point 5 — RFC 4226 dynamic truncation on our example: last byte 0x75 → offset 5; bytes 5–8 = 7e1e7d2d = 2,115,927,341; last 6 digits 927341.",
         text="A fixed rule picks four bytes, turns them into a number, and keeps the last six digits.",
         pattern="TotpTruncate", show=[("0.03", "the same 20 bytes, numbered 0–19"),
                                       ("0.15", "last byte 75 lights: its low 4 bits = 5 → 'start at byte 5'"),
                                       ("0.35", "bytes 5–8 lift out: 7e 1e 7d 2d"),
                                       ("0.55", "= 2,115,927,341"),
                                       ("0.75", "the last six digits drop out: 927341 (RFC 4226 caption)")]),
    dict(id="B07", act="EVIDENCE", role="Point 6 — same secret + same window → same code on both sides; a server may also accept the neighbouring windows for clock drift (RFC 6238 §5.2/§6).",
         text="Same secret, same window, same code. A server may also accept the window before or after, for drifting clocks.",
         pattern="TotpMatch", show=[("0.03", "phone: secret + 58,908,600 → 927341; server: the same → 927341"),
                                    ("0.25", "'match'"),
                                    ("0.50", "three windows: 08:59:30 → 825513 · 09:00:00 → 927341 · 09:00:30 → 737403"),
                                    ("0.70", "the neighbours marked 'may also accept' (RFC 6238 caption)")]),
    dict(id="B08", act="FALSIFIABILITY", role="Point 7 — 1 guess = 1 in 1,000,000; codes change every 30 s; rate limits stop repeated guessing (our run: unlimited 99.98 % in a day vs 0.01 % with a 100-miss lockout); a stolen password alone is not enough.",
         text="One guess has a one-in-a-million chance, rate limits stop endless guessing, and a stolen password alone isn't enough.",
         pattern="TotpSafe", show=[("0.03", "'1 guess' → '1 in 1,000,000'"),
                                   ("0.30", "bar: no limit, 100 guesses/s, one day → 99.98 %"),
                                   ("0.45", "bar: locked after 100 wrong tries in a row (NIST limit) → 0.01 %"),
                                   ("0.70", "'stolen password' → 'still needs the code'")]),
    dict(id="B09", act="FALSIFIABILITY", role="Point 8 — the honest limit: a code typed into a fake page can be relayed to the real site while it is valid; passkeys are bound to the real site (phishing-resistant). Use them where offered, TOTP elsewhere (on screen).",
         text="Here is the catch: a code typed into a fake site can be relayed to the real one. Passkeys are tied to the real site. Use them where offered.",
         pattern="TotpPhish", show=[("0.03", "a fake page 'mybank-login.example' takes 927341"),
                                    ("0.20", "an attacker relays it to the real 'mybank.example' within 30 s: 'accepted'"),
                                    ("0.55", "a passkey bound to 'mybank.example': the fake page gets nothing"),
                                    ("0.78", "'passkeys where offered · TOTP elsewhere'")]),
    dict(id="B10", act="YOUR_TURN", role="Point 9 close + HANDOFF LAW — prompt read verbatim.",
         text="One secret, one clock, one hash. Your turn. Ask Claude: make a login code from a fake secret, step by step.",
         pattern="ClaudeComposerAsk", show=[("0.02", "composer"), ("0.10", "'Your turn.'"), ("0.25", "prompt"), ("0.70", "running"), ("0.80", "two lines")]),
    dict(id="B11", act="OUTRO", role="Default Humanitarians AI outro (HaiOutro): title restate, HAI mark, Subscribe + handle, AI-narration note.",
         text="Login codes. At Humanitarians AI.",
         pattern="HaiOutro", show=[("0.02", "HAI mark scales in, full size"), ("0.12", "title restates"),
                                   ("0.30", "Subscribe pill + @HumanitariansAI"), ("0.30", "AI-narration disclosure note")]),
]


def props(b, P):
    pid = b["id"]
    if pid == "B00":
        return dict(greeting="Hey, Likhith" if P else "Namaskaram, Likhith", topic=TOPIC, segment="Login codes",
                    command="How does my phone's login code work with no internet?", runningText="thinking…",
                    output=B00_OUT, folderLabel=HAI, modelLabel="Claude")
    if pid == "B01":
        return dict(text="One secret,\none clock,\nno messages." if P else "One shared secret and one clock:\nno messages needed.",
                    triggerWords="", replacementWords="", seed=SEED_B01, face="serif",
                    fontSize=290 if P else 132, lineSpacing=2.0 if P else 1.75, align="center", charMs=15, jitter=14,
                    mistakeRate=0, hesitateWithin=0, hesitateBetween=0, accent="#A44A32")
    if pid == "B10":
        return dict(greeting="Your turn.", topic=TOPIC, segment="Your turn", command=B10_PROMPT,
                    runningText="paste this into Claude…",
                    output=["window = Unix time ÷ 30, then HMAC", "then four bytes, then the last six digits"], folderLabel=HAI, modelLabel="Claude")
    if pid == "B11":
        return dict(title=TITLE + ".", handle=HAI, note="Narrated by an AI voice.")
    return {}


def build(P):
    path = REEL / ("vertical/beat_sheet.json" if P else "beat_sheet.json")
    old = {}
    if path.exists():
        for ob in json.loads(path.read_text())["beats"]:
            old[ob["beat_id"]] = ob
    md = {
        "title": TITLE, "slug": SLUG + ("-vertical" if P else ""), "topic": TOPIC,
        "kind": "vertical" if P else "explainer", "brand": "claude-hai",
        "audience": "students and the public: how the 6-digit authenticator code works offline, why it is safe, and when it isn't",
        "register": "Plain", "engine": "kokoro", "voice": "am_onyx", "voice_kokoro": "am_onyx",
        "palette": "claude", "style_preset": "claude", "ground": "#FAF9F5",
        "aspect_ratio": "9:16" if P else "16:9", "fit": "pad" if P else "contain", "captions": False,
        "channel": HAI, "folderLabel": HAI,
        "greeting": "Hey, Likhith" if P else "Namaskaram, Likhith",
        "greeting_note": "Likhith's standing greeting for this aspect (landscape Namaskaram, vertical Hey).",
        "presenter": "Likhith (fellow)", "target_duration_s": 60, "aspects": ["16:9", "9:16"],
        "note": "Fellow STEM/AI topic reel. Native 16:9 + 9:16; every custom pattern has a <Pattern>916 twin. Review cut only. Every on-screen number from our run comes from evidence/totp_run.py (Python stdlib hmac/hashlib/struct; RFC 6238 Appendix B vectors 18/18 PASS). The demo secret DEMO-SECRET-NOT-REAL is fake and labelled as such.",
        "ai_narration_disclosure": "On screen at B00 (first result line) and B11 (outro note).",
        "pronounce": {"Your": "jˈɔːɹ", "Likhith": "lˈɪkɪθ", "1970": "nˈaɪntiːn sˈɛvənti", "Passkeys": "pˈæskˌiːz"},
        "pronounce_note": "Voice-only IPA. Your: stressed; Likhith: LIK-ith; 1970: 'nineteen seventy' (default reads 'nineteen hundred seventy'); Passkeys: a full 'keys' (default 'pass-kiz'). HMAC reads 'aitch-mac', a common way to say it. On-screen text unchanged.",
    }
    if P:
        md.update({"reformat": "full-length; native portrait graphics; preserve source framing",
                   "derived_from": SLUG, "dropped_beats": []})
    out = []
    for b in beats:
        pat = b["pattern"] + ("916" if P else "")
        ob = old.get(b["id"], {})
        beat = {
            "beat_id": b["id"], "act": b["act"], "role_note": b["role"], "narration_text": b["text"],
            "voice": "am_onyx", "engine": "kokoro",
            "shot": {"type": "GRAPHIC", "source": "remotion",
                     "show": [{"at": a, "event": e} for a, e in b["show"]],
                     "remotion": {"pattern": pat, "props": props(b, P)}},
        }
        if b["id"] == "B01":
            beat["lead_silence_s"] = 0.8
            beat["qc"] = {"sparse_by_design": True,
                          "sparse_reason": "hesitant-writer typing: GATE V samples mid-typing frames before the text fills the canvas"}
        for k in ("audio_file", "actual_duration_s", "tail_pad_note", "lead_pad_note", "render_duration_s", "build"):
            if k in ob:
                beat[k] = ob[k]
        if "rendered" in ob.get("shot", {}).get("remotion", {}):
            beat["shot"]["remotion"]["rendered"] = ob["shot"]["remotion"]["rendered"]
        if "actual_duration_s" in beat:
            beat["shot"]["remotion"]["props"]["durationSeconds"] = beat["actual_duration_s"]
        out.append(beat)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"metadata": md, "beats": out}, indent=2, ensure_ascii=False) + "\n")
    print("wrote", path)


build(False)
build(True)
