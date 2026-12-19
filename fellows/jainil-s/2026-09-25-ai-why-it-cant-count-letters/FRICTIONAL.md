# FRICTIONAL — Why It Can't Count Letters

*Draft written from the build session. Edit into your own voice before relying
on it; the facts are accurate, the framing is a starting point.*

---

## 2026-09-25 — choosing the tangible option over the clever one

**What I tried and expected.** Asked for better topics than the first week,
Claude recommended chain-of-thought faithfulness — whether a model's written
reasoning is actually the cause of its answer. Higher-value, well-sourced, and
more sophisticated.

**What I chose instead, and why.** Tokenization: why a model cannot count the
letters in a word. Claude's own note called it "closer to a fun fact than a
working principle," which I think undersold it. Everyone has watched a model
fail at something trivially easy and concluded it was stupid. A single
mechanism explains the whole family of those failures. That is worth more than
a subtler point people will nod at and forget.

This was the second week running that I picked the concrete option over the
recommended one. Claude noticed the pattern and weighted later proposals
accordingly, which was the right response.

**Where it went better than expected.** Rather than cite a blog for how a word
splits, we ran a real tokenizer locally and used the actual output. Every
figure on screen is reproducible by running `tokenize_evidence.py`, which ships
in this folder. That is stronger than a citation — a reader can check it
instead of trusting it.

It also turned up the detail the video now hinges on. `strawberry` is three
tokens. `" strawberry"` — same word, one leading space — is **one**. I did not
know that before building this, and it is the beat that turns "the model is
dumb" into "the model received something different."

**What resisted.** The token chip for the space-prefixed version renders as
`Ġstrawberry`, because that is genuinely what the tokenizer returns. Accurate
and completely opaque to a viewer. Rather than fake a prettier string and break
the match with the evidence file, the caption now explains that `Ġ` is how this
tokenizer marks a leading space.

**What Claude contributed, and what I accepted or rejected.** Claude proposed
the topic list, built the tokenizer evidence, and wrote a new scene component
for the character-vs-token contrast. I accepted the primary-evidence approach
over citation. I rejected the recommended topic. I accepted the honest `Ġ`
caption over a cosmetically cleaner lie.

**Scope I insisted on.** The reel says on screen that the tokenizer is GPT-2
and that every model has its own vocabulary. The mechanism generalises; the
specific splits do not, and claiming otherwise would be the same category of
error the video is about.

**What is understood now.** The best evidence is evidence the audience can
regenerate. When that is available, use it instead of a citation — a citation
asks for trust, a script does not.

**Still open.** The reel claims tokenization is *sufficient* to explain this
family of failures, not that it is the only cause. I am reasonably confident
that is the right hedge, but I have not tested where it stops being true.
