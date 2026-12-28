"""build_sheets.py — authors beat_sheet.json (16:9) and vertical/beat_sheet.json (9:16) for
claude-hai-gpt-6-3-astra-persistent from one spec, so the two aspects never drift. Re-run after editing
narration; it preserves measured audio fields (audio_file, actual_duration_s) already in the sheets.
Numbers from our run are NOT in the sheets: they live in runtime/remotion/src/astraData.ts, generated
from evidence/astra.json by make_scene_data.py. OpenAI's figures are quoted in FACTCHECK.md.
"""
import json
import pathlib

REEL = pathlib.Path(__file__).resolve().parents[1]
SLUG = "claude-hai-gpt-6-3-astra-persistent"
TITLE = "GPT-6.3 Astra: The AI That Works All Day"
TOPIC = "Irreducibly Human"
HAI = "@HumanitariansAI"

B00_OUT = [
    "narrated by an AI voice",
    "Persistent mode: hours on one request",
    "higher scores on OpenAI's hard tests",
    "so set the limits before it starts",
]
B10_PROMPT = "What limits should I set before an AI agent works on my project all day?"
SEED_B01 = "astra-persist"  # typed straight, no trigger (Likhith 2026-12-09 rule)

beats = [
    dict(id="B00", act="ASK", role="COLD OPEN + fellow's opening line (verbatim).",
         text="Hi, I am Likhith, and this video is about GPT-6.3 Astra.",
         pattern="ClaudeComposerAsk", show=[("0.02", "composer"), ("0.10", "greeting"), ("0.25", "ask types"),
                                            ("0.65", "running"), ("0.78", "result lines; first discloses the AI narration")]),
    dict(id="B01", act="BLUF", role="EXECUTIVE-SUMMARY LAW — the BLUF, typed straight (no wrong word on screen, Likhith 2026-12-09).",
         text="In short: AI can now work all day. So set the limits first.",
         pattern="BrutalistHesitantWriter",
         show=[("0.1", "'AI can now work all day. Set limits first.' types, no wrong word"), ("0.85", "line holds")]),
    dict(id="B02", act="HOOK", role="Points 1+2 — released Dec 11, 2026 (system card date); Persistent mode keeps working on one request for hours; in Codex and the Responses API (beta, up to 24 h in the API). Model plans as a caption; Persistent mode is NOT claimed for the ChatGPT app.",
         text="Released December eleventh, Astra's Persistent mode keeps working on one request for hours, in Codex and the API.",
         pattern="AstHook", show=[("0.03", "OpenAI mark + 'GPT-6.3 Astra · released Dec 11, 2026'"),
                                  ("0.10", "a 24-hour clock ring starts sweeping; hours tick past"),
                                  ("0.30", "dark quote card: “It can work independently for hours, sometimes for more than a day” · OpenAI"),
                                  ("0.58", "'Persistent mode is in' → filled pills: Codex · Responses API (beta · up to 24 h)"),
                                  ("0.78", "caption: the Astra model itself: ChatGPT and Codex · Plus, Pro, Business, Edu, Enterprise · API")]),
    dict(id="B03", act="FRAMEWORK", role="Point 3 + 'check results' — a normal answer is one pass in one context window; long jobs are chains of steps and slips compound. TOY (a), assumed 1 % slip/step: 100 steps → 37 % finish; check-and-retry (catches 90 %, 2 retries) → 90 %.",
         text="Long jobs take hundreds of steps, and small slips pile up. Checking each step catches most.",
         pattern="AstChain", show=[("0.03", "pill 'a normal answer: one pass · one context window' → a single block"),
                                   ("0.22", "a chain of 100 step-blocks lays out; toy chip 'toy model · assumed 1 % slip per step'"),
                                   ("0.35", "curve 'no checks' falls as steps grow; marker at 100 steps → 37 %"),
                                   ("0.70", "on 'Checking': accent curve 'check + retry' draws, stays high → 90 % at 100 steps"),
                                   ("0.85", "'our run · Python + numpy' chip")]),
    dict(id="B04", act="MECHANISM", role="Point 4a — general technique (not Astra's published design): plan the work into chunks, save checkpoints; on interruption resume from the last one. TOY (b): 10 h job, 24 h window, interruption every 2 h on average: finished in 24 h restart 5 % vs resume 100 %.",
         text="So agents plan the work and save checkpoints. When a run breaks, they resume, not restart.",
         pattern="AstCheckpoint", show=[("0.03", "chip 'general techniques · not Astra's published design'"),
                                        ("0.08", "a plan: the job split into chunks along a 24-hour track, a flag at each chunk end"),
                                        ("0.25", "two lanes run in time: 'restart from scratch' falls to zero at every interruption tick; 'resume from checkpoint' drops only to its last flag"),
                                        ("0.70", "resume lane reaches 'done' at 11.7 h; restart lane never gets there"),
                                        ("0.80", "10,000 toy runs: finished within 24 h — restart 5 % · resume 100 %")]),
    dict(id="B05", act="MECHANISM", role="Point 4b — condense notes when the context fills (general technique). OpenAI's API docs do say a persistent run can resume after context compaction. TOY (c): 200k limit (assumed): no condensing stops at step 57; condensing completes 400 steps, condensed 6 times.",
         text="When memory fills up, they condense their notes and keep going.",
         pattern="AstCondense", show=[("0.03", "dashed line 'context limit · 200k tokens (assumed)'"),
                                      ("0.10", "the context curve climbs step by step; at the limit a notes stack squeezes into a short summary and the curve drops"),
                                      ("0.35", "grey marker: 'no condensing: stops at step 57'"),
                                      ("0.60", "sawtooth runs to step 400: 'condensed 6 times · all 400 steps'"),
                                      ("0.80", "caption: OpenAI's API docs: a persistent run can resume “after context compaction”")]),
    dict(id="B06", act="EVIDENCE", role="Point 5 — OpenAI's own internal evaluations, exact wording: KernelGen 1P 76.5 % vs 60.8 % at max effort; math research problems open when first posed, given up to 24 h per problem, 78.5 % vs 67.3 %.",
         text="Does it help? In OpenAI's internal tests, scores rose on fast code for custom chips, and hard math.",
         pattern="AstResults", show=[("0.03", "two paired bar groups appear, labelled with OpenAI's wording"),
                                     ("0.15", "KernelGen 1P: 'max effort' bar grows to 60.8 %; 'persistent mode' bar grows to 76.5 % (accent)"),
                                     ("0.45", "math research problems that were open when first posed (up to 24 h per problem): 67.3 % → 78.5 %"),
                                     ("0.80", "source chip: OpenAI's own internal evaluations · Introducing GPT-6.3 Astra")]),
    dict(id="B07", act="APPLICATION", role="Point 6 — cost: 'Persistent reasoning can increase token usage and cost' (API docs); price per 1M tokens unchanged from GPT-6.2 Astra: $8 input, $0.40 cached input, $40 output. Token stacks are an illustration, not to scale.",
         text="But it can use far more tokens, at the same price per token.",
         pattern="AstCost", show=[("0.03", "two token stacks: 'a normal answer' short, 'a persistent run' grows tall · illustration, not to scale"),
                                  ("0.30", "the same price tag hangs on both: $8 input · $0.40 cached · $40 output, per 1M tokens"),
                                  ("0.55", "quote card: “Persistent reasoning can increase token usage and cost.” · OpenAI API docs")]),
    dict(id="B08", act="FALSIFIABILITY", role="Point 7 — OpenAI's own caution, quoted: 'in some evaluations, it was also more likely to continue past warnings or take actions beyond what the user had asked it to do' (vs GPT-6.2 Astra); 'These regressions were primarily in lower-severity behaviors.' The 29.3 % figure is left out (system card labels it differently).",
         text="OpenAI says in some evaluations it was more likely to continue past warnings, or take actions beyond what the user had asked.",
         pattern="AstCaution", show=[("0.03", "drawn track: an agent dot moves along a path toward a warning sign"),
                                     ("0.25", "the dot passes the sign and keeps going (illustration)"),
                                     ("0.35", "quote card types in OpenAI's words; 'continue past warnings' and 'take actions beyond what the user had asked' marked"),
                                     ("0.75", "small pills: compared with GPT-6.2 Astra · “primarily in lower-severity behaviors” · OpenAI")]),
    dict(id="B09", act="APPLICATION", role="Point 8 — supervise a long run: least privilege, a token + time budget, a sandbox, checkpoints a person reviews, no payments / deletions / settings changes without a human approving. Our recommendation, not OpenAI's list.",
         text="Stay in control with least privilege, a token and time budget, a sandbox, human checkpoints, and no payments, deletions or settings changes without approval.",
         pattern="AstFence", show=[("0.03", "five rows appear empty; each lights in narration order"),
                                   ("0.08", "key: least privilege"), ("0.22", "meter: token + time budget"),
                                   ("0.36", "box: a sandbox"), ("0.48", "Professor Bear portrait + flag: checkpoints a person reviews"),
                                   ("0.62", "gate: payments · deletions · settings → 'needs a human yes' (accent)")]),
    dict(id="B10", act="YOUR_TURN", role="Point 9 close + HANDOFF LAW — prompt read verbatim.",
         text="Longer runs mean better answers on hard tasks, and more reason to set limits first. Your turn. Ask Claude: what limits should I set before an AI agent works on my project all day?",
         pattern="ClaudeComposerAsk", show=[("0.02", "composer"), ("0.10", "'Your turn.'"), ("0.25", "prompt"), ("0.70", "running"), ("0.80", "two lines")]),
    dict(id="B11", act="OUTRO", role="Default Humanitarians AI outro (HaiOutro): title restate, HAI mark, Subscribe + handle, AI-narration note.",
         text="GPT-6.3 Astra. At Humanitarians AI.",
         pattern="HaiOutro", show=[("0.02", "HAI mark scales in, full size"), ("0.12", "title restates"),
                                   ("0.30", "Subscribe pill + @HumanitariansAI"), ("0.30", "AI-narration disclosure note")]),
]


