"""Authors beat_sheet.json and cues.json for "How Touchscreens Work" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log and evidence/measurements.json (touchscreen.py: a simulation, no phone was measured)
or from week-17/_research/facts-touchscreen.md. No person is named."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"
sys.path.insert(0, str(KIT))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · TECH CONCEPTS"
beats = [
    intro(E, "How Touchscreens Work",
          "Hi, I am Row-Haan and this video is about how touchscreens work: how a sheet of glass knows where your "
          "finger is. I simulated a phone screen to find out.",
          "How does a sheet of glass know where my finger is?",
          ["lay a grid under the glass", "watch each crossing's signal", "average the strongest ones"]),
    hf(E, "B01", "THE GRID",
       "Under the glass is a grid of see-through wires: rows one way, columns the other. My simulated screen has "
       "fifteen columns and thirty-two rows. That makes four hundred and eighty crossings, and each one holds a tiny "
       "electric field.",
       "grid", "A Grid Under the Glass", 14),
    hf(E, "B02", "THE FINGER",
       "Your finger conducts electricity. Bring it close, and it pulls some of that field away from the crossing. In "
       "my simulation, the signal there dropped by fourteen percent. The screen isn't feeling how hard you press.",
       "finger", "Your Finger Steals the Field", 13),
    hf(E, "B03", "THE SCAN",
       "A chip sends a signal down one row, listens on every column, then moves to the next row. It compares each "
       "crossing with its untouched value, and your finger shows up as a small hill. Then it starts again, around a "
       "hundred times a second.",
       "scan", "Row by Row", 15),
    hf(E, "B04", "BETWEEN THE WIRES",
       "The crossings are about four millimetres apart, but a finger covers several at once. So the chip takes a "
       "weighted average, where stronger crossings count for more. Over five thousand simulated touches, the nearest "
       "crossing was off by one point six millimetres. The average was off by about a fifth of a millimetre.",
       "between", "Finer Than the Grid", 19),
    hf(E, "B05", "TWO FINGERS",
       "Why check every crossing? If you only measured whole rows and whole columns, two fingers would light up two "
       "of each. That's four possible spots, and two of them are ghosts. Reading every crossing shows just the real "
       "two, and that's how pinch to zoom can work.",
       "ghosts", "Two Fingers, Two Ghosts", 16),
    hf(E, "B06", "GLOVES AND PENS",
       "It's also why gloves are a problem. With one millimetre of fabric in the way, my signal fell to a fifth. A "
       "plastic pen doesn't conduct, so the screen saw almost nothing. Touchscreen gloves have conductive thread in "
       "the tips, which links your finger to the glass.",
       "gloves", "Gloves and Plastic Pens", 16),
    apply_card(E, "If your screen ignores you: dry the glass, wear gloves with conductive tips, and use a finger, not "
                  "a plastic pen.",
               "When Your Screen Ignores You", "Dry glass, and something that conducts.",
               ["Dry the glass.", "Wear gloves with conductive tips.", "Use a finger, not a plastic pen."],
               "It senses what conducts, not what presses."),
    outro(E, "A grid of wires, a small dip in the signal, and a weighted average. I'm Row-Haan, for Humanitarians AI.",
          "How Touchscreens Work"),
]
cues = {
    "B00": {"glass": "a sheet of glass", "sim": "I simulated"},
    "B01": {"grid": "a grid of see-through", "rows": "rows one way", "cols": "columns the other", "fifteen": "fifteen columns",
            "thirty": "thirty-two rows", "cross": "four hundred and eighty", "field": "a tiny electric field"},
    "B02": {"conducts": "conducts electricity", "close": "Bring it close", "pulls": "pulls some of that field", "sim": "my simulation",
            "drop": "dropped by fourteen percent", "press": "how hard you press"},
    "B03": {"send": "sends a signal", "listen": "listens on every column", "next": "the next row", "compare": "It compares each",
            "hill": "a small hill", "again": "starts again", "hundred": "hundred times a second"},
    "B04": {"apart": "four millimetres apart", "covers": "covers several", "avg": "a weighted average", "strong": "stronger crossings",
            "five": "five thousand", "near": "the nearest crossing", "mm": "one point six millimetres", "fifth": "about a fifth"},
    "B05": {"every": "check every crossing", "whole": "whole rows and whole columns", "two": "two fingers would", "four": "four possible spots",
            "ghosts": "are ghosts", "read": "Reading every crossing", "pinch": "pinch to zoom"},
    "B06": {"gloves": "gloves are a problem", "one": "one millimetre of fabric", "fifth": "fell to a fifth", "pen": "plastic pen",
            "nothing": "almost nothing", "thread": "conductive thread", "links": "links your finger"},
    "B07": {"dry": "dry the glass", "gloves": "wear gloves", "finger": "use a finger"},
    "B08": {"close": "a weighted average"},
}
write(HERE, "How Touchscreens Work", "touchscreens-explainer", E, "Touchscreens_RohanV",
      "Tech explainer: how projected capacitive touch works. EXECUTABLE EVIDENCE: touchscreen.py solves the electric field "
      "around one row/column crossing in 3D (untouched, fingertip, glove, plastic pen), moves that response over a 15 x 32 "
      "simulated screen with noise, and measures the position error of the nearest crossing against the weighted average, "
      "and the ghost points of whole-row/column totals. A model, not a measured phone. Facts: "
      "week-17/_research/facts-touchscreen.md (no person named).",
      ["touchscreen", "capacitive touch", "phones", "how it works"], beats, cues)
