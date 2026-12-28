# PROMPTS — runway-risk-scorer-week-5

Beat-prefixed prompts for open slots.

**No open slots.** All 9 beats are filled by reel-local Remotion
compositions rendered via `runtime/scripts/remotion_scenes.py`; none require a
generated still, an AI video beat, or a pantry asset. Nothing was sourced from
Higgsfield or Smithsonian. Recorded below is the pattern + prop contract each
beat was rendered from, so a re-render is reproducible.

## B00 — ClaudeComposerAsk (cold open)

```json
{
  "topic": "RUNWAY-RISK SCORER · WEEK 5 · ATTESTATION & PR",
  "segment": "The Honest Handoff",
  "greeting": "Hello Amruta",
  "command": "# write down what you tested — AND what you didn't",
  "runningText": "the honest handoff: deliver, and admit the limits",
  "output": [
    "Week 5: write it up honestly, then deliver",
    "Attestation: Tested / Did-not-test / Broke-and-fixed",
    "Then: open a pull request to hand it off",
    "The teach: admitting limits is what earns trust"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ Hello Amruta. For five weeks I built a runway-risk scorer, tested it, caught a real bug, and got it running. This week I did the least glamorous and most honest thing in the whole project: I wrote down exactly what I did NOT test. Because the fastest way to lose trust in a tool is to oversell it. This is week five — the honest handoff.

## B01 — ClaudeComposerAsk (problem)

```json
{
  "topic": "THE PROBLEM · HANDOFFS THAT ONLY LIST WINS",
  "segment": "Why 'it works' isn't enough",
  "greeting": "The trap",
  "command": "# README: 'everything works great!' (the limits: unmentioned)",
  "runningText": "the receiver assumes more than is true — and gets burned",
  "output": [
    "Most handoffs list only what works",
    "The gaps go unmentioned",
    "The receiver assumes too much",
    "A wins-only handoff is a sales pitch, not the truth"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ Here's the problem with how most projects get handed off. People write down everything that works, in glowing detail, and quietly skip everything that doesn't. So the person receiving it assumes it does more than it does — and gets burned later by a limit nobody mentioned. A handoff that only lists successes isn't honest. It's a sales pitch.

## B02 — ClaudeComposerAsk (ask)

```json
{
  "topic": "THE ASK · THREE HONEST SECTIONS",
  "segment": "An attestation, not a highlight reel",
  "greeting": "The ask",
  "command": "# ATTESTATION.md — Tested / Did-not-test / Broke-and-fixed",
  "runningText": "how far has this ACTUALLY been proven?",
  "output": [
    "Tested: what I actually verified",
    "Did NOT test: what I skipped, and why",
    "Broke & fixed: the failures I hit",
    "An honest account — not a highlight reel"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ So the ask this week was to write an attestation — a record with three honest sections. What I Tested: the things I actually verified. What I Did NOT test: the things I deliberately skipped, and why. What Broke and got Fixed: the failures I hit along the way. Not a highlight reel. An honest account of exactly how far the tool has been proven.

## B03 — ClaudeCodeBeat (code)

```json
{
  "title": "ATTESTATION.md — Tested (verified to work)",
  "code": "## Tested\n- end-to-end sample run: 4 companies, clean exit\n- all 7 metrics compute, each citing its source (P3)\n- unvalidated signals dropped, not scored (P2)\n- halts at the human gate — never a verdict (P1)\n- break tests: 7/7 pass (fails safely on bad input)\n- freshness audit runs: flags 5 stale, 0 hard problems\n\n# if it's here, I ran it and watched it work."
}
```
_narration (am_onyx):_ Here's the Tested section. Every claim is specific and checkable: the pipeline runs end to end on the sample set; all seven metrics compute with their sources cited; unvalidated signals get dropped; the tool halts at the human gate; and the break tests pass seven out of seven. If it's listed here, I ran it and watched it work.

## B04 — ClaudeCodeBeat (output)

```json
{
  "title": "ATTESTATION.md — Did NOT test (the honest part)",
  "code": "## Did NOT test\n- live / real company data — sample only\n- whether the metrics truly predict runway (it's a\n  first-pass filter, not a validated model)\n- independent review — cleared solo, as acting reviewer\n- behavior at scale\n\n# this section is the point. it tells the reader\n# exactly what NOT to assume."
}
```
_narration (am_onyx):_ And here's the part almost nobody writes — the Did NOT test section. I have not run this on real companies, only sample data. I did not prove the metrics actually predict runway in the real world. And no second person independently reviewed it — I cleared my own gate, solo. Writing these down isn't weakness. It's the exact opposite: it tells the reader precisely what NOT to trust.

## B05 — ClaudeCodeBeat (change)

```json
{
  "title": "ATTESTATION.md — Broke and fixed (a real one)",
  "code": "## Broke & fixed\n- malformed-date CRASH, found by the break tests.\n  fix: safe_date() returns None on bad input instead\n  of throwing; all date handling routed through it.\n  the test now passes; the pipeline fails safely.\n\n# a real bug, caught and fixed — not a highlight reel."
}
```
_narration (am_onyx):_ And the Broke-and-fixed section has a real entry, not a made-up one. Early on, a malformed date crashed the scorer. My own break tests caught it. I fixed it with a safe date parser that skips bad input instead of throwing. Writing that down does two things: it proves the testing was real, and it shows I fix what I find instead of hiding it.

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "The Honest Handoff",
  "artifactHeading": "Admitting the limits is what earns the trust",
  "artifactLines": [
    "An attestation states what was tested, skipped, and fixed — honestly.",
    "The 'did not test' section is the point, not an afterthought.",
    "A real caught-and-fixed bug proves the rigor was real.",
    "Delivered via pull request — documented, honest, done."
  ]
}
```
_narration (am_onyx):_ So what does week five teach? That a project isn't done when the code works — it's done when you've told the truth about how far it's been proven. The strongest thing on an honest handoff isn't the list of wins. It's the list of limits. That's what lets the next person trust everything else you wrote.

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Write down what you didn't check",
  "greeting": "Your turn.",
  "command": "# on your next handoff: add a 'did not test' line",
  "runningText": "the uncomfortable sentence is the most useful one",
  "output": [
    "1. Finish something, then before you hand it off",
    "2. List what works — then what you did NOT check",
    "3. It feels like admitting weakness. It isn't.",
    "4. It's the truth a glowing README never gives"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ Your turn. Next time you finish something and hand it off, don't just list what works. Write one sentence about what you did NOT check. It feels uncomfortable — like you're admitting a weakness. You're not. You're giving the next person the one thing a glowing README never does: the truth about where the edges are.

## BOUT — ClaudeTitleOutro (outro)

```json
{
  "title": "The Honest Handoff",
  "handle": "@HumanitariansAI",
  "subline": "Weekly progress — runway-risk scorer, week 5: attestation & delivery."
}
```
_narration (am_onyx):_ The honest handoff — tell the truth about the limits, and the rest becomes trustworthy. That's the runway-risk scorer, delivered. Hello Amruta, signing off.
