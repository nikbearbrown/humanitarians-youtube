# Frictional log — Week of 2026-11-30

Process log for this piece of work, kept beside the evidence it describes. Entries are dated
and appended; earlier entries are never rewritten. See <https://www.humanitarians.ai/fellows>.

## Week of 2026-11-30 — written 2026-12-06

### SenseNova-Loop-9B, Is 9B Really 14.6B?

**What I was working on.** A two-minute audit of SenseNova-Loop-9B — an open multimodal model that stores 32 decoder
layers but runs 56 per token by looping layers 4–27 twice — as two 4K masters with the same content, 16:9 and 9:16, built
around the series' three checks: read the config, compute the cost, check each claim against its evidence.

**What I tried and expected.** I expected the card's numbers to be the hard part to trust: "approximately 9B" in the
name and "approximately 14.6B inference-equivalent" in the table. So instead of taking either, the parameter count was
rebuilt from the 11 weight files' headers (9.41B stored; layers 4–27 hold 5.19B and run again, so 14.61B per token),
and the loop itself was read from `config.json` and the model code's `execution_plan()`.

**Where the work resisted, and what I did next.** The surprise was the cache. The model code keeps a separate cache for
every layer visit, so the loop saves weights but not KV-cache memory: 14 full-attention caches, not 8. I checked that
against the lab's own memory table — it grows about 5 GiB from 64K to 256K tokens, which fits 14 caches (5.25 GiB) and
not 8 (3.0 GiB) — and turned it into a predict-then-check beat for the viewer. The PROOF self-review of the first cut
scored 12/12 but failed the production gate on one frame (a row voiced before it was legible), and pointed out that the
loop-scaling beat audited only the headline's own panel; I added the all-four-tasks figure (the second loop brings
56–99% of each task's best gain) and re-timed the row before any audio was generated. Both cuts then rendered on the first pass with GATE V clean, and my
frame review found nothing to fix.

**What Claude or another person contributed — and what I accepted, changed or rejected.** Claude, as the build agent,
downloaded and checked `config.json`, the model card and its two charts, the modeling code and the weight-file headers,
drafted and narrated the beat list, ran the PROOF self-review against the patterns' reveal timings, and rendered and
checked both cuts. I chose the model, set the PROOF standard, and accepted the cut.

**What I understand now, and what I still don't.** A looped model's name counts storage, not work: each token pays for
14.6B parameters and 14 caches, so the saving is weights only — and it shrinks as context grows and the cache dominates.
On the lab's chart, the second loop does almost all of the work and a fourth can make results worse. I still don't know
how much of the "competitive with Qwen3.8-27B" result would survive repeated runs: each comparison is one number per
model, with no error bars.

### Week 14 Progress: SenseNova-Loop-9B and Jung AI

**What I was working on.** The week's progress update, as a second video, in 16:9 only and about a minute long: the
SenseNova-Loop-9B explainer and how it was checked, and my review of the Jung AI repository before working on it.

**What I tried and expected.** I read the Jung AI repo to find where it stands and where I could pick it up: what it
does (scores brand copy against the 12 Jungian archetypes and labels it Single, Mixed or Confused), what is built (a v1
n8n workflow that runs locally) and what is only designed (the v2 web interface, in wireframes). I expected the gaps to
be in the interface.

**Where the work resisted, and what I did next.** The repo's own scale test says otherwise. All 61 requests completed,
but twelve texts run three times kept their top archetype in 8 and their Single / Mixed / Confused label in only 5. The
first thing to work on is repeatability, then calibration against human brand strategists — both are on the repo's own
open-questions list — before the interface.

**What Claude or another person contributed — and what I accepted, changed or rejected.** Claude, as the build agent,
pulled the figures from the repo's README and scale-test results, drafted the update from them and from the explainer's
build results, ran a short PROOF check on it and rendered it. I chose to review Jung AI this week and accepted the cut.

**What I understand now, and what I still don't.** A tool that answers every request but changes its label on the next
run is not ready for people to rely on. I don't yet know whether repeatability is a prompt problem, a model problem or a
labelling-threshold problem — that is where the next week's work on Jung AI starts.
