# BUILD-LOG — engagement-vs-followers

## 2026-10-21 — first build (Windows 11, Git Bash, native toolchain)

Decisions
- New reel, not a variation: engagement vs. followers — would you rather have 100,000 followers or 1,000 paying
  customers? Earlier reels covered why content underperforms, repurposing and automation; this one is about audience
  size vs audience depth. New greeting **Salaam** (Namaste/Hola/Hej/Ciao/Bonjour/Olá/Aloha/Jambo/Merhaba used) and
  five new scenes; no earlier body scene reused.
- Channel: claude skin, chip **@Shubh & @HumanitariansAI** on every Claude page — beginning (B00), middle (B05),
  end (B08 verdict, B09 handoff) — and the outro. Voice Kokoro `af_bella`, Plain register. B01 opens
  "Hi, I'm Shubh, and this video is about engagement versus followers…". The brief's reference link was a bare
  youtube.com URL, so no reference video was used.
- Beat 2 correction: "Success is counted in followers." → `followers` → `customers`.
- Honesty: no engagement/conversion rates. B02 draws the two audiences to scale (100 squares vs 1; one square = 1,000
  people). B03's funnel has no numbers and is captioned "Illustrative — not measured". B06 uses only Kevin Kelly's own
  example from "1,000 True Fans" (The Technium, 2008), checked online; B07 softens it (true fans take years; critics).
- GATE L: AttritionChain (no props) and TypesetMath were leads; the arithmetic is short and unambiguous, so it is
  typeset as large text per MATH-TYPESETTING.md → built `runtime/remotion/src/scenes/EngagementFollowers.tsx`:
  TwoCrowds, FollowerFunnel, EffortSignals, TrueFansMath, FanLadder (dual-aspect); scene-index re-run.
- Illustration fills chosen outside GATE T's INK/MUTE/terracotta tolerances up front (lesson from the mascot reel).

QC fixes
- Preview stills: B02 grid enlarged; "100× bigger" collided with the two lines → lines moved under the single square.
  Portrait: scale note collided with the logo bug → folded into "1,000 = 1 square"; B04 spark shortened; B06 "$0" line
  broken deliberately; source shortened.
- GATE V (16:9): B02/B03 low contrast (light taupe fills) → TILE #ABA38F / TILE_DARK #946F45; outro underfill → scale 1.2.
- Frame review: B07 "Customers" step landed in the last second → moved to 0.84.

Portrait-only props: `python portrait_props.py vertical/beat_sheet.json`.

Environment notes
- `PYTHONUTF8=1` is required on Windows; review cuts use `ART_NO_DRAWTEXT=1`; portrait review cut `--height 1920`.

Gate results (final exports)
- 16:9 renders/engagement-vs-followers.mp4 — 3840×2160, 129.5 s; GATE L/V/T pass; receipt engagement-vs-followers.verified.json
- 9:16 renders/engagement-vs-followers-vertical.mp4 — 2160×3840, 129.5 s; GATE L/V/T pass; receipt engagement-vs-followers-vertical.verified.json
- Frame review by eye: `_qc/beats/sheet.png` (50/90 %) and `vertical/_qc/beats/sheet.png` (88 %).
