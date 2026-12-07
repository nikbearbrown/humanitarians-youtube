# SCRIPT — YOLO: How AI Spots Every Object in Real Time

Narration as generated. **AI voice** (Kokoro `am_onyx`), not a recording of Likhith.

**B00 · ASK** — Hi, I am Likhith, and this video is about YOLO.

**B01 · BLUF** — The idea: look once, and find every object in the frame.

**B02 · HOOK** — Boxes snap around every car, person and bike, thirty times a second. How?

**B03 · OLD_WAY** — Until 2015, R-CNN proposed about two thousand regions per image, checking each one. Accurate, but too slow for video.

**B04 · FRAMEWORK** — In 2015, Joseph Redmon's team proposed YOLO: You Only Look Once. One network, one pass.

**B05 · MECHANISM** — A seven by seven grid: each cell predicts boxes, a confidence, and a class.

**B06 · EVIDENCE** — Many cells see the same car. Non-max suppression keeps the surest box, dropping overlaps by intersection over union.

**B07 · RESULT** — The paper ran at forty-five frames a second; a smaller version, about a hundred fifty-five.

**B08 · TRADE-OFF** — Small things packed close, like a flock of birds, get missed. Later versions improved. Now it's in traffic cameras, drones, sports and factories.

**B09 · CLOSE** — In 2020, Redmon quit vision research over military uses and privacy. The faster AI sees, the more it matters who's watching.

**B10 · YOUR_TURN** — Your turn. Ask Claude: which cameras near me run object detection, and who gets the data?

**B11 · OUTRO** — YOLO. At Humanitarians AI.
