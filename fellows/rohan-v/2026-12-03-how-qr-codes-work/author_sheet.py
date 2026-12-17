"""Authors beat_sheet.json and cues.json for "How QR Codes Work" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log (qr.py: my own encoder, checked by OpenCV's decoder and encoder) or from
week-14/_research/facts-qr.md. No person is named."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · TECH CONCEPTS"
beats = [
    intro(E, "How QR Codes Work",
          "Hi, I am Row-Haan and this video is about how QR codes work: how a square of dots holds a link, and why a "
          "scratched one still scans. I built my own encoder to see how.",
          "How does a QR code hold a link, and still scan when it's scratched?",
          ["corner squares tell the camera where it is", "the bytes snake through the grid",
           "spare bytes repair the damage"]),
    hf(E, "B01", "PARTS",
       "A QR code is a grid of squares called modules: mine is twenty-nine by twenty-nine. Three big corner squares "
       "tell the camera where the code is and which way up. Their stripes, one, one, three, one, one, were picked "
       "because that pattern is rare in print.",
       "anatomy", "Squares With Jobs", 17),
    hf(E, "B02", "DATA",
       "Almost everything else is data. The link becomes bytes, which snake through the grid two columns at a time, from "
       "the bottom right corner. My link is twenty-eight bytes, plus a short header.",
       "zigzag", "Snaking Through the Grid", 12),
    hf(E, "B03", "MASK",
       "Data can form patterns that confuse a camera, like a fake corner square. So the encoder tries eight masks "
       "that flip the data, scores each, and keeps the cleanest. Mine scored five hundred and nine; no mask at all, "
       "eight hundred and sixty-seven.",
       "mask", "Eight Masks, One Winner", 16),
    hf(E, "B04", "REPAIR",
       "Spare bytes let a scanner repair damage, using a method called Reed-Solomon. At the highest of four levels, "
       "about two thirds of the bytes are spares, and they can repair up to about thirty percent of the bytes, if the "
       "damage is spread out. When I destroyed random "
       "bytes, the decoder failed exactly where the maths said it would, in over ninety-nine percent of trials.",
       "repair", "Built to Be Scratched", 19),
    hf(E, "B05", "LOGO",
       "That's how a logo fits in the middle: the scanner treats it as damage. On my highest-level code, a blank "
       "square thirteen modules wide still scanned. At the lowest level, only four.",
       "logo", "Room for a Logo", 11),
    hf(E, "B06", "ORIGIN",
       "QR codes came from Denso Wave, a Toyota group parts maker, in nineteen ninety-four, to track car parts. It "
       "patented the design but chose not to enforce the patent, so anyone can make them. And since a QR code is just a link in "
       "disguise, check where it goes before you tap.",
       "origin", "From Car Parts to Menus", 16),
    apply_card(E, "To make a good QR code: leave a blank border around it, pick a higher level if it will get dirty "
                  "or carry a logo, and keep the link short so the code stays small.",
               "Make a Good QR Code", "Corners, a border, spare bytes.",
               ["Leave a blank border.", "Higher level for logos or dirt.", "Short link, smaller code."],
               "Spare bytes turn small damage into nothing."),
    outro(E, "Corners to find it, a snake of bytes, and spares to fix it. I'm Row-Haan, for Humanitarians AI.",
          "How QR Codes Work"),
]
cues = {
    "B00": {"at": "how QR codes work", "holds": "holds a link", "scratched": "scratched one", "built": "I built"},
    "B01": {"grid": "a grid of squares", "mine": "twenty-nine by", "corners": "Three big corner", "way": "which way up",
            "stripes": "Their stripes", "rare": "rare in print"},
    "B02": {"data": "else is data", "bytes": "becomes bytes", "two": "two columns", "corner": "bottom right",
            "eight": "twenty-eight bytes", "header": "a short header"},
    "B03": {"confuse": "confuse a camera", "fake": "a fake corner", "eight": "eight masks", "flips": "flip the data",
            "keeps": "keeps the cleanest", "zero": "Mine scored", "none": "no mask at all"},
    "B04": {"spare": "Spare bytes", "rs": "Reed-Solomon", "levels": "four levels", "thirds": "two thirds",
            "third": "thirty percent", "destroyed": "When I destroyed", "maths": "the maths said", "ninety": "ninety-nine"},
    "B05": {"logo": "a logo fits", "damage": "as damage", "thirteen": "thirteen modules", "four": "only four"},
    "B06": {"denso": "Denso Wave", "parts": "track car parts", "patent": "the patent", "free": "anyone can make",
            "link": "a link in", "check": "check where"},
    "B07": {"border": "blank border", "level": "a higher level", "short": "the link short"},
    "B08": {"close": "spares to fix it"},
}
write(HERE, "How QR Codes Work", "qr-codes-explainer", E, "QRCodes_RohanV",
      "Tech explainer: how QR codes work. EXECUTABLE EVIDENCE: qr.py is a from-scratch QR encoder (byte mode, "
      "versions 1-6, levels L/M/Q/H, all 8 masks with the penalty rules); OpenCV's QRCodeDetector decodes its codes "
      "and OpenCV's own encoder builds the identical grid; then whole codewords are destroyed at random (seeded) and "
      "a centre square is blanked, per level. Facts: week-14/_research/facts-qr.md (no person named).",
      ["QR codes", "Reed-Solomon", "error correction", "how it works"], beats, cues)
