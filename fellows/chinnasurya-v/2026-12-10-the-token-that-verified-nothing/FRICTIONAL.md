# FRICTIONAL — The Token That Verified Nothing

What cost time, and what the next build should know.

## The empty frame that looked like broken media

The first render drew only the rows revealed so far. On the opening state of
each beat that meant one line of text in an otherwise empty frame, with its rule
stranded at the foot, and the layout jumped as each new row arrived.

It is the exact defect the toolkit warns about: undersized content marooned in
dead space, which reads as failed media rather than as design.

**Fix.** Every row's rule is drawn from the first frame in a dim mute; only the
text reveals. The scaffolding is present immediately, nothing moves, and the
frame is structured from the start.

**Worth keeping.** Catching this needed looking at the *opening* of a beat. The
settled states were fine throughout. Sampling only settled frames would have
shipped it.

## 18 blockers from a centre cut

`shorts.py` builds the vertical by centre-cutting the 16:9 media. Every layout
in this reel is flush left, so the crop sliced through the text on all nine
beats. Gate V returned 18 blockers for edge-bleed and deleted the candidate.

**Fix.** Portrait re-rendered natively at 2160×3840 as a re-layout rather than a
crop: rows restacked, type scaled up for a phone, every string re-fitted to the
narrower measure.

## Where portrait overrides actually go

The documented advice is to place portrait renders at `pantry/<beat>-916.mp4`.
On this toolkit version that path is never consulted at compile time.
`resolve_slot` in `compile.py` checks, in order:

```
media/<bid>.mp4 → manim/<bid>.mp4|.mov → media/<bid>.png|.jpg → slate
```

So a portrait override has to land at `short/media/<bid>.mp4`, replacing the
centre-cut copy. Writing it to `pantry/` compiled cleanly and silently used the
crop. The compile log is the tell: it names the file it consumed.

## The endcard that would have been upscaled

`shorts.py` scaffolds a silent endcard as a 1080×1920 still. Compiled into a
2160×3840 output that is a 2× upscale, and `art final` says so in a warning
easy to read past. It now renders natively as a title restate.

## Reading a refusal

`art final` swallows the gate's output and prints only that the command failed.
The actual reason is in `<reel>/_qc/REPORT.md`, with a contact sheet beside it.
The contact sheet is what made the centre-cut obvious in seconds; the text
report alone said edge-bleed on every frame without saying why.
