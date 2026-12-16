"""Authors beat_sheet.json and cues.json for "How Green Screens Work" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log and evidence/measurements.json (greenscreen.py: a made-up studio shot where the
true alpha is known; no footage, no people) or from week-16/_research/facts-greenscreen.md. No person is named."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · TECH CONCEPTS"
beats = [
    intro(E, "How Green Screens Work",
          "Hi, I am Row-Haan and this video is about how green screens work: how software decides which pixels to "
          "throw away. I built a pretend studio shot, where I know the right answer, to test it.",
          "How does software know which pixels are the green screen?",
          ["give every pixel an alpha", "measure how green it is", "light the screen evenly"]),
    hf(E, "B01", "ALPHA",
       "Swapping out a green screen isn't on or off. Every pixel gets a number called alpha: one is all subject, zero "
       "is all screen, and the edges of hair or a veil sit in between. The new background shows through by that amount.",
       "alpha", "Every Pixel Gets an Alpha", 14),
    hf(E, "B02", "HARD KEY",
       "The simplest key asks one question: is this pixel close to the screen colour? Yes or no. I gave it its best "
       "threshold, and it still lost every strand of hair, and my see-through veil vanished completely, because it "
       "only has two answers.",
       "hard", "Yes or No", 14),
    hf(E, "B03", "COLOUR DIFFERENCE",
       "Real keyers measure how much greener a pixel is than its red and blue. Pure screen is the most, the subject "
       "is none, and the edges land in between. My veil came back at forty-one percent, against a true forty, and "
       "the error on the hair dropped by more than two thirds.",
       "difference", "How Much Greener", 16),
    hf(E, "B04", "SPILL",
       "Light bounces off the screen onto the subject, so edges pick up a green tint: twenty-four levels on my grey "
       "shirt. The fix is simple: never let green be higher than the brighter of red and blue. The tint dropped to zero.",
       "spill", "Green Spill", 14),
    hf(E, "B05", "WHY GREEN",
       "Why green? Most camera sensors have twice as many green pixels as red or blue, so green comes out cleaner: "
       "about thirty percent less noise in my test. But the screen colour vanishes from the subject too. A green "
       "scarf lost ninety-nine percent of itself on a green screen, and none of itself on blue.",
       "why", "Why Green", 17),
    hf(E, "B06", "LIGHTING",
       "And the screen has to be lit evenly. With one corner a third darker and a fold in the cloth, the key left "
       "nearly a third of the background behind. With even light, half a percent.",
       "light", "Light It Evenly", 12),
    apply_card(E, "To shoot your own: light the screen evenly, stand well back from it, and don't wear its colour.",
               "Shoot Your Own", "Even light, some distance, no green.",
               ["Light the screen evenly.", "Stand well back from it.", "Don't wear the screen's colour."],
               "Even light beats clever software."),
    outro(E, "Alpha, colour difference, and an evenly lit screen. I'm Row-Haan, for Humanitarians AI.",
          "How Green Screens Work"),
]
cues = {
    "B00": {"throw": "throw away", "built": "I built", "answer": "the right answer"},
    "B01": {"onoff": "on or off", "alpha": "called alpha", "one": "one is all subject", "zero": "zero is all screen",
            "edges": "the edges of hair", "shows": "shows through"},
    "B02": {"close": "close to the screen colour", "yesno": "Yes or no", "best": "its best threshold",
            "hair": "every strand of hair", "veil": "see-through veil", "two": "two answers"},
    "B03": {"greener": "how much greener", "pure": "Pure screen", "none": "the subject is none",
            "between": "land in between", "veil": "forty-one percent", "hair": "the error on the hair"},
    "B04": {"bounce": "Light bounces", "tint": "a green tint", "levels": "twenty-four levels", "fix": "The fix is simple",
            "never": "never let green", "zero": "dropped to zero"},
    "B05": {"why": "Why green", "twice": "twice as many green", "noise": "thirty percent less noise",
            "vanish": "vanishes from the subject", "scarf": "A green scarf", "blue": "none of itself on blue"},
    "B06": {"even": "lit evenly", "corner": "one corner a third darker", "fold": "a fold in the cloth",
            "third": "nearly a third", "half": "half a percent"},
    "B07": {"light": "light the screen evenly", "back": "stand well back", "wear": "don't wear"},
    "B08": {"close": "an evenly lit screen"},
}
write(HERE, "How Green Screens Work", "green-screens-explainer", E, "GreenScreens_RohanV",
      "Tech explainer: how chroma keying works. EXECUTABLE EVIDENCE: greenscreen.py builds a made-up 960x540 studio "
      "shot (a figure with fine hair strands and a semi-transparent veil, true alpha known), adds screen spill and a "
      "simulated colour-filter-mosaic sensor with noise, and scores a hard colour-distance key (best threshold by sweep) against a "
      "colour-difference key (clip levels by sweep), spill suppression, green vs blue screens, a green scarf, and even "
      "vs uneven screen light. No footage, no people. Facts: week-16/_research/facts-greenscreen.md (no person named).",
      ["green screen", "chroma key", "video", "how it works"], beats, cues)
