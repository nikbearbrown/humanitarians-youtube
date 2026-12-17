# CHECKS-REPORT — made-with-ai-label

_Backfill for the week of 30 Nov – 4 Dec 2026, made on 16–17 Dec 2026._

## Chassis

User asked for a "Deep Explainer" at exactly 4:00 with no footage. The toolkit's
`deep-explainer` skill targets 5–10 minutes and requires ~20–25% pantry/archival
stills — both conflict. Built on the `ai-explainer` chassis (cold open → presenter
intro → body → sources note → handoff → outro), as on the other Deep Explainers this
season. Disclosed in beat_sheet.json metadata.note.

## Disclosed deviations

1. **Voice/branding** — af_bella (Kokoro, speed 0.95 for a calm, unhurried pace) +
   @HumanitariansAI, per the user's request for a warm, calm woman's voice.
2. **Self-intro** — "Hi, I'm Agrima" opens the very first beat (B00, a short cold open
   with the ad question), then B00B carries the first question, the title and subtitle.
3. **Register** — calm, thoughtful, neutral and balanced; no side taken; research first, then
   a personal view clearly labeled as the author's opinion, as asked.
4. **Pacing** — the brief gave beat times. Measured (seconds): intro 3.8 + 16.6 = 20.4
   (brief 25), what is happening 15.3 (25), perception gap 34.3 (40), age 18.2 (20), does a
   label build trust 33.2 (50), why people still want to know 36.1 (30), disclose where it matters
   21.6 (20), perspective 33.0 + sources note 11.7 + the two questions 9.8 + outro 6.5 = 61.0
   (30 for the whole last beat). The total is 239.9 s (3:59.9). The brief's last beat holds the
   perspective, three ideas, the on-screen note and two questions in 30 s; read at an unhurried
   pace that was not possible, so the earlier beats were kept tight (the label-trust beat is 17 s
   under) and the ending runs about 31 s longer than its slot.
5. **Numbers on screen** — the user's "1 or 2 numbers at a time" was followed: the sample sizes
   (505, 104), then 82/45, then 32/37 appear as separate pairs; the dot grid shows 7, then about
   32, then 61, one card at a time; 73% stands alone. Omitted (listed in FACTCHECK.md): the general
   trust-in-AI figures (13%, 36%, 30%), the survey window, and 89% (narrated as "most").
6. **Pipeline** — run.sh / compile.py / static_scene_check.py / manim_layout_audit.py /
   wcag_margin_check.py / final_frame_check.py, as on every reel this session. Word-level timings
   from align.py (faster-whisper, model base) drive the reveals.
7. **No logos** — the IAB, Klaviyo and eMarketer appear only as plain text; all figures are
   generic icons (ad frame, megaphone, label tag, question mark, AI helper); no photos.
8. **Narration trims/additions** — first pass 220.0 s, extended with the sample sizes, the "consumers
   want it more than advertisers" sentence and "the data fit this view", then trimmed back to 239.9 s.
   A short "Please keep that in mind" was added to the sources note to land on 4:00.
9. **"Klaviyo"** is spelled "Klah-vee-oh" in the narration text only (to be said right); on screen
   it is "Klaviyo".

## Gates (16:9, native 4K, 3840×2160, 239.9 s)

- Gate A (static pre-flight): 9 scenes clean.
- Gate W (contrast/margins/overlap): clean (one intentional "73% over the half line" warning
  in B05 — the two are never on screen together).
- Gate B (pixel layout audit): 0 errors, 0 warnings after fixing three layout issues (B01 title past
  the safe edge; B06 title past the edge and a check mark touching its label).
- Gate V (frame QC): BLOCKER=0, MAJOR=10 (all "underfill": quiet frames at scene starts and the title
  and outro cards). Accepted: no blocking defects.

## 9:16 cut (native 4K vertical, 2160×3840, 174.9 s)

Over the 3:00 cap, so it drops B01, B03 and B05 (see short/FACTCHECK.md) and ends on a 4.5 s silent
end card. Same gates: Gate A/W/B clean after fixing a text overlap (B02 captions), a title that was
wider than the phone safe area (B00B, B04, B06) and a check mark touching its label (B06).

Gate V on the 9:16: BLOCKER=0, MAJOR=8 (all "underfill", the same accepted bar as the 16:9).