def props(b, P):
    pid = b["id"]
    if pid == "B00":
        return dict(greeting="Hey, Likhith" if P else "Namaskaram, Likhith", topic=TOPIC, segment="GPT-6.3 Astra",
                    command="How can an AI work on one task for a whole day?", runningText="thinking…",
                    output=B00_OUT, folderLabel=HAI, modelLabel="Claude")
    if pid == "B01":
        return dict(text="AI can now\nwork all day.\nSet limits first." if P else "AI can now work all day.\nSet limits first.",
                    triggerWords="", replacementWords="", seed=SEED_B01, face="serif",
                    fontSize=190 if P else 128, lineSpacing=2.0 if P else 1.75, align="center", charMs=15, jitter=14,
                    mistakeRate=0, hesitateWithin=0, hesitateBetween=0, accent="#A44A32")
    if pid == "B10":
        return dict(greeting="Your turn.", topic=TOPIC, segment="Your turn", command=B10_PROMPT,
                    runningText="paste this into Claude…",
                    output=["list permissions, budget, checkpoints", "then mark what needs your yes"], folderLabel=HAI, modelLabel="Claude")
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
        "audience": "students and the public: how an AI can keep working on one task for up to a day (GPT-6.3 Astra's Persistent mode), and how to supervise a long run safely",
        "register": "Plain", "engine": "kokoro", "voice": "am_onyx", "voice_kokoro": "am_onyx",
        "palette": "claude", "style_preset": "claude", "ground": "#FAF9F5",
        "aspect_ratio": "9:16" if P else "16:9", "fit": "pad" if P else "contain", "captions": False,
        "channel": HAI, "folderLabel": HAI,
        "greeting": "Hey, Likhith" if P else "Namaskaram, Likhith",
        "greeting_note": "Likhith's standing greeting for this aspect (landscape Namaskaram, vertical Hey).",
        "presenter": "Likhith (fellow)", "target_duration_s": 60, "aspects": ["16:9", "9:16"],
        "note": "Fellow AI topic reel. Native 16:9 + 9:16; every custom pattern has a <Pattern>916 twin. Review cut only. Every on-screen number from our run comes from evidence/astra_run.py (numpy, seed 2026): three TOY models with assumed inputs, labelled as toys on screen and never presented as Astra's numbers. OpenAI's figures are citations (FACTCHECK.md).",
        "ai_narration_disclosure": "On screen at B00 (first result line) and B11 (outro note).",
        "pronounce": {"Your": "jˈɔːɹ", "Likhith": "lˈɪkɪθ", "GPT-6.3": "dʒˌiːpˌiːtˈiː sˈɪks pɔɪnt θɹˈiː"},
        "pronounce_note": "Voice-only IPA. Your: stressed; Likhith: LIK-ith; GPT-6.3: 'six point three' (default G2P read 'six. three' in B00). On-screen text unchanged.",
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
        for k in ("audio_file", "actual_duration_s", "tail_pad_note", "lead_pad_note", "render_duration_s", "build", "spoken_as"):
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
