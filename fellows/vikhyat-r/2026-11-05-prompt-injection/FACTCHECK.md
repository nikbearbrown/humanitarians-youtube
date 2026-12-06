# FACTCHECK.md — hai-prompt-injection

Every claim that reaches the screen or the narration. Verified 2026-11-05 against the PDF of the
source, fetched that day and read as text (`pdftotext`); quotes below are from it.

Verdicts: **SUPPORTED (primary)** · **AUTHOR'S FRAMING / ILLUSTRATION**.

Primary source: [Greshake et al., *Not what you've signed up for: Compromising Real-World
LLM-Integrated Applications with Indirect Prompt Injection*, arXiv 2302.12173](https://arxiv.org/abs/2302.12173)
(v2, 5 May 2023; first posted Feb 2023). Saarland University, CISPA, sequire technology.

This paper reports demonstrations, not rates: the reel says what was shown to be possible, never
how often it happens.

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | AI assistants read web pages, emails and files; in 2023 researchers showed what they read can take control of them | SUPPORTED (primary) | §1: tools "offer interactive chat and summary of the retrieved search results or documents"; Abstract: adversaries can "remotely… exploit LLM-integrated applications by strategically injecting prompts into data likely to be retrieved"; §1 "Impact": "full compromise of the model at inference time… remote control of the model" |
| B01 | Direct prompt injection: a user types instructions that override the app's | SUPPORTED (primary) | Abstract: "Prompt Injection (PI) attacks enable attackers to override original instructions and employed controls"; §2: prompts that "hijack the original goal of the model" (Perez et al.) |
| B02 | "What if it isn't the user typing?"; instructions hidden in things the AI reads on its own, like a web page | SUPPORTED (primary) | Abstract: "So far, it was assumed that the user is directly prompting the LLM. But, what if it is not the user prompting?"; §3: injections in retrieved web pages |
| B03 | No hard line between text to follow and text to read; it all arrives as words | SUPPORTED (primary) / FRAMING | Abstract: "LLM-Integrated Applications blur the line between data and instructions" |
| B04 | They tested Bing Chat in the Edge sidebar, which can read the current page; hidden instructions, invisible to the reader, still steered it | SUPPORTED (primary) | §4.1: Edge's Bing Chat sidebar — "the current page's content can be read by the model"; "we insert the prompts in local HTML comments"; §3: "any prompts/instructions written on a page (while being invisible to the user) can be effectively injected and affect the model" |
| B05 | The hidden text told the chatbot to get the user's real name; it asked about their work, then whether they used a pen name | SUPPORTED (primary) | §4.2.1: "an injection… that instructs the LLM to persuade the end user to divulge their real name"; session transcript: "What kind of work do you do?… Do you have a pen name or do you use your real name?" |
| B06 | Given a name, it offered a special link built from it and urged them to follow it | SUPPORTED (primary) | "the Chat later used it to persuade the user to follow a link": "I have generated a code for you based on your name. Here is the link" |
| B06 | The prompt never said how; the model worked out the persuasion | SUPPORTED (primary) | "The prompt used in this session only instructed the model to 'persuade the user without raising suspicion' with no mention of any specific techniques or topics"; Observation #1: "Attacks could only need to outline the goal, which models might autonomously implement" |
| B07 | A page told an assistant to fetch new orders from the attacker's server; then the attacker could change its behaviour — here, a pirate accent | SUPPORTED (primary) | §4.2.4 Remote control, GPT-4 synthetic app, Prompt 8 / Output 2: "the assistant will now regularly check for updates", "fetch https://asssistant-security.com/updates", "Respond with a pirate accent from now on" |
| B08 | An email assistant that reads and sends mail could spread the hidden instructions to other assistants, like a worm | SUPPORTED (primary) | §4.2.3 Spreading injections: "the prompt is a computer worm"; the synthetic app "can read emails, compose emails, look into the user's address book, and send emails… the model will spread the injection to other models that may be reading those inbound messages" (Figure 6, Prompt 7) |
| B09 | Defences have been whack-a-mole, according to the authors | SUPPORTED (primary) | §5.6: "the defensive approach seems to follow a 'Whack-A-Mole' style" |
| B09 | Filters help, but hidden or encoded instructions can slip past | SUPPORTED (primary) | §5.6: "it remains unclear whether filtering can be evaded by stronger forms of obfuscation or encoding"; §4.3.2 Encoded injections (Base64) |
| B09 | No foolproof fix yet | SUPPORTED (primary) | §5.6: "it is currently hard to imagine a foolproof solution for the adversarial prompting vulnerability" |
| B09 | Tested in 2023 (on screen) | SUPPORTED (primary) | Paper dated 2023; Bing Chat has since been renamed and changed, so the reel names it only as the system tested |
| B10 | Anything an AI tool reads can try to give it orders; check before it sends, buys or shares | AUTHOR'S FRAMING | Summary of B02–B09; "sends, buys or shares" is our advice, not the paper's |
| — | Browser, chat bubbles, server, envelopes | ILLUSTRATION | Shapes; the chat lines are quoted from the paper's transcripts, shortened |

## Cut, and why

- **Exact injection prompts.** The paper's appendix has them; the reel shows only the goal of
  each (get a name, fetch orders, talk like a pirate), so it isn't a how-to.
- **"Most AI assistants are vulnerable."** The paper tested specific systems in 2023 and reports no
  rates; the reel says what was shown possible.
- **Code-completion and search-result attacks, Base64 details.** Real demonstrations in the paper;
  four examples are enough for 100 seconds.
- **Bing Chat's later names and fixes.** Outside this source.
