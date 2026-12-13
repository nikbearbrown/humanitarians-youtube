# Frictional log: How Autocorrect Guesses Your Word

_Drafted by Claude on 2026-12-12 from this week's chat and the build log. Tanishaa: read it and correct anything that is not what happened._

## 2026-12-12 — Building "How Autocorrect Guesses Your Word"
- **Working on:** a STEM explainer (week of 2026-11-27) on how a phone fixes "teh" to "the".
- **Tried:** chose autocorrect from four options. Expected it to need something like understanding.
- **Resisted:**
  - The first word list came from the web and already contained "teh", "recieve" and "definately", so the demo corrected nothing until the list was checked against a dictionary.
  - Bella's voice reads a typo as the real word ("recieve" sounds like "receive"), so those lines were rewritten to spell out what's wrong.
  - In the build, strike-through lines cut letters in half for the text checker, and pale highlights were too low-contrast.
- **Contributions:**
  - **Claude:** built and ran the demo, checked the script against Norvig and Google's keyboard paper, wrote the scenes (`AcScenes.tsx`) and ran the build, applying my earlier rules.
  - **Me:** I chose the topic and approved the script. _[Tanishaa: add what you reviewed or changed after watching.]_
- **Understand now:** a simple autocorrect is just "try every one-letter change, keep the real words, pick the most common". It can't catch a typo that is itself a real word. **Still unsure:** _[Tanishaa: what is still unclear to you?]_
