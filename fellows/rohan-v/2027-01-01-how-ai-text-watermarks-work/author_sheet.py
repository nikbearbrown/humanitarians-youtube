"""Authors beat_sheet.json and cues.json for "How AI Text Watermarks Work" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log and evidence/measurements.json (watermark.py: the published green-list watermark added to
a small open model run on this computer, 100 marked and 100 ordinary short stories). No person is named."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"
sys.path.insert(0, str(KIT))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · TECH CONCEPTS"
beats = [
    intro(E, "How AI Text Watermarks Work",
          "Hi, I am Row-Haan and this video is about how AI text watermarks work: how an AI can hide a mark in ordinary sentences, "
          "and how much editing it takes to lose it. I tested it with a small AI model on my own computer.",
          "Can AI text carry a hidden mark?",
          ["mark a hundred short stories", "check who can spot the mark", "edit them until it's gone"]),
    hf(E, "B01", "THE NEXT WORD",
       "An AI writes one small piece at a time, often a whole word. Each time, it has several good choices. In this story, the "
       "most likely word was sharing. Bringing was next, then enjoying and having. Any of them would read fine, and that's the "
       "gap a watermark can use.",
       "choices", "Several Words Would Do", 16),
    hf(E, "B02", "THE LEAN",
       "So the AI gets a secret key. The key marks every possible word green or red, about half of each, and it changes after "
       "every word. Then the AI leans gently toward green. Here, sharing went up from forty-seven percent to sixty-six, and "
       "bringing fell to three.",
       "lean", "A Gentle Lean Toward Green", 16),
    hf(E, "B03", "COUNTING",
       "To check a text, someone with the key counts the greens. By luck, you'd get about half. My marked stories had about three "
       "quarters. The checker found the mark in ninety-nine out of a hundred, and in none of the ordinary ones. An old novel "
       "passed as unmarked too.",
       "greens", "The Checker Counts Greens", 16),
    hf(E, "B04", "ENOUGH TEXT",
       "But it needs enough text. From the first twenty-five pieces, it found nothing. From a hundred, it found seven in ten. At "
       "a hundred and ninety, nearly all. And when there's only one right answer, like counting to seventy, there's nothing to "
       "choose, so there's no mark.",
       "length", "It Needs Enough Text", 16),
    hf(E, "B05", "SWAPPING WORDS",
       "Now for the editing. I swapped one word in ten for a random one, and the checker still caught ninety-two out of a hundred. "
       "At three in ten, it caught twenty-eight. With half the words swapped, only two. But by then, the stories made no sense.",
       "swap", "Swapping Words One by One", 15),
    hf(E, "B06", "REWRITING",
       "Rewriting keeps the sense. I asked the AI to reword each story, without the mark, and seventy-one were still caught. "
       "Through French and back, twenty-one. Retold from short notes, only two. So the mark fades as the words really change. "
       "Google marks text from its Gemini app in a different way, and rewriting weakens that too.",
       "rewrite", "Rewriting Wears It Away", 20),
    apply_card(E, "So if a checker finds the mark, that's good evidence. If it finds nothing, that proves nothing: the text may be "
                  "short, rewritten, or from an AI that doesn't add one. Never accuse someone because of one test.",
               "Reading a Result", "A mark says something. No mark says nothing.",
               ["Mark found: good evidence that AI wrote it.", "No mark found: that proves nothing.",
                "Never accuse someone because of one test."],
               "No mark doesn't mean no AI."),
    outro(E, "The mark isn't in the words. It's in the choices. I'm Row-Haan, for Humanitarians AI.",
          "How AI Text Watermarks Work"),
]
cues = {
    "B00": {"hide": "hide a mark", "tested": "I tested it"},
    "B01": {"choices": "several good choices", "likely": "was sharing", "second": "Bringing was next", "third": "then enjoying", "gap": "gap a watermark"},
    "B02": {"key": "a secret key", "colours": "green or red", "leans": "leans gently", "up": "sharing went up", "fell": "bringing fell"},
    "B03": {"counts": "counts the greens", "half": "about half", "mine": "My marked stories", "caught": "ninety-nine", "none": "none of the ordinary",
            "novel": "An old novel"},
    "B04": {"enough": "enough text", "first": "first twenty-five", "hundred": "From a hundred", "longer": "a hundred and ninety",
            "counting": "only one right answer", "caught": "there's no mark"},
    "B05": {"ten": "one word in ten", "ninety": "ninety-two", "thirty": "three in ten", "twenty": "twenty-eight", "half": "half the words", "two": "only two",
            "sense": "made no sense"},
    "B06": {"reword": "reword each story", "reworded": "seventy-one", "french": "Through French", "back": "twenty-one", "notes": "Retold from",
            "result": "only two", "fades": "the mark fades", "google": "Google marks"},
    "B07": {"found": "finds the mark", "nothing": "proves nothing", "never": "Never accuse"},
    "B08": {"choices": "in the choices"},
}
write(HERE, "How AI Text Watermarks Work", "ai-watermark-explainer", E, "AITextWatermarks_RohanV",
      "Tech explainer: how a statistical watermark hides in an AI's word choices, and how much editing removes it. EXECUTABLE "
      "EVIDENCE: watermark.py adds the published green-list watermark (arXiv 2301.10226) to a small open model (Qwen2.5-1.5B-Instruct), "
      "writes 100 marked and 100 ordinary short stories, and checks them whole, shortened, with words swapped and rewritten three ways. "
      "Google's SynthID text watermark uses a different method and was not tested. Facts: the paper, Nature (SynthID-Text), OpenAI.",
      ["AI watermark", "AI detection", "language models", "how it works"], beats, cues)
