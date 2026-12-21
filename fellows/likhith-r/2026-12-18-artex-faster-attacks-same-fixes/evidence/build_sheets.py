"""build_sheets.py — authors beat_sheet.json (16:9) and vertical/beat_sheet.json (9:16) for claude-hai-artex
from one spec, so the two aspects never drift. Re-run after editing narration; it preserves measured audio
fields (audio_file, actual_duration_s) already in the sheets.
Numbers from our toy runs are NOT in the sheets: they live in runtime/remotion/src/artexData.ts, generated
from evidence/artex.json by make_scene_data.py. Cited figures (Microsoft, CrowdStrike) are scene props/defaults
and are checked in FACTCHECK.md.
"""
import json
import pathlib

REEL = pathlib.Path(__file__).resolve().parents[1]
SLUG = "claude-hai-artex"
TITLE = "ARTEX: Faster Attacks, Same Fixes"
TOPIC = "Irreducibly Human"
HAI = "@HumanitariansAI"

B00_OUT = [
    "narrated by an AI voice",
    "AI agents now run some attacks",
    "they move faster, not smarter",
    "the old defences still work",
]
B10_PROMPT = "Which of my accounts still lack two-step sign-in, and what should I fix first?"
SEED_B01 = "artex-v"  # typed straight, no trigger (Likhith 2026-12-09 rule)

