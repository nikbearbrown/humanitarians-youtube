# Production notes

This revision shortens only the results conclusion and updates the RL-interface verification. The 108-episode claim compares cumulative episode reward with the exact scored coverage; it does not claim every individual reward is final coverage.

Only B02RESULTS and B06RL were re-narrated with human voice approval: local Kokoro bm_fable, British English, speed 1, no playback-tempo change. All other narrated beat assets remain byte-identical. Changed scenes were rendered serially in each independently composed native 4K aspect at 24 fps. Unchanged scenes retain source/clip proof. Adapter smoke-test material is absent from the video.

| Aspect | Native resolution | FPS | Video duration | LUFS integrated | True peak | Longest decoded silence | Audio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Landscape | 3840 × 2160 | 24 | 2:13.250 | -23.60 | -4.24 dBTP | 4.426 s (2:08.843–2:13.269) | AAC 48 kHz stereo |
| Portrait | 2160 × 3840 | 24 | 2:13.250 | -23.60 | -4.24 dBTP | 4.426 s (2:08.843–2:13.269) | AAC 48 kHz stereo |

Independent local Whisper large-v3 checked the exact final masters without an expected-text prompt (landscape: 2 mismatch group(s); portrait: 2 mismatch group(s)). Every raw mismatch group is listed with its timestamp. Numeric formatting is normalized; names and wording remain literal. Only words fully inside the independently decoded silent credit are excluded. Completed-media human review remains pending.

| Layout | Time | Beat | Script | Whisper |
| --- | --- | --- | --- | --- |
| Landscape | 0:30.060–0:30.700 | B02RESULTS | preregistered | pre registered |
| Landscape | 1:45.080–1:45.420 | B06RL | matched | match |
| Portrait | 0:30.060–0:30.700 | B02RESULTS | preregistered | pre registered |
| Portrait | 1:45.080–1:45.420 | B06RL | matched | match |

The three-line credit stays fully visible for three seconds of decoded digital silence. Source narration and card words match the rendered stages. No commit, push, merge, upload or public notification is part of this revision.


## 2026-11-29 — Visual consistency and credits

This visual-only revision preserves all narration words, audio assets, clocks and the existing human voice approval. The three credit lines have no trailing separator dots. Landscape B06 uses the same stock card renderer as neighbouring beats; portrait card geometry is unchanged.

| Aspect | Native resolution | FPS | Video duration | LUFS integrated | True peak | Longest decoded silence | Audio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Landscape | 3840 × 2160 | 24 | 2:13.250 | -23.60 | -4.24 dBTP | 4.426 s (2:08.843–2:13.269) | AAC 48 kHz stereo |
| Portrait | 2160 × 3840 | 24 | 2:13.250 | -23.60 | -4.24 dBTP | 4.426 s (2:08.843–2:13.269) | AAC 48 kHz stereo |

Existing independent, unprompted Whisper large-v3 words were rebound to these visual-only masters after exact encoded-audio identity and unchanged narration/frame-clock proof. No new inference or narration was run. landscape: 2 difference group(s); portrait: 2 difference group(s). Numeric formatting is normalized; names and words remain literal. Raw differences remain for human listening. Only words wholly inside the verified digitally silent credit are excluded. Completed-media human review remains pending.

| Layout | Time | Beat | Script | Whisper |
| --- | --- | --- | --- | --- |
| Landscape | 0:30.060–0:30.700 | B02RESULTS | preregistered | pre registered |
| Landscape | 1:45.080–1:45.420 | B06RL | matched | match |
| Portrait | 0:30.060–0:30.700 | B02RESULTS | preregistered | pre registered |
| Portrait | 1:45.080–1:45.420 | B06RL | matched | match |
