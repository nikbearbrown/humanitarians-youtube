"""Authors beat_sheet.json and cues.json for "How Vinyl Records Store Sound" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log (vinyl.py: a synthetic pop track cut into a simulated groove with the RIAA
curve) or from week-15/_research/facts-vinyl.md. B05 plays the groove noise without and with the RIAA round trip.
No person is named."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · AUDIO CONCEPTS"
beats = [
    intro(E, "How Vinyl Records Store Sound",
          "Hi, I am Row-Haan and this video is about how vinyl records store sound: how music becomes a wiggle in "
          "plastic. I simulated a record to see how.",
          "How does a vinyl record hold music in a groove?",
          ["one long spiral, and the music is the wiggle", "turn the bass down when cutting",
           "turn it back up when playing"]),
    hf(E, "B01", "THE GROOVE",
       "A record side is one long spiral groove. The music is the groove's wiggle, and the needle riding in it "
       "traces that wiggle. A twenty-minute side in my simulation makes six hundred and sixty-seven turns, and the "
       "groove is about four hundred and thirty metres long.",
       "groove", "One Long Spiral", 15),
    hf(E, "B02", "STEREO",
       "For stereo, the groove moves two ways at once. Side to side carries what both speakers share; up and down "
       "carries the difference. On my test track, the up-and-down swing was just two percent of the sideways. Move "
       "the bass to one speaker, and that swing grows twenty-four times, to more than half the sideways. That's why "
       "engineers keep bass in the middle.",
       "stereo", "Two Directions at Once", 19),
    hf(E, "B03", "BASS DOWN",
       "Bass makes big, wide wiggles. So when a record is cut, the bass is turned down, by about nineteen decibels at "
       "the very bottom, and the treble is turned up. This curve, called RIAA, was standardised in nineteen "
       "fifty-four. Without it, my groove swung seven times wider, and the grooves would need far more room.",
       "cut", "Turn the Bass Down", 18),
    hf(E, "B04", "AND BACK",
       "On playback, the phono stage does the exact opposite: bass back up, treble back down. Turning the treble down also "
       "turns down the hiss from the groove. In my simulation, the hiss above two kilohertz came out eleven decibels "
       "quieter.",
       "play", "And Back Again", 13),
    hf(E, "B05", "LISTEN",
       "I made the groove noise far louder than a real record's. Here's my track without the curve, then with it.",
       "listen", "Hear the Hiss Drop", 6),
    hf(E, "B06", "NEAR THE LABEL",
       "The record turns at a steady thirty-three and a third a minute, so near the label the groove passes the needle "
       "at less than half the speed: point five one metres a second outside, point two one inside. The same sound is "
       "squeezed into a shorter wiggle, so the last song on a side can lose detail.",
       "inner", "Slower Near the Label", 17),
    apply_card(E, "To get the best from your records: keep the grooves clean, play them through a proper phono "
                  "stage, and expect the inner tracks to lose a little detail.",
               "Get the Best From Vinyl", "A wiggle, a curve, a needle.",
               ["Keep the grooves clean.", "Use a proper phono stage.", "Inner tracks: less detail."],
               "The curve goes down, then back up."),
    outro(E, "One spiral, one wiggle, and a curve that turns it all around. I'm Row-Haan, for Humanitarians AI.",
          "How Vinyl Records Store Sound"),
]
cues = {
    "B00": {"at": "how vinyl records", "wiggle": "a wiggle in", "built": "I simulated"},
    "B01": {"spiral": "one long spiral", "wiggle": "the groove's wiggle", "needle": "the needle", "bump": "traces that wiggle",
            "side": "twenty-minute side", "turns": "sixty-seven turns", "long": "thirty metres"},
    "B02": {"two": "two ways at once", "side": "Side to side", "share": "both speakers share", "up": "up and down",
            "six": "two percent", "move": "Move the bass", "times": "twenty-four times", "middle": "in the middle"},
    "B03": {"bass": "Bass makes big", "cut": "when a record is cut", "nineteen": "nineteen decibels",
            "treble": "treble is turned up", "riaa": "called RIAA", "1954": "fifty-four", "seven": "seven times wider",
            "room": "far more room"},
    "B04": {"opposite": "the exact opposite", "up": "bass back up", "down": "treble back down", "hiss": "the hiss",
            "eleven": "eleven decibels"},
    "B05": {"louder": "far louder", "without": "without the curve", "with": "then with it"},
    "B06": {"steady": "a steady thirty-three", "label": "near the label", "half": "less than half", "out": "five one",
            "in": "two one inside", "squeezed": "squeezed into", "last": "the last song"},
    "B07": {"clean": "grooves clean", "phono": "phono stage", "inner": "inner tracks"},
    "B08": {"close": "turns it all around"},
}
write(HERE, "How Vinyl Records Store Sound", "vinyl-explainer", E, "Vinyl_RohanV",
      "Audio explainer: how vinyl records store sound. EXECUTABLE EVIDENCE: vinyl.py synthesises a pop track, cuts "
      "it into a simulated groove (velocity recording, RIAA cutting curve from 3180/318/75 us), measures the "
      "groove's swing with and without the bass cut, adds surface noise and plays it back with and without the RIAA "
      "round trip, splits stereo into lateral (L+R) and vertical (L-R) motion, and computes the spiral's geometry "
      "(146 mm to 60.3 mm radius, 33 1/3 rpm). B05 plays the noise without and with the curve. A simulation, not a "
      "real record. Facts: week-15/_research/facts-vinyl.md (no person named).",
      ["vinyl", "records", "RIAA", "audio", "how it works"], beats, cues)