beats = [
    dict(id="B00", act="ASK", role="COLD OPEN + fellow's opening line (verbatim).",
         text="Hi, I am Likhith, and this video is about ARTEX.",
         pattern="ClaudeComposerAsk", show=[("0.02", "composer"), ("0.10", "greeting"), ("0.25", "ask types"),
                                            ("0.65", "running"), ("0.78", "result lines; first discloses the AI narration")]),
    dict(id="B01", act="BLUF", role="EXECUTIVE-SUMMARY LAW — the BLUF, typed straight (no wrong word on screen, Likhith 2026-12-09).",
         text="AI makes old attacks faster. Old defences still work.",
         pattern="BrutalistHesitantWriter",
         show=[("0.1", "'AI makes old attacks faster. Old defences still work.' types, no wrong word"), ("0.85", "line holds")]),
    dict(id="B02", act="HOOK", role="Point 1 — FBI PSA I-120526-PSA (5 Dec 2026): actors use AI agents to automate attacks; good news: the defences exist today.",
         text="The FBI warns some attacks are now run by AI agents. Good news: you can switch the defences on today.",
         pattern="ArtexHook", show=[("0.03", "PSA card: FBI · I-120526-PSA · 5 Dec 2026 + its title"),
                                    ("0.30", "a chain of four steps runs by itself, a small agent dot hopping between them"),
                                    ("0.58", "four switches flip ON one by one: the defences"),
                                    ("0.80", "'you can switch these on today'")]),
    dict(id="B03", act="FRAMEWORK", role="Point 2 — what ARTEX is (FBI FLASH 13 Nov 2026): open-source, LLM-driven, multi-agent pentest platform; turns a plain-language goal into commands run by specialised agents (Mandiant: six sub-agents); no model of its own, plugs into outside LLMs. 'Planner/worker' and 'not malware, not a flaw, no patch' were NOT found in any source read: left out.",
         text="ARTEX is open-source testing software. Its agents run standard tools, read results, and choose the next step.",
         pattern="ArtexWhat", show=[("0.03", "'goal in plain words' card"),
                                    ("0.22", "a loop of three stations lights in order: run a standard tool → read the results → decide again"),
                                    ("0.45", "a dot laps the loop"),
                                    ("0.62", "a plug to 'an outside AI model': no model of its own · FBI"),
                                    ("0.78", "chips: open source · published for authorised testing")]),
    dict(id="B04", act="EVIDENCE", role="Point 3 — published July 2026 for authorised testing; in real intrusions within weeks; withdrawn October 2026, forks spread. Microsoft: sign-in attempts at 2,250+ tenants. CrowdStrike: ~290 orgs targeted, nearly 60 countries. No country or group names, spoken or shown (Likhith, 2026-12-20).",
         text="Built for authorised testing, it soon turned up in real attacks.",
         pattern="ArtexMisuse", show=[("0.03", "timeline: Jul 2026 published · Oct 2026 withdrawn; copies keep branching after"),
                                      ("0.40", "Microsoft card: tried to sign in to 2,250+ tenants"),
                                      ("0.58", "CrowdStrike card: ~290 organisations targeted, nearly 60 countries"),
                                      ("0.80", "'targeted ≠ breached'")]),
    dict(id="B05", act="MECHANISM", role="Point 4 — same stages a human follows; agents move through them in hours not days, many targets at once. Toy (assumed): 96 h vs 2.5 h; 10 targets 40 days vs 2.5 h. Microsoft: 'ARTEX does not introduce new attack techniques' (CISA agrees). FBI FLASH + Microsoft: some cases < 3 h to privileged access.",
         text="It follows the same steps a human would, just in hours instead of days, against many targets at once.",
         pattern="ArtexPace", show=[("0.03", "four stage labels: find exposed systems · try passwords · look around · keep going"),
                                    ("0.15", "human bar fills stage by stage to 4 days (toy)"),
                                    ("0.38", "agent bar: same four stages, 2.5 hours"),
                                    ("0.58", "ten targets: human row of 40 days vs ten agent rows in parallel, 2.5 h"),
                                    ("0.78", "Microsoft: no new techniques · FBI: some cases under 3 hours")]),
    dict(id="B06", act="FRAMEWORK", role="Point 5 — what it relies on: internet-facing admin consoles, known unpatched flaws, reused passwords without MFA or rate limits, secrets in code or logs, over-privileged cloud keys.",
         text="It relies on old gaps: exposed admin pages, unpatched flaws, reused passwords, leaked secrets, overpowered keys.",
         pattern="ArtexGaps", show=[("0.03", "a drawn wall with five gaps"),
                                    ("0.12", "each gap gets its label as it is named: exposed admin console · known unpatched flaw · reused password, no MFA · secret in code or logs · over-privileged key"),
                                    ("0.82", "'nothing new'")]),
    dict(id="B07", act="WORKED_EXAMPLE", role="Point 6a — org precautions: every step must succeed, so each defence multiplies the odds down. Toy (assumed odds): 35 % → 0.09 % with five defences.",
         text="Every step must work, so each defence cuts the odds: hide consoles, patch, strong sign-in, short-lived keys.",
         pattern="ArtexOdds", show=[("0.03", "four steps × odds; product = 35 % (toy)"),
                                    ("0.25", "defences switch on one at a time; the bar drops: 12 % · 8.7 % · 1 % · 0.8 % · 0.09 %"),
                                    ("0.80", "toy · assumed odds · evidence/artex_run.py")]),
    dict(id="B08", act="APPLICATION", role="Point 6b — rate-limit sign-ins (spray arithmetic: 2,900/min peak over 327 accounts = 12,771/acct/day; rate limit 480; lockout 240); watch identity logs; test yourself continuously.",
         text="Rate limits cut twelve thousand guesses a day to hundreds. Watch sign-in logs, and test yourself, as attackers do.",
         pattern="ArtexSpray", show=[("0.03", "Microsoft: 2,900 per minute peak · 327 accounts"),
                                     ("0.12", "per account per day: no limit 12,771 · rate limit 480 · lockout 240 (toy rules)"),
                                     ("0.58", "a log line lights: new credential added · role changed"),
                                     ("0.78", "'test yourself continuously'")]),
    dict(id="B09", act="APPLICATION", role="Point 7 — everyone: unique passwords in a manager, MFA/passkeys, updates on, care with urgent messages; FBI AI rule: tools reading untrusted content must not pay or change settings without human approval.",
         text="For everyone: a password manager, passkeys, updates on. And AI that reads email should never pay or change settings without you.",
         pattern="ArtexEveryone", show=[("0.03", "three tiles: password manager · passkeys · updates on"),
                                        ("0.30", "small tile: urgent message? slow down"),
                                        ("0.48", "an AI reading an email; its 'Pay' and 'Change settings' buttons stay locked until a person approves"),
                                        ("0.70", "FBI PSA: human validation before payments or settings"),
                                        ("0.78", "labelled card: ARTEX itself followed hidden instructions on web pages · one researcher, Endor Labs blog, fixed in v0.7.1")]),
    dict(id="B10", act="YOUR_TURN", role="Point 8 close + HANDOFF LAW — prompt read verbatim.",
         text="Faster, not smarter. Your turn. Ask Claude: which of my accounts still lack two-step sign-in, and what should I fix first?",
         pattern="ClaudeComposerAsk", show=[("0.02", "composer"), ("0.10", "'Your turn.'"), ("0.25", "prompt"),
                                            ("0.70", "running"), ("0.80", "two lines")]),
    dict(id="B11", act="OUTRO", role="Default Humanitarians AI outro (HaiOutro): title restate, HAI mark, Subscribe + handle, AI-narration note.",
         text="ARTEX. At Humanitarians AI.",
         pattern="HaiOutro", show=[("0.02", "HAI mark scales in, full size"), ("0.12", "title restates"),
                                   ("0.30", "Subscribe pill + @HumanitariansAI"), ("0.30", "AI-narration disclosure note")]),
]


