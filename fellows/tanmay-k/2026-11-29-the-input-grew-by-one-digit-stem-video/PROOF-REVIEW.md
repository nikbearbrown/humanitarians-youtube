# Feedback: "The Input Grew by One Digit", Week 33 topic video, long (16:9) and Short (9:16), FINAL review on the compiled masters (2026-11-30)

**Rubrics:** the teaching rubric /12 plus the production gate (long); the Shorts rubric /12 plus a measured compiled-file gate (Short). **Files reviewed:** the long master (3840x2160, 30 fps, 3:41.00) and the Short master (2160x3840, 30 fps, 1:50.23); narration of record = the Gate P signed text (sha256 in `GATE-P-SIGNOFF.md`).
**Verdict:** clear on this review (long 12/12, Short 12/12, every measured gate PASS); one automated sync flag is explained below. Publishing is Tanmay's call; nothing is staged or pushed.

## How the review ran, in order
| Stage | Long | Short | What it found |
|---|---|---|---|
| Script | 9/12 -> 12/12 | 8/8 scorable | framework came after the examples; rule and task not stated as steps; no title in the Short; five borrowed phrases; short sentences the voice would mangle |
| Stills | 12/12 | 8/8 | spoken "about 473 thousand" not on screen as said (B03 "said as" column); plan figures from the first timing run; Tanmay's two layout fixes (B02 caption box, B04 band) |
| Motion previews | all gates pass | 11/12 -> 12/12 | overprinted loop cross-fade; 5 Hz pulse (now 2.5 Hz); dangling separator in B08; floating items in B02; empty first 4.6 s in B04 and B07; the Short had seven separate layouts, now one persistent capacity / digits / cells strip |
| Audio and retime | — | — | Whisper small.en misheard "fifteen" as "fifty" (medium.en hears 15 correctly); first compile failed two silence gates (long: 11 silences of 2.7 s; Short: 3 of 1.1 s); fixed with per-beat holds, 0.30 s line gaps and a loop fade that starts after the last spoken word |
| Compiled masters | all gates pass | all gates pass | B03 held its final picture 1.8 s on the first preview of the new audio; 0.5 s of tail added (B10 0.3 s) |

## Measured gate on the compiled masters (all PASS)
| Check | Long | Short |
|---|---|---|
| Resolution, frame rate | 3840x2160, 30/1 | 2160x3840, 30/1 |
| Streams | H.264 tagged BT.709 limited range; AAC 48 kHz mono | same |
| Duration vs plan | 221.00 s (plan 221.06 s) | 110.23 s (plan 110.23 s) |
| Loudness / true peak | -14.8 LUFS / -1.9 dBTP | -14.6 LUFS / -1.9 dBTP |
| Black frames | none; frame 0 luma 21.9 | none; frame 0 luma 20.3 |
| Luma pops (beat cuts excluded) | 0 (beat-cut steps up to 17.3 by design) | 0 |
| Silence | none of 2.5 s or more | none of 1.0 s or more |
| Longest still stretch | 3.27 s (limit 5.0), all 11 beats pass | 1.53 s (limit 3.0) |
| Hard cut / loop / safe area | n/a | largest one-frame change 3.02 grey levels; last frame vs first 0.067; ink x 60..901, y 244..1433 of a 1080x1920 frame, right-rail ink 0 px |
| Colour (palette decoded from the master, BT.709) | amber, text, ground within 1 to 2 levels of the drawn colours | same pipeline |

