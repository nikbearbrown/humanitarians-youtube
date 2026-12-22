# Frictional log — AI Research Assistant, Stage 5B (streaming, quality, UI)

## 2026-12-18 — answers streamed, graded against a bar, and shown with their sources

- **Drive:** https://drive.google.com/drive/folders/1YkZ9RJ2-kHveAEp8WodoepIv8P62i9Xf
- **Evidence of commit:** [`f5e2404`](https://github.com/RishabhHM/AI-Research-Assistant/commit/f5e240449c2716897751258f74aae286b24d62d5)

**What I was working on.** Finishing Stage 5: deciding whether off-topic questions need a score cut-off,
streaming answers as they are written, testing `/ask` and the stream, judging answer quality against a bar
set before scoring, and a minimal page to ask from.

**What I tried, and what I expected.**
- I expected a clean score gap between questions the papers cover and questions they don't, so a
  threshold could skip the model.
- I expected the first streamed word in about 1 s.
- I expected 3 passages to be as good as 5, and faster.
- I expected the 5-passage setup to clear every bar I had set.

**Where it resisted, and what I did next.**
- **The scores couldn't tell.** Off-topic questions scored below on-topic ones, but AI questions the
  papers don't cover overlapped them (AlphaFold 0.865 against the lowest on-topic 0.864). No threshold:
  only the model can tell a passage doesn't answer the question, and the refusal plus the `uncited` flag
  already cover it.
- **The first word took 3.55 s, not ~1 s:** the model reads the ~2,000-token prompt before writing. Still
  about 2 s ahead of the full answer.
- **Errors can't change the status once streaming has started** (it is already 200), so they go out as
  `error` events, and no `done` follows partial text.
- **3 passages refused two questions it could have answered** and cited the right paper less often, so 5
  stay.
- **Citation support came in at 88% against a 90% bar** — one citation short. The worst miss was a true
  fact cited to the wrong passage, which looks verified. I accepted it and documented it, because the page
  shows every cited passage, and a larger model is first in the next stage.
- **A sentence splitter misread citations after a full stop,** crediting them to the next sentence. Fixed,
  then narrowed when the first fix also moved citations used as a subject.
- **The first answer in the browser took 9.8 s:** a cold start after 30 idle minutes. Warm, 4.5 s.

**What Claude contributed, and what I did with it.**
- **Brainstorming:** I worked out each step's reasoning by brainstorming it with Claude, then wrote the
  code myself.
- **Error handling, tests and checks:** Claude helped with error handling as we had agreed, with the
  tests, and with checking the logic before each commit.
- Accepted:
  - **No threshold,** on the measured overlap.
  - **Passages first, then tokens, then `/ask`'s own response** as the stream's events, instead of sources
    first (what's cited is only known at the end).
  - **One static page served by the API** instead of Gradio.
  - **Untrusted text only as text** in the page, with a test that fails if it ever uses `innerHTML`.
- Rejected:
  - **A 7–8B model this week:** a 5 GB download at the page's expense; first in the next stage.
  - **A second LLM call to check each citation, for now:** only if a larger model doesn't fix the misses.

**What I understand now, and what I still do not.**
- Understood:
  - A score that separates easy cases can still fail on the hard ones; measure the hard group.
  - Set the bar before scoring, or the result decides the bar.
  - A test only counts once I've seen it fail.
  - A wrong citation is worse than no citation, because it looks checked.
- Not understood / not verified:
  - Whether a larger model fixes the wrong-passage citations, or a check pass is needed.
  - How the measures hold up past 24 questions and 38 parsed papers.
