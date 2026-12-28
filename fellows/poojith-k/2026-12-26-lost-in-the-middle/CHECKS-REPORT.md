# Delivery checks · Lost in the middle

| Layout | Typography | Final visual | Delivery format | Loudness and true peak | Caption timing | Native dimensions, frame rate and frame clock |
| --- | --- | --- | --- | --- | --- | --- |
| Landscape | Pass | Pass | Pass | Pass | Pass | Pass |
| Vertical | Pass | Pass | Pass | Pass | Pass | Pass |

| Layout | Resolution | FPS | Frames | Duration | LUFS integrated | True peak (dBTP) | Longest silence | Whisper groups |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Landscape | 3840 × 2160 | 24 | 2256 | 1:34.000 | -23.45 | -3.12 | 4.709 s (1:29.307–1:34.016) | 4 |
| Vertical | 2160 × 3840 | 24 | 2256 | 1:34.000 | -23.45 | -3.12 | 4.709 s (1:29.307–1:34.016) | 4 |

## Visual checks

Each version has 2,256 decoded frames and zero failed frame comparisons. The automated comparison used reduced-resolution luminance in scene order. A separate check covered the channel title at the foot of the landscape opener. Native samples were inspected for text, placement, week labels and the three-line credit.

The style checker suggested the standard landscape opener for the vertical layout and the stock outro for both versions. These were advisories. The vertical opener and the episode’s three-line credit follow the weekly format.

## Audio and captions

Both versions have the same audio packets. The timed captions match the approved narration. The final three seconds of decoded audio have a sample peak of zero. The longest silence includes the pause before the credit and the credit itself. Its end time uses decoded AAC samples, including the padding at the end of the last audio packet.

Whisper large-v3 transcribed each export independently without a script prompt. The table shows the original spelling of flagged words. The comparison normalizes punctuation, capitalization and equivalent ways of writing numbers. Each spoken beat and its speech-bearing intervals were also compared with the local recordings.

| Layout | Time | Beat | Approved script | Whisper |
| --- | --- | --- | --- | --- |
| Landscape | 0:24.200–0:24.840 | B01GATE | eleven fifty | 11.50 |
| Landscape | 0:27.020–0:27.240 | B01GATE | — | still |
| Landscape | 0:31.900–0:32.580 | B02ANSWER | eleven fifty | 11.50 |
| Landscape | 0:56.520–0:57.100 | B04STUDY | coauthors | co-authors |
| Vertical | 0:24.200–0:24.840 | B01GATE | eleven fifty | 11.50 |
| Vertical | 0:27.020–0:27.240 | B01GATE | — | still |
| Vertical | 0:31.900–0:32.580 | B02ANSWER | eleven fifty | 11.50 |
| Vertical | 0:56.520–0:57.100 | B04STUDY | coauthors | co-authors |

The audio says “eleven fifty” twice. Whisper wrote “11.50” both times and hyphenated “co-authors.” It also transcribed “still” twice in the truck question. The recording says it once. No spoken correction was needed.
