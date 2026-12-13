# SHOTLIST — How Shazam Finds a Song

The pipeline (Remotion) fills every slot. Every on-screen phrase is Bella's own words, cued to the moment she says it. Frames show faintly from her first word.

| Beat | Slot | Scene | Responsible |
|---|---|---|---|
| B00 | media/B00.mp4 | ClaudeComposerAsk ("How does Shazam name a song from a few seconds in a noisy café?") + HAI mark | pipeline |
| B01 | media/B01.mp4 | ShzHook (phone with Apple mark and "Shazam"; names the song / matching a fingerprint) | pipeline |
| B02 | media/B02.mp4 | ShzSpectro (real spectrogram of the 4 s clip; time, pitch, brighter means louder) | pipeline |
| B03 | media/B03.mp4 | ShzSpectro (spectrogram fades and the real peaks stay; the loudest points / constellation map) | pipeline |
| B04 | media/B04.mp4 | ShzPair (one pair joined; first pitch 391 Hz, second 438 Hz, time 0.38 s; every star paired) | pipeline |
| B05 | media/B05.mp4 | ShzSpectro (noisy clip's extra peaks; 24 of 31 survive) | pipeline |
| B06 | media/B06.mp4 | ShzMatch (real hits: Row Your Boat scattered, Ode to Joy on a line) | pipeline |
| B07 | media/B07.mp4 | ShzRows (1,631 codes; 119 vs 3) | pipeline |
| B08 | media/B08.mp4 | ShzRows (38 to 4; 26 to 1; no match) | pipeline |
| B09 | media/B09.mp4 | ShzRows (cover: 4 hits, no match; humming won't work) | pipeline |
| B10 | media/B10.mp4 | GpsTakeaway (three lines, each on its words) | pipeline |
| B11 | media/B11.mp4 | MjYourTurn (prompt shown whole; three steps) | pipeline |
| B12 | media/B12.mp4 | HaiTitleOutro ("Finding Songs.") | pipeline |
