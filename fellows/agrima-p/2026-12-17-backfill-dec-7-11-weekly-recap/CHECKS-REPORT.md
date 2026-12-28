# CHECKS-REPORT — weekly-recap-first-draft

_Backfill for the week of 7 – 11 Dec 2026, made on 17–18 Dec 2026._

## Chassis

User asked for a "CLI Explainer", about 3 minutes, 16:9, plus 9:16 (4K), titled "Weekly Work Recap". Built on
the same chassis as the earlier recap: a Remotion cold open with the intro ("Hi, I'm Agrima"), a request to
Claude, a real script (weekly_recap_v1.py) with its real output, five Manim part scenes (article, videos,
meetings, team support, Lyrical Literacy), a revision to v2 (adds a status and a count), the v2 run, a close,
and the title outro. Voice: Kokoro af_bella at speed 0.9; handle @HumanitariansAI.

## Length

16:9 runs 163.5 s (2:43.5); 9:16 runs 168.0 s (2:48.0, including the 4.5 s end card). The brief says "about 3
minutes" and its section timings add to 3:00, but it also says to add nothing that was not listed. The speech
alone is 125.5 s; a short silent pause after each section (the brief's "short pauses between sections",
1.5 to 8 s, longest on the videos part so the four frames can appear one by one) brings it to 2:43. Not
padded with extra detail. The 9:16 keeps all 13 beats.

## Deviations from the brief (disclosed)

1. **Scripts** — the brief lists sections only. The CLI-explainer chassis shows a real script and its
   output; they contain only the brief's own facts (no added detail). The "ask / change" beats are about the
   script, not the week.
2. **Sections 4 and 7** — the closing is exactly "That is my weekly recap. Thank you for watching."; no
   GitHub link or next step is added (the earlier recap had them; this brief does not).
3. **Lyrical Literacy** — shown as started, not done: "Started" and "Got Discord access" are checked,
   "Learning the project" is marked "ongoing", and the script counts "4 of 5 parts done, 1 started".
4. **Videos** — "four videos" is the user's own count; the four frames alternate wide and tall as
   decoration. The brief's own check ("if two videos in two formats, change it") is open (see FRICTIONAL.md).
5. **Giving Tuesday and Madison** — kept because they are in this brief's list; the brief's own check asks
   whether the work was done in the week this video covers (see FRICTIONAL.md).
6. **Logos** — none. Substack, Discord, Brutalist, Nina and Yatra appear as plain text only.

## Gates

- **Gate F** — FACTCHECK.md, SHOTLIST.md and PROMPTS.md present in the reel and in `short/` before the render.
- **Gate A/W** — clean in both formats.
- **Gate B (pixel layout)** — clean in both formats (16:9: 24 snapshots, 9:16: 8 snapshots).
- **Gate V (frame QC)** — 16:9 BLOCKER 0, MAJOR 5; 9:16 BLOCKER 0, MAJOR 6. All MAJORs are "underfill" notes
  (sparse frames such as the cold open, the outro and the closing tiles). The tool prints "FAILED" for these;
  accepted because there are no blocking defects.
- **Preview fixes before render** — the large speech bubble overlapped the "weekly meeting" label, the
  video-frame number badges sat at uneven heights, long text in the status rows was too small, and in the
  9:16 the Lyrical Literacy checklist overlapped its icon and the "ongoing" tag crowded a label. All fixed.
