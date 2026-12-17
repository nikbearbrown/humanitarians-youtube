# SOURCE-brief — "How QR Codes Work"

## What was asked for

The tech explainer for the week of 2026-11-23 to 2026-11-27 (late: built 2026-12-03), following the current
Brutalist framework (see [PROMPT.md](./PROMPT.md)), with its motion beats built in HyperFrames and three.js. Rohan
picked the topic from a list he had asked to be more varied.

## Who it is for

Lyrical Literacy fellows and the wider Humanitarians AI audience: people who scan QR codes every week, at a menu, a
parking meter or a payment counter, but have never been told what the squares are or why a scratched code still
works. No maths or computing assumed.

## What it must leave them with

A QR code is a grid of squares called modules, and most of them have a job: three big corner squares, with a
1 : 1 : 3 : 1 : 1 stripe that is rare in print, tell the camera where the code is and which way up; almost
everything else is data. The link becomes bytes laid into the grid two columns at a time from the bottom right. A
mask flips the data to break up patterns that could confuse a camera, and the encoder keeps the cleanest of eight.
Spare bytes (Reed-Solomon) let a scanner repair damage, up to a limit, which is also why a logo in the middle still
scans. Denso Wave made it in 1994 to track car parts and chose not to enforce its patent, so anyone can make one. So:
leave a blank border, pick a higher level for logos or dirt, keep the link short, and check where a code goes before
you tap.

## Evidence the reel stands on

`qr.py` and its outputs in `evidence/` (four codes for the channel URL, decoded by OpenCV, damaged on purpose);
Denso Wave's own pages (qrcode.com) for the history, the finder ratio, error correction and the patent; Keyence and
Thonky for structure and masks; Google Patents for the patent's status; the FTC for the advice to check a code's
link. Details in [SOURCES.md](./SOURCES.md).
