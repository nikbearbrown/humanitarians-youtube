# Friction log — Sprint 15 STEM topic

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Topic:** KV-cache-aware routing — which server already has what you need?
**Commit:** [`fb391af`](https://github.com/nikbearbrown/mycroft/commit/fb391af123cb78f6cfff2c7526e4849bceffcb95)
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)

---

## 1. A topic with a verified mechanism and no verified numbers

The Dynamo documentation is a good primary source — the scoring formula, the radix-tree-per-worker structure, the time-to-first-token versus inter-token-latency trade, and the hotspot caveat are all stated on the page. None of it is reconstructed.

What the page does not contain is a single throughput or latency figure. It tells the reader to benchmark on their own workload.

**The temptation.** Every other topic in this series closes on a measured result, and the obvious move was to borrow one — Mooncake's production figure was sitting right there in the companion topic's sources, and nobody would have questioned it.

**Why that would have been wrong.** Mooncake's 75% is a figure for a disaggregated architecture in one company's production traffic. It is not a figure for cache-aware routing in isolation, and attaching it here would have invented a measurement of this technique by borrowing a measurement of a different one.

**What the topic does instead.** It claims convergence — four independently built routers arrived at hashing plus locality scoring — and says explicitly that the vendor's own documentation declines to give a number. That is a weaker close. It is also the only honest one.

## 2. The 2,000-token example is illustrative, and had to be labelled as such

The round-robin walkthrough uses a 2,000-token cached prefix and a worker holding none of it. Those numbers are not measured anywhere; they are a worked example chosen because the arithmetic is obvious.

Logged because an illustrative figure sitting next to verified ones is exactly how an invented number gets quoted later as a result. On screen it is framed as a scenario rather than a reading, and the report keeps it in a section with no results table.

## 3. Mooncake and vLLM/SGLang are named, not measured

All three appear in the systems table as real, documented implementations solving the same problem. No benchmark figure is claimed for any of them, and the Conductor namecheck comes from Mooncake's own paper, fetched for the companion topic.

**Why it needed a decision.** A table of four systems invites a fifth column of numbers. Three of the four have no published figure isolating this specific technique, and a table with one number in it reads as a comparison where the others lost.

## 4. The genuine overlap with this project, and its limits

This is the one topic of the three that sits close to Mycroft's actual subject. Both are routing. Both score candidates on a weighted cost function and pick the lowest. Both have a dial that trades one good property against another.

| | KV-cache-aware routing | The Mycroft gateway |
|---|---|---|
| Routes between | replicas of one model, each with its own cache | tiers of different models at one hosted provider |
| Scores on | cache overlap against active load | cost against expected pass rate |
| The dial trades | time to first token against inter-token latency | money against the chance of needing a retry |
| Can go wrong by | hotspotting the worker with a popular prefix | starting cheap on work that will fail the check anyway |

The structures rhyme. They are not the same problem, and the gateway cannot see a provider's caches at all.

**Where I stopped.** The draft closing had a line connecting the two directly. It came out, because the honest version of the comparison is the table above — a structural analogy that teaches something — and the dishonest version is a claim that one informs the other.

## 5. "It's a dial, not a switch" took the longest to say and is the whole point

Most of this series explains a mechanism and then names its cost. This topic's cost *is* its configuration: the weight you choose is simultaneously the feature and the risk, and there is no setting that is correct for every workload.

Explaining a parameter whose correct value is unknowable is harder than explaining a trade-off with two sides. The version that works presents both ends of the dial as complete, coherent, defensible positions — each with something it gains and something it gives up — and refuses to recommend one.

**Carried forward.** Topics about tunable parameters should show both extremes as legitimate before mentioning the middle. The viewer's instinct is that one end must be right.

---

## Carried from the sprint itself

The sprint's own friction is logged separately in [the weekly progress friction log](../12042026mycroft-recipe-adoption/FRICTIONAL.md): a first draft designed for a developer this repository does not have, a hyphenated entry point that cannot be imported, and the HTTP service deliberately not built.
