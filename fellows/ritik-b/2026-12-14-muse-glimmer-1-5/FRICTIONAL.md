# Frictional log — Week of 2026-12-14

Process log for this piece of work, kept beside the evidence it describes. Entries are dated
and appended; earlier entries are never rewritten. See <https://www.humanitarians.ai/fellows>.

## Week of 2026-12-14 — written 2026-12-20

### Muse Glimmer 1.5, 1M Tokens on 24 GB?

**What I was working on.** A three-minute audit of Muse Glimmer 1.5 — Meta Superintelligence Labs' open, dense 30B model
for local agents — as two 4K masters with the same content, 16:9 and 9:16, built around the series' three checks: read
the config, compute the cost, check each claim against its evidence.

**What I tried and expected.** The card makes two claims that meet in one place: 4-bit weights "optimized for 24/32 GB
consumer hardware", and a context of 1M+ tokens. I expected a million-token cache to blow past 24 GB. So instead of
taking the card's word either way, the video counts bytes: the parameter count from the 12 weight files' headers
(29.78B — exactly Glimmer 1.0's count), the 4-bit file sizes (17.40 GB with the vision encoder), the drafter (1.87 GB),
and the cache from the config.

**Where the work resisted, and what I did next.** The cache was the hard part. The config shows that only 13 of the 52
layers keep every token, with 2 key-value heads each, and the card stores that cache in a 4-bit format; the 39 local
layers stop at 2,048 tokens. That gives 3.93 GB for a million tokens and 23.28 GB in total — under 24 on paper, which
is not what I expected. I also read the drafter's config, to be sure its cache does not grow with the context (all 5
of its layers are sliding-window). The card's "shorter reasoning traces" needed its own table: shorter than the rivals,
but 2.5 times longer than Glimmer 1.0. The PROOF self-review of the first cut scored 12/12 but failed the production
gate on three beats where a number was voiced before the screen carried it, and the cut ran past three minutes; both
were fixed before any audio was generated. Both cuts then rendered on the first pass with GATE V
clean, and my frame review found nothing to fix.

**What Claude or another person contributed — and what I accepted, changed or rejected.** Claude, as the build agent,
downloaded and checked `config.json`, the model card and its tables, the 12 weight-file headers, the getting-started
guide and the NVFP4 and drafter repos, drafted and narrated the beat list, ran the PROOF self-review against the
patterns' reveal timings, and rendered and checked both cuts. I chose the model, set the PROOF standard, and accepted
the cut.

**What I understand now, and what I still don't.** Long context on a small card comes from what each layer keeps, not
only from the weights: three of every four layers here forget everything beyond 2,048 tokens, and the rest store their
cache at 4 bits. I still don't know how much activations and the runtime add at a million tokens — the arithmetic
leaves little room — and that is the test the video hands to the viewer.

### Week 16 Progress: Muse Glimmer 1.5 and Jung AI

**What I was working on.** The week's progress update, as a second video, in 16:9 only and about a minute long: the
Muse Glimmer 1.5 explainer and what it found, and my work on creating a tech spec for Jung AI.

**What I tried and expected.** In week 14 I reviewed the Jung AI repository and last week I worked on a plan proposal
for it; this week I moved on to the tech spec. I wanted the update to show both pieces of work, and how the Jung AI
work has moved from week to week.

**Where the work resisted, and what I did next.** The update had to report the tech-spec work without putting words in
its mouth, so the video shows the sequence — review, proposal, spec — and gives no spec contents. Its PROOF
check failed on one frame (a number voiced just before its bar was legible), which was fixed before audio.

**What Claude or another person contributed — and what I accepted, changed or rejected.** Claude, as the build agent,
drafted the update from the explainer's build results, ran a short PROOF check on it and rendered it. I worked on the
Jung AI tech spec and accepted the cut.

**What I understand now, and what I still don't.** A tech spec turns a plan into decisions someone else can build
from. What I still don't know is which of those decisions will hold once the build starts — that is what the spec
has to be tested against.
