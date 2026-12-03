# FRICTIONAL — Strawberry Has Three R's

Append-only. Newest entry at the bottom.

Built 13 October 2026 alongside `hai-lost-middle`; the shared build friction is in that
reel's `FRICTIONAL.md`.

---

## 2026-10-13 — Every token on screen is measured

**Tried / expected.** Explainers about tokens usually show made-up splits. I wanted every
piece and number on screen to be what a real tokenizer produces.

**What I did.** Ran OpenAI's own tokenizers (`tiktoken`) for every example and copied the
output into the scenes. Two things only the measurement showed:

- In the actual question, " strawberry" (with its leading space) is **one** token, ID 101830.
  The model is asked to count letters in something it receives as a single number. That
  became the reel's centre.
- The language gap has mostly closed in the newer tokenizer. The same short question takes
  8 / 28 / 53 tokens in English / Hindi / Telugu with GPT-4's tokenizer, but 8 / 9 / 11 with
  GPT-4o's. I had expected to show only the unfairness; the reel shows both.

**Kept honest.** Tokens aren't the whole story — models can sometimes spell a word and still
miscount — so B06 says the recall "can be shaky", and B10 calls spelling out "a workaround,
not a guarantee".

---

## 2026-10-13 — Names the voice might trip on

After last round ("GPT-4o", "Kyutai"), every clip was re-transcribed with a larger Whisper
model before any scene was built. "R's", "ization", "Telugu", "OpenAI's" and "GPT three point
five" all came back correct; the only differences were digits for spelled-out numbers.

---

## 2026-10-13 — What the gates and my eyes caught

- **Gate A** read the token boxes as text (a box drawn tightly around a word), so the opening
  scene looked static to it. Arrows between the stages — text → tokens → numbers — fixed it,
  and they explain the idea better too.
- **Gate B** caught the two legend entries drawn on top of each other: `aligned_edge=LEFT` on
  a left-to-right arrangement, my mistake.
- **By eye:** GPT-4's and GPT-4o's bars were navy and teal, too close to tell apart. GPT-4's
  are now warm grey. Two 9:16 captions had been shrunk to fit one line and were unreadable;
  they now wrap onto two lines.

---

## 2026-10-14 — The title that didn't fit the portrait opener

**What happened.** The 9:16 clean master was refused by Gate V: two blockers, both in B00,
"content crosses the title-safe right edge". The Composer opener draws its title on one line,
and "Strawberry Has Three R's" is wider than a 2160 px frame allows.

**What I did next.** For the portrait sheet only, the opener's title is the reel's subtitle
phrase, "Tokens, Not Letters". The outro card still carries the full title, on two lines.
Re-rendered B00, rebuilt; the master passed. The pre-check never runs the Remotion opener, so
only the master gate could catch this — next time, frame-check B00 in both ratios first.
