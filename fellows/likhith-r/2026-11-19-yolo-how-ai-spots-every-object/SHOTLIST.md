# SHOTLIST — YOLO: How AI Spots Every Object in Real Time

Native 16:9 (3840×2160) and 9:16 (2160×3840, `vertical/`). 12 beats · Kokoro `am_onyx` at speed 1.25 · @HumanitariansAI · 60.000 s.
Every computed number and box comes from `evidence/yolo_toy.py` via the generated `runtime/remotion/src/yoloData.ts`.

| # | Act | Pattern (→ 916 twin) | Show |
|---|---|---|---|
| B00 | ASK | ClaudeComposerAsk | "Namaskaram, Likhith" (9:16 "Hey, Likhith") · ask · 4 lines, first = "narrated by an AI voice" |
| B01 | BLUF | BrutalistHesitantWriter | "A detector looks repeatedly to find every object." → "once" |
| B02 | HOOK | YoHook | drawn street · 5 boxes snap on (car 0.90, car 0.89, person 0.85, person 0.92, bike 0.91) · 2 cars / 2 people / 1 bike · live frame counter · "How so fast?" |
| B03 | OLD WAY | YoOld | 2,000 regions (about) pile up · region N → CNN → car? person? · accurate / too slow for live video |
| B04 | FRAMEWORK | YoIdea | paper card (Redmon et al. · 2015 · CVPR 2016) · image → one network → all boxes · 2,000 checks (about) vs 1 pass |
| B05 | MECHANISM | YoGrid | 7 × 7 grid · responsible cells · cell (5, 2): 2 boxes + confidence, 20 class scores · 7 × 7 × 30 = 1,470 |
| B06 | EVIDENCE | YoNms | 21 toy boxes · IoU = overlap ÷ union = 13,062 ÷ 18,017 = 0.72 · same class, IoU over 0.5 → drop · car table · 21 → 5 kept · 16 dropped |
| B07 | RESULT | YoSpeed | bars 45 / 155 fps vs 30 fps line · 22.2 / 6.5 ms vs 33.3 ms budget |
| B08 | TRADE-OFF | YoCatch | 14 birds in 4 cells · 2 per cell · at most 8 · later versions improved · traffic cameras / drones / sports / factory lines |
| B09 | CLOSE | YoClose | 2020 · Redmon stops CV research · military uses / privacy concerns · camera on a pole · "Who is watching?" |
| B10 | YOUR TURN | ClaudeComposerAsk | prompt read aloud |
| B11 | OUTRO | HaiOutro | HAI mark · title · Subscribe · "Narrated by an AI voice." |
