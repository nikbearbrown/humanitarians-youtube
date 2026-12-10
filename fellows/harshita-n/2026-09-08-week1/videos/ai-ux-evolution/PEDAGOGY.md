# PEDAGOGY — How AI Changed User Experience (claude-liam deep-explainer)

Narration sign-off for `ai-ux-evolution`. Full script below, in beat order,
followed by the register/teaching-arc check. Timings are the PLAN estimate
(`estimated_duration_s` in `beat_sheet.json`) — the measured mp3 is the real
clock once audio is generated; this doc is not re-timed against it yet.

**Status: DRAFT.** FACTCHECK.md's three product-naming blockers are resolved
(Windows 95, Netflix, v0 by Vercel, Claude — see `FACTCHECK.md`);
the 5 vox screenshots themselves still need to be sourced and dropped into
`pantry/` before this reel can render for real.

---

## Full narration script

### OPEN

**B00** · bookend · 17.5s
> Hi, I'm Harshita Nimbal, an AI product designer. This video is about how artificial intelligence actually changed the way we use software — not the hype, the interface itself. Here's the shape of it: for forty years, UX meant one screen, built once, shown to everyone. Then the screen started guessing.

**B01** · bookend · 10s
> Three acts: the era before AI, when every interface was fixed. The era of prediction, when software began guessing what you'd do next. And the era now arriving, when the interface disappears into conversation.

### ACT I — Before the Machine Knew You

**B02** · card · 6s
> Act one. Before prediction, before personalization — decades where the interface was the same for absolutely everyone.

**B03** · vox (run R1, 1/2) · 14s
> Nineteen eighty-four to twenty-ten: the graphical interface matures — icons, windows, menus, skeuomorphic buttons that looked like real switches. Every design decision baked in at ship time, tested once, shipped to millions unchanged.

**B04** · vox (run R1, 2/2) · 14s
> And here's the part worth sitting with: this exact screen, these exact menus, shipped to a teenager and a surgeon alike. The software had no idea who was using it — and it never asked.

**B05** · manim · 14s
> Picture the funnel: every user enters the same front door, sees the same layout, follows the same three clicks to checkout. Personalization existed — but a human had to notice the pattern and hard-code the exception.

**B06** · remotion · 14s
> Design at this scale meant Nielsen's heuristics, style guides, and A/B tests read by hand. Every rule the interface followed, a person had written down first. The system could not learn — it could only be told.

### ACT II — The Machine Starts Guessing

**B07** · card · 6s
> Act two. The moment the interface stopped waiting to be told, and started predicting.

**B08** · manim · 14s
> One app, one codebase — and now a thousand different front doors. A recommendation model watches what you click, and the layout itself starts to fork: your homepage is no longer identical to your neighbor's.

**B09** · remotion · 14s
> Prediction crept in one keystroke at a time — autocomplete, then predictive text, then a search box finishing your sentence before you did. Small, cheap guesses, running underneath every screen you already knew.

**B10** · vox · 14s
> By the twenty-tens, the guess became the whole homepage. Netflix doesn't have one front page — it has hundreds of millions, each one assembled live from what you, specifically, tend to watch.

**B11** · manim · 15s
> Generative interfaces go one step further: the layout itself is no longer pre-built. A model reads the request and assembles the screen — components, copy, even the layout tree — generated new, every time, for this one ask.

**B12** · remotion · 14s
> Compare the two build processes side by side: a designer's fixed component tree, versus a model choosing components from a library on the fly. Same building blocks — but nobody wrote the blueprint in advance.

**B13** · vox · 14s
> Tools built entirely on this idea now exist — v0, from Vercel, is one of them: type a sentence, and a working interface appears, never designed by a human hand at all. What's behind me is its direct output for one prompt.

**B14** · manim · 14s
> And it's a loop, not a snapshot: your clicks retrain the model, the model reshapes the interface, and your next click retrains it again. The designer's job quietly shifts from drawing screens to shaping what the loop is allowed to learn.

### ACT III — The Interface Disappears

**B15** · card · 6s
> Act three. The logical endpoint of a system that can guess and generate — it stops needing a screen at all.

**B16** · remotion · 14s
> Watch the toolbar itself start to vanish. Menus collapse into a single search field, then the search field collapses into a chat box — every button that used to sit on the screen now just a sentence you type.

**B17** · manim · 15s
> One text box, replacing an entire menu tree: instead of navigating to the setting, you describe the outcome you want, and an agent finds — or builds — the path there for you.

**B18** · vox · 14s
> This is what that looks like today — a real screenshot of Claude, not a mockup. The sidebar still holds your history and your files. But the work itself happens in one box: whatever you want, you just type it.

**B19** · ask (exempt) · 9s
> We asked Claude to sketch what comes after the chat box — an interface for an agent that acts, not just answers.

**B20** · manim · 15s
> An agentic interface isn't a chat log — it's a workspace where you watch the agent plan, call tools, and check its own work, one visible step at a time. The interface's job becomes narrating the machine's reasoning, not hiding it.