## Checked on the masters themselves (Whisper small.en on the compiled audio)
- **Narration intact:** the signed narration is heard in order and in full in both masters. The lower match ratios (long lowest 0.777 in B03, Short lowest 0.904 in S05) are numbers and units written as digits or symbols ("47,000", "N P", "94%"), not spoken differences; medium.en transcribes B03, B05 and B09 in full and in order, including "47,000 cells", "15 millionths", "2.2 seconds" and "94%".
- **Picture-to-word sync:** 109 cues matched by word (78 long, 31 Short); mean offset +0.16 s long and +0.07 s Short; every Short cue is inside tolerance. **One long cue is flagged by the automated check: B03 row 1 "+0.72 s (tolerance 0.60)".** Direct measurement says it is on time: in the audio the silence before "Capacity" ends and speech starts at 2.29 s, the row's reveal starts at 2.37 s (0.08 s after the voice begins), and small.en and medium.en both place the word at 2.62 to 2.68 s because Whisper's word start lags the true onset. The flagged value came from the checker choosing a different "capacity" in the master pass. The other near-misses (B08 erick +0.58, B05 bars1 +0.58, B05 cap +0.56, B09 one +0.53, B07 multi, notrun and cap inside their wider tolerances) are all inside tolerance.
- **Figures:** every spoken figure matches the program's output (`measurements_rerun.csv`) and FACTCHECK; sources are on screen when voiced (Erickson Ch. 12, UW CSE 417, UIUC CS 583, MIT 6.890); "my program" is on every frame; no third-party media, politics or people.

## Teaching and Shorts rubrics
Long 12/12: the question is on screen before the first run (B02), the rule comes before the sum (B07, from its first second), the clock is drawn against the expected x10 (B05), the strongly and weakly hard cases sit side by side (B08), five limits are listed (B09), and the film ends on a three-step task (B10). Short 12/12: the claim is spoken at 0 s and the picture moves from 0.33 s; context before any number; one scene with one persistent strip carrying capacity, digits and cells through all seven lines and back to the first frame for the loop; phone legibility measured on every frame; a change at least every 1.53 s; the exact title is on screen and spoken.

## Fix after Tanmay's listen (2026-11-30): a "whaaa" at 1:15 to 1:17 of the long master
**Cause:** the voice synthesiser (Kokoro) appended a short loud vowel burst at the very end of B03's audio buffer: silence from 23.0 s to 23.45 s, then 0.2 s at -17 dB RMS (peak -7.9 dB) from 23.5 s to 23.69 s, cut off abruptly; in the master that is 52.32 s + 23.5 s = about 1:15.8. It sits after the last sentence ("... a factor of ten"), so it was not in the script and the Whisper pass could not see it as a word. A scan of all 11 beats and all 7 Short lines for loud windows after the last heard word found it in B03 (4 windows above -40 dB) and one marginal window in B04 (18.51 s, in the decay of "capacity."); the Short is clean.
**Fix:** a tail-trim step silences everything after the last heard word + 0.35 s (40 ms fade) in every long beat; file lengths unchanged, so no timing, reveal or video moved; the original beat audio is kept as a backup. The master was re-assembled from the trimmed beats (video untouched).
**Verified:** master audio from 75.25 s to 77.15 s is silent (-80 to -180 dBFS; was a -17 dB burst at 75.8 s); the silence between B03 and B04 is about 1.9 s (limit 2.5 s); long loudness -14.8 LUFS / -1.9 dBTP, Short -14.6 LUFS / -1.9 dBTP; every measured gate still PASS. **Rule for any re-synthesis:** run the tail-trim step after the voice synthesis and before the master assembly.

## Open items for the ear (listen first)
1. The name: "Cool-car-knee" in B01 and S02 (phonemes kˈuːlkˈɑːɹnˈiː).
2. "N P hard" and "unless P equals N P" in B08 (letters, not a word); "fifteen millionths" in B05 (medium.en hears it correctly; small.en did not); "pseudo-polynomial" in B06 and S04.
3. The loop: the Short clears and returns to "1,000" in its last 0.7 s; check it feels like a restart and not a cut.

## Not done
Hours_W33.md, the repo-folder documents (README, TOPIC-DECISION, MEASUREMENTS copies, PEDAGOGY, FRICTIONAL), the upload folder (YouTube text, captions), the Drive masters folder and MANIFEST, the Mycroft contribution; fellow branches to be re-checked just before staging.
