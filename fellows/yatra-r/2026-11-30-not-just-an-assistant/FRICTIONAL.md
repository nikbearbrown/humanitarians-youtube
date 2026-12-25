# FRICTIONAL — Not Just an Assistant.

## 2026-11-30

**Tried / expected.** A new 1–3 minute AI explainer (not a variation): a reported internal OpenAI
document says about 15% of ChatGPT conversations are people seeking life advice. Fixed intro, one
supplied point with its source, `@Yatra`, native 4K in 16:9 and 9:16.

**Where it resisted, and what was done next.**
- *One number, kept tight.* With a single stat, the risk was padding it with others. The 15-of-100
  grid leaves the other 85 cells dashed and uncategorised ("not broken down here") rather than
  implying they are all work. "Roughly 1 in 7" is the brief's own phrasing of 15%, and it always
  sits beside it.
- *Showing life advice without inventing conversations.* The three example questions are labelled
  "Illustrative questions — not real conversations".
- *"Where should the line be?"* The report doesn't answer it, so the scene's marker drifts and
  never settles.
- *Tooling.* `remotion bundle` fails on stale symlinks in `runtime/remotion/public/` (they point to
  another machine). Preview stills were bundled with an empty public dir; the render path was
  unaffected.
- *Layout.* One MAJOR fix before the 4K render: a vertical title colliding with a card.

**What Claude contributed, and what was accepted / changed.** I gave the topic, intro, point and arc;
Claude wrote the beat sheet and narration, built the La* scenes, ran audio, render and compile, and
did the frame QC.

**Now understood / still open.**
- Open: how "life advice" was defined, who is asking, and whether the advice helps. Worth a follow-up
  if more of the report becomes public.
- Masters are local (not committed): `~/Downloads/brutalist-reels/youtube/yatra-not-just-an-assistant/`.
