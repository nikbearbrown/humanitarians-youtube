# BUILD-LOG — "How Tailscale Works"

What broke, what it cost, and what changed because of it. Built 1 Jan 2027 for the week of 28 Dec – 1 Jan, alongside "How AI Text
Watermarks Work". B01–B06 are HyperFrames compositions with three.js scenes; B00, B07 and B08 are the channel's Remotion cards.

## 1 — Evidence: the steps, rebuilt small

`tailscale_test.py` runs in about two seconds with no network. It writes out the real key exchange and encryption, models two home
routers packet by packet, and searches for one of 256 open doors. Results are in `evidence/run.log` and
[MEASUREMENTS](./MEASUREMENTS.txt).

**What broke.**
- The key exchange failed its check against RFC 7748, because one test value had been typed in wrong. Corrected from the RFC's text.
- The first count for "both sides call" was 20,000 of 20,000 messages, which hid that the first message on the other side is always
  blocked. The film counts connections.

**Checks.** The encryption matches the RFC 7748 and RFC 8439 test values. The door search was done by simulation and by formula, and both
sit next to Tailscale's own table. A changed byte is rejected.

**Live part.** Tailscale's own ping to three of Rohan's devices, 20 tries each. Only the delays were written down.

## 2 — Script

Written from the run and the sources. `author_sheet.py` wrote the beat sheet (9 beats); FACTCHECK maps every claim.

## 3 — Audio and the word clock

`run_audio.sh`: Kokoro `af_bella`, `align.py`, `sync_cues.py`, then `durationSeconds` into every beat. Durations:
B00 10.22, B01 12.93, B02 18.37, B03 16.38, B04 18.82, B05 14.29, B06 16.00, B07 11.61, B08 6.25 (124.87 s).

## 4 — HyperFrames + three.js build

`build_hf.py` writes 12 compositions (`B01-l.html` … `B06-v.html`); scenes are in `hyperframes/scenes/`. The door wall has one dot for
each of the 65,535 doors. Palette: amber for the phone, blue for the computer, gold for secrets, green for what gets through, red for
what is blocked or can't be read.

## 5 — Snapshot review fixes

- B04's wall of doors was there but too faint to see; the dots were drawn about three times too small. Resized.
- B01 and B03: the router wall covered the "COMPUTER" label at the start. The camera now starts straighter on.
- Phone B05: the locked text ran out of its panel, and the three panels nearly touched. The text is back to three lines and the panels are
  slimmer.
- After the first render, Gate V's pre-check found the wide background glow crossing the left title-safe edge in all six body clips. The
  glow was made smaller and the six wide clips were rendered again.
- The phone's opening card failed once because the browser ran out of memory beside another render. It was rendered again on its own.
- Phone B07: "Turn on two-step login" wrapped to two lines. It now says "Use two-step login".
- The QC sheet of the first finals showed "0 of 2,000 connected, both call" for about two seconds before the count began, which reads as the
  wrong result. That number, and the "90 keys" one, now stay hidden until they are spoken. B03 and B06 were rendered again in both shapes and
  both finals were rebuilt.
- Phone B01 and B03: the "COMPUTER" label touched the top of the router wall. The walls moved in. The phone background got the same smaller glow
  as the wide one, and all six phone clips were rendered again.
- The phone final was then refused once: with the smaller glow, B06 fills 53% of the frame at the halfway sample and the minimum is 55%, because its
  last panel arrives on a narration cue. It was declared sparse by design, like B04 and B05, and the final was run again.

## 6 — Finals

**Set up before the finals**:
- GATE T §8.6b read the three.js data marks (bars, panes) as boxes overlapping the HUD text. The week's
  compositions were registered as diegetic (`HyperFrames:<comp>`) in the toolkit's `type_check.py`, as in earlier
  weeks.
- The contrast check averages each glass panel's own fill into the text. The boxes sit inside each panel, and every panel was also
  measured on its own; all clean.

**Finals** (`./art final <reel> --height 2160 --out <reel>`, `./art final <reel>/vertical --height 3840 --out
<reel>/vertical`):

| Cut | File | Size | Duration | SHA-256 | Receipt |
|---|---|---|---|---|---|
| 16:9 | `tailscale-explainer.mp4` | 86.3 MB | 125.00 s | `05d35fb57a2e6e79eeb9f0dd8081cbc56f816238ee977e169ef51ad6b91a09e4` | ready, 2027-01-02 04:12 UTC |
| 9:16 | `vertical/tailscale-explainer-vertical.mp4` | 72.5 MB | 125.00 s | `9d191a0227f8007cb05606a9917f38865f60bd9a07fcd5c4e7ee259f8e903960` | ready, 2027-01-02 04:35 UTC |

GATE F (`factcheck_check.py`): clean. GATE T: PASS on both cuts ([TYPECHECK.md](./TYPECHECK.md)). Gate V: passed
(receipt `ready`; 0 BLOCKER, 0 MAJOR); three waivers: phone B04, B05 and B06 are declared sparse by design, because their later numbers and panels arrive on narration cues (51%, 55% and 53% filled at the halfway sample; the minimum is 55%). QC sheets (one frame per beat at 85% of the beat):
[`qc-sheet-16x9.png`](./qc-sheet-16x9.png), [`qc-sheet-9x16.png`](./qc-sheet-9x16.png).
