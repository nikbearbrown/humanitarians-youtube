"""Authors beat_sheet.json and cues.json for "How MIDI Works" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log (midi.py: an original tune written as a .mid file byte by byte, my own parser
and instruments) or from week-14/_research/facts-midi.md. B05 plays the same file through my two instruments.
No person is named."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · AUDIO CONCEPTS"
beats = [
    intro(E, "How MIDI Works",
          "Hi, I am Row-Haan and this video is about how MIDI works: how music gets sent as tiny messages instead of "
          "sound. I wrote my own file and player to see how.",
          "How does MIDI send music without sending any sound?",
          ["three bytes for every note", "a file is a list of timed messages", "the instrument makes the sound"]),
    hf(E, "B01", "MESSAGES",
       "MIDI doesn't carry sound. It carries instructions. Press a key, and the keyboard sends three bytes: note on, "
       "then which key and how hard you hit it, both from zero to one hundred and twenty-seven. Middle C is note sixty. "
       "Let go, and it sends note off.",
       "messages", "Three Bytes per Note", 15),
    hf(E, "B02", "THE FILE",
       "A MIDI file is a list of those messages, each with a wait before it, like a player-piano roll. I wrote an "
       "eight-bar tune with melody, bass, chords and drums. The whole file is one thousand three hundred and "
       "forty-eight bytes. The same sixteen seconds as CD-quality audio is about two thousand times bigger.",
       "file", "A Player-Piano Roll", 18),
    hf(E, "B03", "THE WIRE",
       "The original cable sends thirty-one thousand two hundred and fifty bits a second. One byte takes three "
       "hundred and twenty microseconds, so a note takes about a millisecond. A four-note chord arrives one note at "
       "a time: the last one just under three milliseconds after the first.",
       "wire", "One Note at a Time", 16),
    hf(E, "B04", "EDITS",
       "Because it's instructions, it's easy to change. Speeding my tune up from one hundred and twenty to one "
       "hundred and sixty beats a minute changed three bytes of the file. Swapping the melody's instrument changed "
       "just one.",
       "edits", "Change a Byte, Change the Song", 12),
    hf(E, "B05", "LISTEN",
       "Here's the same file, played by two instruments I made: a soft piano, then a bright pluck.",
       "listen", "Same File, New Sound", 6),
    hf(E, "B06", "RIVALS AGREE",
       "MIDI exists because rival makers agreed on one language. It was proposed in nineteen eighty-one, and in "
       "January nineteen eighty-three, a Sequential Circuits synth and a Roland synth played together in public. "
       "Over forty years later, the same note messages still run keyboards and music apps, now over USB and "
       "Bluetooth.",
       "history", "Rivals Agree", 18),
    apply_card(E, "To try it: open a free music-making app, play or draw a few notes, then change the instrument and "
                  "watch the same notes sound new.",
               "Try MIDI Yourself", "Notes are messages you can edit.",
               ["Open a free music-making app.", "Play or draw a few notes.", "Change the instrument."],
               "The notes stay; the sound is up to you."),
    outro(E, "Note on, which key, and how hard. I'm Row-Haan, for Humanitarians AI.", "How MIDI Works"),
]
cues = {
    "B00": {"at": "how MIDI works", "messages": "tiny messages", "sound": "instead of sound", "built": "I wrote"},
    "B01": {"nosound": "doesn't carry sound", "instr": "carries instructions", "press": "Press a key",
            "three": "three bytes", "on": "note on", "which": "which key", "hard": "how hard",
            "range": "zero to one hundred", "c": "Middle C", "off": "sends note off"},
    "B02": {"list": "a list of those", "wait": "a wait before", "roll": "player-piano roll", "tune": "eight-bar tune",
            "bytes": "forty-eight bytes", "cd": "CD-quality", "times": "two thousand times"},
    "B03": {"cable": "original cable", "bits": "bits a second", "byte": "One byte", "ms": "about a millisecond",
            "chord": "four-note chord", "last": "the last one", "three": "three milliseconds"},
    "B04": {"easy": "easy to change", "tempo": "Speeding my tune", "bpm": "sixty beats", "three": "three bytes",
            "swap": "Swapping the", "one": "just one"},
    "B05": {"same": "the same file", "piano": "a soft piano", "pluck": "a bright pluck"},
    "B06": {"rivals": "rival makers", "1981": "nineteen eighty-one", "1983": "January nineteen", "public": "together in public",
            "forty": "forty years later", "usb": "USB"},
    "B07": {"app": "music-making app", "play": "play or draw", "change": "change the instrument"},
    "B08": {"close": "how hard"},
}
write(HERE, "How MIDI Works", "midi-explainer", E, "MIDI_RohanV",
      "Audio explainer: how MIDI works. EXECUTABLE EVIDENCE: midi.py writes an original 8-bar tune in C major as a "
      "Standard MIDI File byte by byte, parses it back with its own parser, times it on the 31.25 kbit/s cable "
      "(10 bits a byte), counts the bytes changed by a tempo and an instrument edit, and renders the same file with "
      "two instruments of its own (B05 plays both). Facts: week-14/_research/facts-midi.md (no person named).",
      ["MIDI", "music technology", "synthesizers", "how it works"], beats, cues)
