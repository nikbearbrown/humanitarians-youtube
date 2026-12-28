# Week 37 topic video: ANGLE (2026-12-24)

**Topic:** `claude-for-computer-science/subagent-summary-protocol`. **Angle chosen by Tanmay:** "Short for What?"

**Claim:** a fixed-size summary is written before the next question is known, so what it should keep depends on a question its writer may not have. Pass the question down when you have it; when you do not, keep a map of where things are so sources can be reopened.

**Teachable move:** before delegating, ask "can the helper know my question?" Yes: say it. Maybe more than one: also ask for a map.

**Not new, and said so in the film:** Anthropic's context-engineering post already warns that importance may appear only later; relevance relative to a second variable is the information bottleneck idea (1999). Ours is a small counted model showing the size of the effect and the trade between tailoring and follow-ups.

**Shape:** a sealed note. Write the four lines, seal them, then the question arrives. Each section changes one thing about the note: blind, predictable questions, question passed down, the follow-up, the map.

**Case (invented):** choosing a hall for a school science fair. Five documents, four facts each, a four-line note.

**Scope:** claims are about the model. No claim about how often any real agent or summary fails. No critique of the library reels.

**Own earlier topic films (Weeks 20 to 36):** titles and a keyword search show no film on summaries or delegation. Shape differs from "Counted Twice" (a correction that grows).
