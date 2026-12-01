# PROMPTS — claude-hai-walker-review

**Content** comes from a supplied brief: "Walker: what it is, what's broken, how to fix it". It covers the narration of its beats, three observed issues, three proposed fixes, next steps, the OBSERVED / PROPOSED / PENDING rule and "nothing shown as merged".

**Format** is the repo's ai-explainer (`skills/make/ai-explainer/SKILL.md`), claude-hai channel, with the same bookends as claude-hai-llm-trust. The brief's own visual style is not used.

## Spine
1. **B00, cold open:** `ClaudeComposerAsk`, "Hej, Yeshwanth". The review question is answered on screen.
2. **B01, BLUF:** `BrutalistHesitantWriter`. "Walker is a game engine" is corrected to "a publisher".
3. **B02–B12, body:** Claude-palette illustration and evidence beats (`WalkerBoard`, claude skin). Each has a caps eyebrow, a serif headline, a spark line, the HAI bug and a status tag. B04 is the CONTRIBUTING.md quote card.
4. **B13, verdict:** `ClaudeVerdictArtifact` recap page.
5. **B14, handoff:** `ClaudeComposerAsk`, "Your turn.". The prompt is read aloud and discussed.
6. **B15, outro:** `ChannelTitleOutro`. Title restate, @HumanitariansAI, HAI wordmark.

## Kept from the brief
- Narration of its beats 2–9 word for word (TTS spellings in FACTCHECK.md).
- Verbatim excerpts and terminal lines, each labelled with path and line.
- Status tags. No fix is shown as merged.

## Changed, and why
- **The brief's title card becomes the cold open and the BLUF.** The skill requires both.
- **Its beat 4 becomes a quote card plus a method list.** The quote card shows the rule verbatim.
- **Its beat 8 becomes three fix cards,** so each can be read.
- **`rembg_matting.py:87` is added** as evidence for "the code already falls back to the CPU".
- **Branding** is Yeshwanth Balaji and @HumanitariansAI, the channel default for these films.
