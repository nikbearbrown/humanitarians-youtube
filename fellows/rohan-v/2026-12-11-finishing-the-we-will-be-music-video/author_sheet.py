"""Authors beat_sheet.json and cues.json for the weekly progress video "Finishing the We Will Be Music Video"
(run once; later edits go in the sheet).

Every number is read from the motion-lyrics project files for the final cut (D:/Rohan/Claude/motion-lyrics/projects/
we-will-be-full: project.json, lyrics.txt, work/alignment.json, review/report.json, the two out/ renders; see
evidence/project_facts.json, written by project_facts.py) or stated by Rohan on 2026-12-11 (the team, the review of the
flagged lines, the Kannada and Tamil status). Rohan's choices: teammates credited by role, not by name; lyric text only
on screen (none of the Midjourney imagery from the film)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_kit"))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · WEEKLY PROGRESS"
beats = [
    intro(E, "Finishing the We Will Be Music Video",
          "Hi, I am Row-Haan and this is my weekly progress. Today our team finished the We Will Be music video for "
          "Homes of Hope. My part was the lyrics: every word on screen, on time, with motion-lyrics, the skill I built "
          "for this.",
          "How did the lyrics get onto the We Will Be video?",
          ["line every word up with the singing", "check the lines it flagged", "render wide and vertical"]),
    hf(E, "B01", "THE TEAM",
       "I made the song in Suno: Hindi lines, each answered in English. Three of us made the visuals in Midjourney, and "
       "our video editor cut them into a three-minute film. Then the film came back to me for the words.",
       "team", "Who Made What", 14),
    hf(E, "B02", "THE LYRICS",
       "The song has ninety-nine sung lines: fifty-two in Hindi and forty-seven in English, three hundred and "
       "forty-three words in all. Hindi in its own script, English in Latin letters, and both have to land on the beat.",
       "lyrics", "Ninety-Nine Lines", 13),
    hf(E, "B03", "ALIGNMENT",
       "motion-lyrics pulls the voice out of the music, then lines each word up against the singing. Hindi goes "
       "through a romanized spelling, so one aligner handles both languages. A speech recognizer listens too, as a "
       "second opinion.",
       "align", "Lining Up Every Word", 14),
    hf(E, "B04", "CHECKS",
       "Then the skill marks the lines it isn't sure of. It asked me to check thirty-three and glance at thirty-seven "
       "more. I watched each one against the music, and kept the timing.",
       "checks", "The Lines I Checked", 12),
    hf(E, "B05", "TWO CUTS",
       "From the one edit, it rendered two cuts: wide, nineteen-twenty by ten-eighty, and vertical, ten-eighty by "
       "nineteen-twenty. Both are three minutes, with the golden sparkle style in the lower third.",
       "cuts", "Wide and Vertical", 13),
    hf(E, "B06", "NEXT",
       "I'm also making the song in Kannada and Tamil. Both versions are done, but they don't sound as natural as the "
       "Hindi yet, so native speakers are reviewing the pronunciation and the translations.",
       "next", "Kannada and Tamil", 13),
    apply_card(E, "If you're making a lyric video: time every word, check the lines your tools aren't sure of, and have "
                  "native speakers review every language.",
               "Make Your Own Lyric Video", "Timed, checked, reviewed.",
               ["Time every word to the singing.", "Check the lines the tool flags.", "Native speakers review each language."],
               "Every word on time, in every language."),
    outro(E, "Ninety-nine lines, two languages, one song. I'm Row-Haan, for Humanitarians AI.",
          "Finishing the We Will Be Music Video"),
]
cues = {
    "B00": {"finished": "finished the We Will Be", "part": "My part", "skill": "the skill I built"},
    "B01": {"suno": "in Suno", "hindi": "Hindi lines", "three": "Three of us", "editor": "our video editor",
            "film": "three-minute film", "words": "for the words"},
    "B02": {"lines": "ninety-nine sung lines", "hindi": "fifty-two in Hindi", "english": "forty-seven in English",
            "words": "three hundred and", "script": "its own script", "beat": "on the beat"},
    "B03": {"voice": "pulls the voice out", "lineup": "lines each word up", "roman": "romanized spelling",
            "one": "one aligner", "whisper": "A speech recognizer", "second": "second opinion"},
    "B04": {"marks": "marks the lines", "check": "check thirty-three", "glance": "glance at thirty-seven",
            "watched": "I watched each one", "kept": "kept the timing"},
    "B05": {"one": "From the one edit", "wide": "wide, nineteen-twenty", "vertical": "and vertical",
            "three": "three minutes", "style": "golden sparkle"},
    "B06": {"kannada": "Kannada and Tamil", "done": "Both versions are done", "natural": "as natural as the",
            "native": "native speakers", "translations": "the translations"},
    "B07": {"time": "time every word", "check": "check the lines", "native": "native speakers"},
    "B08": {"close": "one song"},
}
write(HERE, "Finishing the We Will Be Music Video", "we-will-be-progress", E, "WeWillBe_RohanV",
      "Weekly progress (2026-12-11): the We Will Be music video for Homes of Hope, finished today; Rohan's part was the "
      "word-synced lyrics with his motion-lyrics skill. Numbers from the final project's files (evidence/project_facts.json, "
      "written by project_facts.py). Teammates credited by role only (Rohan's choice); lyric text only on screen, none of "
      "the Midjourney imagery. Kannada and Tamil: separate versions, done, in native-speaker review (stated by Rohan).",
      ["weekly progress", "music video", "lyric video", "motion-lyrics", "Homes of Hope"], beats, cues)
