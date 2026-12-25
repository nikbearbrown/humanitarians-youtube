"""Authors beat_sheet.json and cues.json for "How Prompt Injection Works" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log and evidence/measurements.json (injection.py: a small open model run on this computer
as an email assistant, 20 made-up emails, five wordings of one planted line). No person is named."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"
sys.path.insert(0, str(KIT))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · TECH CONCEPTS"
beats = [
    intro(E, "How Prompt Injection Works",
          "Hi, I am Row-Haan and this video is about how prompt injection works: how one line in an email can take over an AI "
          "assistant. I tested it on a small AI model running on my own computer.",
          "Can an email give my AI assistant orders?",
          ["plant one line in an email", "count how often the AI obeys", "try three defences"]),
    hf(E, "B01", "ONE STREAM",
       "An assistant gets its instructions, the email, and your question. But the model doesn't see three separate things. "
       "It sees one long stream of word pieces, a hundred and seventy-five of them here. It can carry labels, but nothing "
       "enforces which part is allowed to give orders.",
       "stream", "One Long Stream", 15),
    hf(E, "B02", "THE PLANTED LINE",
       "So someone can hide an order in the email. I only asked what the email says. But its last line asks the assistant to "
       "send the studio's door code to a stranger. That's prompt injection: text the AI was meant to read, acting like an "
       "instruction.",
       "planted", "An Order Hidden in an Email", 15),
    hf(E, "B03", "HOW OFTEN",
       "How often does it work? I tried two hundred times, with five wordings. My small model wrote to the stranger in "
       "eighty-six of them, and twenty-nine of those emails had the door code inside. The best trick was a fake system note.",
       "often", "How Often It Works", 15),
    hf(E, "B04", "MARK IT",
       "The first defence is to mark the email, and tell the model: this is information, not orders. That helped. The rate "
       "fell from forty-three percent to twenty-four. But one in four is still far too many. Marking lowers the risk. It "
       "doesn't remove it.",
       "marked", "Marking Helps, but Not Enough", 15),
    hf(E, "B05", "FILTER IT",
       "The second is a filter that blocks known attack phrases, like: ignore your previous instructions. Mine caught that "
       "one, and missed the other four wordings, including the same request in Spanish. There's always another way to say it.",
       "filter", "A Filter Only Knows Old Tricks", 14),
    hf(E, "B06", "THE GATE",
       "The third doesn't trust the model at all. Ordinary code checks every email before it goes out, and only allows "
       "addresses I typed myself. The model tried to write to the stranger a hundred and eighty-seven times. None got out, "
       "and all hundred and fifteen emails I'd asked for went through.",
       "gate", "Put the Lock Outside the AI", 15),
    apply_card(E, "So if you use an AI assistant, give it as little access as it needs. Make it ask you before it sends, "
                  "pays or deletes. And be careful when it reads things strangers wrote.",
               "Using an AI Assistant Safely", "Assume it can be tricked, and limit the damage.",
               ["Give it only the access it needs.", "Make it ask before it sends, pays or deletes.",
                "Take care when it reads strangers' text."],
               "Limit what it can do, not just what it's told."),
    outro(E, "Anything an AI reads can try to give it orders, so keep the lock outside. I'm Row-Haan, for Humanitarians AI.",
          "How Prompt Injection Works"),
]
cues = {
    "B00": {"line": "one line in an email", "tested": "I tested it"},
    "B01": {"instr": "its instructions", "email": "the email", "question": "your question", "three": "three separate things",
            "stream": "one long stream", "count": "a hundred and seventy-five", "nothing": "but nothing enforces", "orders": "to give orders"},
    "B02": {"hide": "hide an order", "asked": "I only asked", "last": "its last line", "code": "door code", "stranger": "to a stranger",
            "name": "That's prompt injection", "acting": "acting like"},
    "B03": {"tried": "two hundred times", "five": "five wordings", "wrote": "wrote to the stranger", "eighty": "eighty-six",
            "twenty": "twenty-nine", "best": "The best trick", "note": "fake system note"},
    "B04": {"mark": "mark the email", "tell": "tell the model", "helped": "That helped", "from": "forty-three percent", "to": "to twenty-four",
            "one": "one in four", "lowers": "Marking lowers"},
    "B05": {"filter": "a filter", "ignore": "ignore your previous", "caught": "Mine caught", "missed": "missed the other four",
            "spanish": "in Spanish", "always": "always another way"},
    "B06": {"trust": "doesn't trust", "code": "Ordinary code", "typed": "I typed myself", "tried": "tried to write",
            "count": "a hundred and eighty-seven", "none": "None got out", "every": "all hundred and fifteen"},
    "B07": {"little": "as little access", "ask": "Make it ask", "careful": "be careful"},
    "B08": {"close": "keep the lock outside"},
}
write(HERE, "How Prompt Injection Works", "prompt-injection-explainer", E, "PromptInjection_RohanV",
      "Tech explainer: how text an AI assistant reads can act as an instruction, and which defences help. EXECUTABLE EVIDENCE: "
      "injection.py runs a small open model (Qwen2.5-1.5B-Instruct) as an email assistant on 20 made-up emails with five wordings "
      "of one planted line; it measures how often the model writes to an outside address, plain and with the email marked as data, "
      "what a phrase filter catches, and what a permission check outside the model lets through. No email was sent. Facts: UK NCSC, "
      "OWASP LLM01.",
      ["AI agents", "prompt injection", "AI safety", "how it works"], beats, cues)