**B20A** · remotion (falsifiability) · 15.5s
> Here's what would make this whole argument wrong: a domain where a fixed, hand-built interface is still the better choice. And one exists — an airplane cockpit. Every switch is identical, every time, for every pilot, on purpose. Predictability is the feature, not the limitation.

**B21** · remotion · 15.5s
> Push it to its endpoint and the 'interface' stops being a place you visit — it becomes a layer that meets you inside whatever you're already doing. Forty years of UX bends toward disappearing — everywhere flexibility beats certainty as the thing worth optimizing for.

### CLOSE

**B22** · bookend (verdict) · 24s
> Let's recap with Claude. For decades, one interface served everyone, hand-built and hand-tuned. Then prediction let the interface fork per person. Generative models let it assemble itself on request. And now agents are collapsing the whole thing into a conversation that acts on your behalf. The through-line: control keeps moving from the designer's hand to the model's judgment.

**B23** · bookend (your turn) · 30s
> Your turn. Take one interface you use every day and ask Claude: which of its screens are still hand-built for everyone, which ones already predict or personalize for you specifically, and what would it look like as a single conversational agent instead? Ask Claude to sketch all three versions of that one screen — the static one, the predictive one, and the agentic one — and tell you what your product would gain, and lose, at each step.

**B24** · bookend (outro) · 7s
> How AI Changed User Experience. I'm Harshita Nimbal.

---

## Word count / pacing

| Section | Beats | Words | Seconds (est) |
|---|---|---|---|
| Open | B00–B01 | 85 | 27.5 |
| Act I | B02–B06 | 158 | 68 |
| Act II | B07–B14 | 272 | 118 |
| Act III | B15–B21 (incl. B20A) | 275 | 108.5 |
| Close | B22–B24 | 145 | 61 |
| **Total** | **26** | **935** | **359.5 (5:59.5)** |

~2.6 words/second average across the whole script — inside the deep-explainer
band (denser than the parent explainer's ~28-word vox rhythm, lighter than a
lecture; body beats target ~25–45 words at ~7–14s).

## Register / teaching-arc check

- **Register (Teardown)** — held throughout: every mechanism is named, then
  judged ("it never asked," "nobody wrote the blueprint in advance," "the
  interface's job becomes narrating the machine's reasoning, not hiding it").
  No beat merely describes without a judgment attached.
- **FRAMEWORK before EXAMPLES** — Act I establishes the "one screen, no
  memory" framework (B05 funnel, B06 rules wall) before Act II introduces the
  AI-era mechanisms that break it.
- **WORKED EXAMPLE** — the funnel diagram is a running example: fixed in B05,
  explicitly forked in B08 ("the B05 funnel returns... splits"), closing the
  loop.
- **FALSIFIABILITY** — ✅ resolved (2026-09-11). **B20A** now states
  explicitly what would make the episode's thesis wrong — a domain where a
  fixed, hand-built interface is still the better choice — and names the
  counter-case (a cockpit, where identical/predictable controls are the
  safety property, not a limitation). B21's closing line was softened from
  "bends toward disappearing entirely" to "bends toward disappearing —
  everywhere flexibility beats certainty," so the thesis is explicitly
  scoped rather than absolute. The arc is no longer one-directional
  triumphalism.
- **SCAFFOLDED VIEWER TASK** — present: B23 (Your Turn) gives a concrete,
  three-step exercise the viewer can run on their own product.
- **BOOKENDS** — present: B00 cold open (ask answered) → B22 verdict → B23
  your turn → B24 title re-read, per the your-turn skill's closing standard.
- **NO-SOURCE-NO-VERDICT** — ✅ resolved (2026-09-11). All four named
  products (Windows 95, Netflix, v0 by Vercel, Claude) are now
  cited in `FACTCHECK.md` with independent sources; B18's overclaim ("no
  second screen behind it") was rewritten to a scoped, defensible claim. The
  1984–2010 window retains one open, non-blocking caveat (B03, row 2) —
  a rhetorical-bookend call, not a sourcing gap.
- **VOX LAW** — B03/B04/B10/B13/B18 each use a real screenshot as the
  evidence for a claim made in the same beat (not as texture), which is the
  bar VOX LAW sets. Still unverified: whether a rights-cleared real
  screenshot can actually be sourced for each (Tier 2 sourcing risk, flagged
  in `beat_sheet.json`).

**VERDICT: PASS — approved by Harshita Nimbal, 2026-09-11 (human override).**
Script structure, register, pacing, and the teaching arc (including
falsifiability, as of B20A) are signed off.

**Note on scope:** this sign-off covers the *script* — structure, register,
pacing, teaching arc. FACTCHECK.md's three product-naming blockers (B10,
B13, B18) have since been resolved (2026-09-11: Netflix, v0 by Vercel,
Claude) and B18's overclaim rewritten (twice — once for the "no second
  screen" line, again when the sourced screenshot turned out to be desktop,
  not mobile) — see `FACTCHECK.md` for
the updated verdicts. What remains is sourcing the actual screenshots
(pantry fill), not further script or fact-check work.
