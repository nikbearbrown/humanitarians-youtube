# Frictional log — Week of 2026-12-07

Process log for this piece of work, kept beside the evidence it describes. Entries are dated
and appended; earlier entries are never rewritten. See <https://www.humanitarians.ai/fellows>.

## Week of 2026-12-07 — written 2026-12-13

### Qwen4-35B-A3B, Is 35B Really 57B?

**What I was working on.** A two-and-a-half-minute audit of Qwen4-35B-A3B — an open multimodal mixture-of-experts model
named for 35B parameters with 3B active — as two 4K masters with the same content, 16:9 and 9:16, built around the
series' three checks: read the config, compute the cost, check each claim against its evidence.

**What I tried and expected.** I expected "A3B" to be the hard number to pin down, since an active-parameter count
depends on what you include. So instead of taking the card's figures, the parameter count was rebuilt from the 33 weight
files' headers: 56.82B in the files, 35.04B in the decoder, and a 20.48B n-gram table that the name leaves out.

**Where the work resisted, and what I did next.** Two published numbers disagreed: the card says 3B activated, Hugging
Face's launch post says about 3.8B. Counting what one token runs through gave 3.32B, and 3.83B if the input-embedding
table counts — both are right — so I turned it into a predict-then-check beat. The cache claim needed the code, not the
card: the sparse attention reads at most 2,048 tokens per query, but `modeling_qwen4_moe.py` still caches every token,
so the saving comes from keeping a KV cache in only 10 of the 40 layers. The PROOF self-review of the first cut scored
12/12 but failed the production gate on two frames (numbers voiced before the screen carried them) and flagged one row
voiced at the edge of legibility; all three were fixed before any audio was generated. Both cuts then rendered on the first pass with GATE V
clean, and my frame review found nothing to fix.

**What Claude or another person contributed — and what I accepted, changed or rejected.** Claude, as the build agent,
downloaded and checked `config.json`, the model card and its benchmark chart, the 33 weight-file headers, the
transformers modeling code and the launch post, drafted and narrated the beat list, ran the PROOF self-review against the
patterns' reveal timings, and rendered and checked both cuts. I chose the model, set the PROOF standard, and accepted the
cut.

**What I understand now, and what I still don't.** A model's name can count its decoder and leave out a table more than
half its size: the n-gram table is cheap per token (16 rows) but still has to live somewhere — on the GPU, in CPU memory
or on disk. I still don't know what keeping it off the GPU costs in speed; the card says nothing extra, and that is the
test the video hands to the viewer.

### Week 15 Progress: Qwen4-35B-A3B and Jung AI

**What I was working on.** The week's progress update, as a second video, in 16:9 only and about a minute long: the
Qwen4-35B-A3B explainer and what it found, and my work on a plan proposal for Jung AI.

**What I tried and expected.** Last week I reviewed the Jung AI repository; this week I worked on a plan proposal for it,
building on that review. I wanted the update to show both pieces of work with the evidence behind them.

**Where the work resisted, and what I did next.** The update had to report the proposal work without putting words in its
mouth: the video shows what the work builds on — last week's finding that the label held in only 5 of 12 texts, and the
repo's own open items (repeatability, calibration, the v2 web interface) — and gives no proposal contents. Its PROOF
check failed on one frame (a row voiced before it was legible), which was fixed before audio.

**What Claude or another person contributed — and what I accepted, changed or rejected.** Claude, as the build agent,
drafted the update from the explainer's build results and last week's review figures, ran a short PROOF check on it and
rendered it. I worked on the Jung AI proposal and accepted the cut.

**What I understand now, and what I still don't.** A plan for an existing tool starts from what the tool already measures
about itself. What I still don't know is how the open items should be ordered — that is the work the proposal is for.
