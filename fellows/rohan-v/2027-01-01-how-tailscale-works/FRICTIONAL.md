# FRICTIONAL — How Tailscale Works

The frictional log for this piece of work: short, dated, honest entries about what was tried, where it resisted, what was
done about it and what was learned, appended as the work goes and never rewritten. What an entry contains, and why:
<https://www.humanitarians.ai/fellows#frictional-logs>.

## 2027-01-01 — Rebuilding Tailscale's trick small enough to check

> Written during the build (1 Jan), for the week of 28 Dec – 1 Jan.

**Working on.** One of two explainers for this week. I picked Tailscale myself; the other, on AI text watermarks, came from the list.

**Tried, and expected.**
- No prediction was written down before the build.
- What was tried: the real key exchange and encryption, a model of two home routers, the 256-door search, and Tailscale's own ping
  between my devices.

**Where it resisted, and what I did next.**
- The key exchange first failed its own check, because one of the published test values had been typed in wrong. Corrected from the
  standard's text, it matched.
- "Both sides call, and every message gets in" was too neat. Counted from the other side, the first message is blocked and the next
  nine get in. The film counts connections instead.
- My phone never answered the ping. It was asleep, so the film's phone is a drawing and the measured part is two other machines.
- The wall of 65,535 doors was invisible in the first test frames, and the locked text ran out of its panel on the phone.
- The first finished version showed "0 of 2,000 connected" for two seconds before counting up. Anyone pausing there would have read the
  opposite of the result, so both versions were rebuilt with the number hidden until it is spoken.

**What Claude contributed, and what I accepted, changed or rejected.**
- Claude read the sources, wrote the test and the narration, built the scenes and drafted the docs. I chose the topic, and approved the
  upload and the merge. Review of the 4K finals was pending at the time of writing.

**What I understand now, and what I still don't.**
- Now: the router isn't broken into. It is given a reason to think it asked for the call.
- Still don't: which kind of router my phone company uses, and how often my phone ends up on the relay.

Evidence: [`evidence/run.log`](./evidence/run.log), [MEASUREMENTS](./MEASUREMENTS.txt).
