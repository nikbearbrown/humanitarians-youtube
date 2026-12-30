"""Authors beat_sheet.json and cues.json for "How ZIP Files Work" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log and evidence/measurements.json (zipfiles.py: a ZIP maker written from RFC 1951, run on
files made for this film and my own past READMEs). No person is named."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"
sys.path.insert(0, str(KIT))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · TECH CONCEPTS"
beats = [
    intro(E, "How ZIP Files Work",
          "Hi, I am Row-Haan and this video is about how ZIP files work: how a file gets smaller without losing "
          "anything. I wrote my own small ZIP maker to see inside one.",
          "How does a ZIP get smaller without losing anything?",
          ["find what repeats", "shorten the common letters", "unzip and compare every byte"]),
    hf(E, "B01", "REPEATS",
       "Files are full of repeats. I wrote a song for this test: twelve hundred characters, and the chorus comes "
       "round three times, word for word. Saved as plain text, every letter takes up the same space, even the ones "
       "you've already read.",
       "repeats", "Files Repeat Themselves", 14),
    hf(E, "B02", "COPY",
       "So the first step looks back. When the chorus comes round again, ZIP doesn't write it out. It leaves a short "
       "note: go back four hundred and thirty-four characters, and copy two hundred and thirty-five. That note takes "
       "three bytes.",
       "copy", "Go Back and Copy", 14),
    hf(E, "B03", "SHORT CODES",
       "The second step is shorter codes. Plain text spends eight bits on every letter. ZIP gives common letters "
       "short codes, and rare ones longer codes. In my song, a small E takes only four bits, and a capital J takes nine.",
       "codes", "Short Codes for Common Letters", 14),
    hf(E, "B04", "NOTHING LOST",
       "Together, my song went from twelve hundred and twenty-eight bytes to five hundred and thirty-seven: less than "
       "half. Unzipping just follows the codes and the notes. I opened it with three other programs, and every byte "
       "came back the same.",
       "lossless", "Nothing Is Lost", 14),
    hf(E, "B05", "WHAT SHRINKS",
       "How much you save depends on the file. A plain table of practice times shrank by eighty-seven percent. My "
       "notes, by seventy-seven. Raw sound, only eight. And an MP3 or a JPEG, about one percent, because they've "
       "already been squeezed.",
       "types", "It Depends on the File", 15),
    hf(E, "B06", "THE LIMIT",
       "And some files can't shrink at all. I zipped pure random data, and it came out slightly bigger. No lossless "
       "method can shrink everything: there are eight files that are three bits long, but only seven shorter ones. "
       "Somebody has to share.",
       "limit", "Why It Can't Always Work", 15),
    apply_card(E, "So zip your text files, tables and logs. Don't bother zipping music, photos or video to save space. "
                  "But do zip a folder when you want to send it as one file.",
               "When to Zip", "Good for text, pointless for MP3s.",
               ["Zip text files, tables and logs.", "Skip music, photos and video.", "Zip a folder to send it as one file."],
               "Zip what repeats."),
    outro(E, "Copy the repeats, shorten the codes, lose nothing. I'm Row-Haan, for Humanitarians AI.",
          "How ZIP Files Work"),
]
cues = {
    "B00": {"smaller": "gets smaller", "wrote": "I wrote my own"},
    "B01": {"song": "I wrote a song", "chars": "twelve hundred characters", "chorus": "the chorus comes", "three": "three times",
            "plain": "Saved as plain text", "same": "the same space", "read": "already read"},
    "B02": {"back": "looks back", "again": "comes round again", "note": "a short note", "go": "go back four hundred",
            "copy": "copy two hundred", "bytes": "three bytes"},
    "B03": {"codes": "shorter codes", "eight": "eight bits", "common": "common letters", "rare": "rare ones", "e": "a small E",
            "j": "a capital J"},
    "B04": {"from": "twelve hundred and twenty-eight", "to": "five hundred and thirty-seven", "half": "less than half",
            "unzip": "Unzipping just", "three": "three other programs", "same": "came back the same"},
    "B05": {"table": "A plain table", "p87": "eighty-seven percent", "notes": "My notes", "sound": "Raw sound", "mp3": "an MP3",
            "one": "about one percent", "squeezed": "already been squeezed"},
    "B06": {"random": "pure random data", "bigger": "slightly bigger", "every": "No lossless method", "eight": "eight files",
            "seven": "only seven shorter", "share": "has to share"},
    "B07": {"zip": "zip your text files", "skip": "Don't bother", "folder": "do zip a folder"},
    "B08": {"close": "lose nothing"},
}
write(HERE, "How ZIP Files Work", "zip-files-explainer", E, "ZIPFiles_RohanV",
      "Tech explainer: how lossless compression works. EXECUTABLE EVIDENCE: zipfiles.py is a DEFLATE/ZIP encoder written from "
      "RFC 1951 (LZ77 copies, dynamic Huffman codes, stored blocks). It zips a song written for the test, my past READMEs, a "
      "made-up table, a synthesised tune as WAV and MP3, a computer-made JPEG and random bytes; Python's zipfile, unzip and "
      "Windows tar extract each one byte for byte. Facts: RFC 1951.",
      ["ZIP", "compression", "lossless", "how it works"], beats, cues)