def props(b, P):
    pid = b["id"]
    if pid == "B00":
        return dict(greeting="Hey, Likhith" if P else "Namaskaram, Likhith", topic=TOPIC, segment="ARTEX",
                    command="What is ARTEX, and how do I stay safe from it?", runningText="thinking…",
                    output=B00_OUT, folderLabel=HAI, modelLabel="Claude")
    if pid == "B01":
        return dict(text="AI makes old\nattacks faster.\nOld defences\nstill work." if P else "AI makes old attacks faster.\nOld defences still work.",
                    triggerWords="", replacementWords="", seed=SEED_B01, face="serif",
                    fontSize=170 if P else 120, lineSpacing=1.8 if P else 1.75, align="center", charMs=15, jitter=14,
                    mistakeRate=0, hesitateWithin=0, hesitateBetween=0, accent="#A44A32")
    if pid == "B10":
        return dict(greeting="Your turn.", topic=TOPIC, segment="Your turn", command=B10_PROMPT,
                    runningText="paste this into Claude…",
                    output=["list your accounts", "then add passkeys to the most important"], folderLabel=HAI, modelLabel="Claude")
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
        "audience": "students and the public: how the ARTEX AI hacking framework speeds up old attacks, and the precautions that keep systems safe",
        "register": "Plain", "engine": "kokoro", "voice": "am_onyx", "voice_kokoro": "am_onyx",
        "palette": "claude", "style_preset": "claude", "ground": "#FAF9F5",
        "aspect_ratio": "9:16" if P else "16:9", "fit": "pad" if P else "contain", "captions": False,
        "channel": HAI, "folderLabel": HAI,
        "greeting": "Hey, Likhith" if P else "Namaskaram, Likhith",
        "greeting_note": "Likhith's standing greeting for this aspect (landscape Namaskaram, vertical Hey).",
        "presenter": "Likhith (fellow)", "target_duration_s": 60, "aspects": ["16:9", "9:16"],
        "note": "Fellow AI topic reel, calm and protective; about half on defence. Native 16:9 + 9:16; every custom pattern has a <Pattern>916 twin. Review cut only. Every toy number on screen comes from evidence/artex_run.py (numpy, seed 2026, no network, no tools, no attack code), labelled on screen as a toy. Microsoft/CrowdStrike/FBI/CISA figures are citations (FACTCHECK.md). No victims named.",
        "ai_narration_disclosure": "On screen at B00 (first result line) and B11 (outro note).",
        "pronounce": {"Your": "jˈɔːɹ", "Likhith": "lˈɪkɪθ", "ARTEX": "ˈɑːɹtɛks"},
        "pronounce_note": "Voice-only IPA. Your: stressed; Likhith: LIK-ith; ARTEX: AR-tex (a word, not letters). On-screen text unchanged.",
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
