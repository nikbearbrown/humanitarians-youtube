# SOURCES — Your Model Can't Beat Your Labels

## Primary source: this reel's own measurement

`label_noise_evidence.py` — seed `20261218`, numpy only, no downloads.

```bash
python label_noise_evidence.py
```

Writes `label_noise_results.json`. Every number on screen and in the
narration is read from that file by `build_sheet.py`; none is typed by hand.

What it does:

1. Builds a linearly separable rule in 20 dimensions, so the ground truth is
   unambiguous and a clean test set exists.
2. Flips each label independently with probability *e*.
3. **The ceiling** — scores the generating rule itself against the corrupted
   test labels, and compares that to the closed form `1 - e`.
4. **The sweep** — trains a 64-unit tanh MLP on corrupted labels and scores
   it against clean ones.
5. **The curve** — at 20% noise, records clean-label accuracy and the share
   of wrong labels fitted every 100 steps, out to 30,000.

The MLP's forward and backward passes are hand-written, about 25 lines
between them. There is no framework in this build.

## Prior work this re-derives rather than cites

The reel cites nothing on screen. For the record, the ideas are not new:

- **The ceiling** is elementary and uncontroversial: if a share *e* of test
  labels is wrong and errors are independent of the model, any classifier's
  measured accuracy is bounded by `1 - e`. It is stated in every treatment of
  annotator agreement, and it is re-derived here rather than quoted.
- **Learning the rule before the exceptions** is the well-documented
  observation that networks fit clean, generalisable structure earlier in
  training than they fit noise. Arpit et al., *A Closer Look at Memorization
  in Deep Networks* (ICML 2017), is the standard reference for the effect
  this reel measures independently.
- **Label noise caps achievable performance** and the robustness of training
  under symmetric noise are long-studied; Natarajan et al., *Learning with
  Noisy Labels* (NIPS 2013), is the usual entry point for loss-correction
  approaches, **none of which this reel tests or recommends**.

Nothing above was consulted to produce a number. They are listed so that a
viewer who wants the literature has it, and so the reel's claim to novelty is
correctly zero: the contribution here is that it is measured in front of you
in forty lines, not that it is new.

## Components

Every scene is an existing composition in the shared library. Nothing was
built for this reel. `DoubleDescentCurve` is reused as a generic two-series
curve — every label in it is a prop with a default and no subject text is
baked in — and the topic it was first written for is not this one.

## Cost

$0.00. Kokoro `am_onyx` runs locally; Remotion renders locally; the evidence
is numpy.
