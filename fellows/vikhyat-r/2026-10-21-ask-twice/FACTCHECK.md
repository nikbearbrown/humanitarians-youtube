# FACTCHECK.md — hai-ask-twice

Every claim that reaches the screen or the narration. Verified 2026-10-21.

Verdicts: **SUPPORTED (primary)** · **ARITHMETIC** — computed from the example scores below,
reproducible with the snippet · **AUTHOR'S FRAMING / ILLUSTRATION**.

The word chances in B02, B07, B08 and B09 are an **example**, said aloud as one ("in this
example") and labelled on screen. They come from these made-up scores, put through the
standard softmax with temperature:

```python
import math
words  = ["blue", "clear", "gray", "dark", "falling"]
scores = [3.0, 1.6, 1.2, 0.6, 0.0]          # example scores, not a real model's
def chances(T):
    e = [math.exp(s / T) for s in scores]
    return [100 * x / sum(e) for x in e]
# T=1: 64 16 11 6 3   T=0.3: 99 1 0 0 0   T=2: 41 20 17 12 9 (rounded)
```

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | The same question can get two different answers; it isn't a glitch | SUPPORTED (inference) | Follows from sampling (B01–B03) |
| B01 | A model writes one word at a time; it scores every word it knows and turns the scores into chances | SUPPORTED (primary) | Autoregressive generation with a softmax over the vocabulary; softmax as in [Hinton, Vinyals & Dean, 2015 (arXiv 1503.02531)](https://arxiv.org/abs/1503.02531), Eq. 1. "Word" stands in for "token" (explained in `hai-strawberry-tokens`) |
| B02 | "The sky is": blue 64%, clear 16%, gray 11%, the rest less | ARITHMETIC (example) | Softmax of the example scores at T = 1 |
| B03 | It picks at random, weighted by the chances; usually blue, sometimes clear | SUPPORTED (primary) | Sampling from the distribution; follows from B02's numbers |
| B04 | One different early word changes what follows | AUTHOR'S FRAMING | Each word is chosen given the words before it |
| B05 | A 2019 study: always going for the most likely words makes text bland and strangely repetitive | SUPPORTED (primary) | [Holtzman et al., *The Curious Case of Neural Text Degeneration*, arXiv 1904.09751 (2019; ICLR 2020)](https://arxiv.org/abs/1904.09751): using likelihood as a decoding objective "leads to text that is bland and strangely repetitive" |
| B05 | The looping phrase on screen | ILLUSTRATION | Not output from the study |
| B06 | Temperature divides every score before they become chances | SUPPORTED (primary) | Hinton et al. 2015, Eq. 1: qᵢ = exp(zᵢ/T) / Σⱼ exp(zⱼ/T) |
| B07 | At 0.3, blue takes 99%; answers become steady | ARITHMETIC (example) | Softmax at T = 0.3 |
| B08 | At 2, the chances spread out; blue drops to 41% | ARITHMETIC (example) | Softmax at T = 2; Hinton et al.: "a higher value for T produces a softer probability distribution" |
| B09 | Another common setting keeps the most likely words covering, say, 90% of the chance, and picks among those | SUPPORTED (primary) | Nucleus sampling, Holtzman et al. 2019: sample "from the dynamic nucleus of the probability distribution", truncating "the less reliable tail" |
| B09 | Here that's blue, clear and gray | ARITHMETIC (example) | 64.4 + 15.9 + 10.6 = 90.9% ≥ 90% |
| B10 | For facts a low temperature gives steadier answers; for ideas a higher one gives more variety | SUPPORTED (inference) | B07 / B08 |

## Cut, and why

- **"Temperature 0 is fully deterministic."** Not reliably true in practice (hardware and
  batching effects), and not needed.
- **Real probabilities from a real model.** That would mean downloading a model; the example
  scores make the mechanism exact and are labelled as an example.
