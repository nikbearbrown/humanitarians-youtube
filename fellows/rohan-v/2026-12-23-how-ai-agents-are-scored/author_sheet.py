"""Authors beat_sheet.json and cues.json for "How AI Agents Are Scored" (run once; later edits go in the sheet).

Numbers spoken are from evidence/run.log and evidence/measurements.json (evals.py: a small open model run on this computer as a
booking agent, ten jobs, forty tries each, every run scored three ways). No person is named."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE.parent / "_kit"
sys.path.insert(0, str(KIT))
from author import apply_card, hf, intro, outro, write  # noqa: E402

E = "HUMANITARIANS AI · TECH CONCEPTS"
beats = [
    intro(E, "How AI Agents Are Scored",
          "Hi, I am Row-Haan and this video is about how AI agents are scored: how you tell if an agent really did its job. "
          "I ran a small one four hundred times to find out.",
          "How do I know my AI agent did the job?",
          ["check the steps it took", "ask it if it's done", "check what it left behind"]),
    hf(E, "B01", "THE JOB",
       "My agent looks after bookings for a made-up music studio. It can move a lesson, cancel one, or book a new one. I gave "
       "it ten different jobs, and forty tries at each. How many did it get right? That depends on how you score it.",
       "job", "Ten Jobs, Forty Tries Each", 15),
    hf(E, "B02", "BY ITS STEPS",
       "One way is to write down the right steps, and check that it followed them. But there's often more than one way to do "
       "a job. For this one, the agent found eighteen different routes that worked. Matching exact steps failed a hundred "
       "and twenty-one runs that got it right.",
       "steps", "Many Routes Can Be Right", 16),
    hf(E, "B03", "BY ITS WORD",
       "Another way is to believe the agent when it says it's done. It told me that in two hundred and eighty-nine runs. But "
       "in ninety-nine of those, about one in three, the bookings were wrong.",
       "word", "It Says It's Done", 12),
    hf(E, "B04", "BY THE RESULT",
       "So look at what it left behind. In this run I asked it to cancel the choir. It said the bookings were updated. Now "
       "take the bookings I wanted, and compare the two. The choir is still there. Scored this way, it got two hundred and "
       "six runs right, about half.",
       "result", "Check What It Left Behind", 16),
    hf(E, "B05", "RUN IT AGAIN",
       "The same agent can pass once and fail the next time. Give it ten tries at a job, and on average there's a "
       "seventy-eight percent chance that at least one works. The chance that all ten work is only eighteen percent.",
       "again", "Once Is Not Every Time", 14),
    hf(E, "B06", "ENOUGH RUNS",
       "And a short test can fool you. With only ten runs, this same agent could score anywhere from thirty to seventy "
       "percent. With four hundred, it stays between forty-eight and fifty-five. So run enough before you say one agent is "
       "better than another.",
       "enough", "A Short Test Can Fool You", 15),
    apply_card(E, "So when you try out an agent, check the result yourself, not just its message. Accept any safe route that "
                  "works. And run the same job many times before you trust it.",
               "Testing an AI Agent", "Check what it did, and check it many times.",
               ["Check the result, not its message.", "Accept any safe route that works.", "Run the same job many times."],
               "Judge the result, then run it again."),
    outro(E, "Don't score the route or the promise. Score the result, more than once. I'm Row-Haan, for Humanitarians AI.",
          "How AI Agents Are Scored"),
]
cues = {
    "B00": {"tell": "how you tell", "ran": "I ran a small one"},
    "B01": {"studio": "made-up music studio", "move": "move a lesson", "cancel": "cancel one", "book": "book a new one", "ten": "ten different jobs",
            "forty": "forty tries", "depends": "That depends"},
    "B02": {"write": "write down the right", "more": "more than one way", "routes": "eighteen different", "exact": "Matching exact", "failed": "failed a hundred"},
    "B03": {"believe": "believe the agent", "said": "It told me", "count": "two hundred and eighty-nine", "wrong": "ninety-nine", "third": "one in three"},
    "B04": {"final": "what it left behind", "asked": "I asked it to cancel", "told": "It said the bookings", "wanted": "the bookings I wanted", "compare": "compare the two",
            "still": "still there", "score": "two hundred and six", "half": "about half"},
    "B05": {"same": "pass once", "once": "seventy-eight percent", "every": "that all ten work", "pct": "eighteen percent"},
    "B06": {"fool": "can fool you", "ten": "only ten runs", "range": "thirty to seventy", "big": "With four hundred", "stays": "forty-eight", "enough": "run enough"},
    "B07": {"result": "check the result", "route": "any safe route", "many": "many times"},
    "B08": {"close": "Score the result"},
}
write(HERE, "How AI Agents Are Scored", "agent-scoring-explainer", E, "AgentScoring_RohanV",
      "Tech explainer: how to tell whether an AI agent did its job. EXECUTABLE EVIDENCE: evals.py runs a small open model "
      "(Qwen2.5-1.5B-Instruct) as a booking agent on ten made-up jobs, forty tries each, and scores every run by its exact steps, by "
      "what the agent says, and by the final bookings; it also measures how repeatable a pass is and how far short tests scatter. "
      "Facts: Anthropic's guide to agent evals, the tau-bench paper.",
      ["AI agents", "evals", "testing", "how it works"], beats, cues)
