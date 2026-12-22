# Fact check — How Shazam Finds a Song (script v1)

| Beat | Claim | Status | Source |
|---|---|---|---|
| B01 | Shazam names a song from a few seconds in a noisy place by matching a fingerprint | ✅ | Wang 2003 ("short segment of music captured through a cellphone microphone in the presence of … noise") |
| B01 | Shazam is owned by Apple (Apple mark on screen) | ✅ | Apple Newsroom, 24 Sep 2018 |
| B02 | A spectrogram shows time left to right, pitch bottom to top, brightness = loudness | ✅ | standard; Wang Fig. 1A; the picture is the demo's real STFT |
| B03 | It keeps only the loudest points, a few each second; Shazam's paper calls this a constellation map | ✅ | Wang 2003 §2.1 ("constellation maps"); the demo keeps the strongest 8 per second. Wording changed from "Shazam's inventor" because no source calls Wang the inventor |
| B04 | Pairs of points become codes: first pitch, second pitch, time between | ✅ | Wang 2003 §2.2 |
| B05 | The loudest notes usually stay loudest in noise, so many stars survive | ✅ measured | Wang 2003 §3.1; demo: 24 of 31 peaks survive at SNR 0 dB |
| B06 | Wrong-song hits scatter; right-song hits line up at the same moment | ✅ measured | Wang 2003 §2.3 (diagonal, offset histogram); the dots on screen are the demo's real hits. Ode to Joy repeats its first half, so its hits form two parallel lines |
| B07 | 4 tunes → about 1,600 codes; 4 s clip → 119 hits lined up; next best 3 | ✅ measured | demo: 1,631 codes; clean clip 119 vs 3 |
| B08 | Noise as loud as the music: 38 to 4; louder: 26 to 1; tune not in database: 2 hits, no match | ✅ measured | demo: SNR 0 dB, −6 dB; Mary Had a Little Lamb 2 vs 1. Decision rule (≥10 and ≥3× runner-up) is the demo's own |
| B09 | Matches one exact recording; a higher, faster "cover" got 4 hits, no match; humming won't work | ✅ measured + source | demo cover: 4 vs 0; Wang: "not expected to generalize to live recordings", sensitive to the version |

**Simplifications:**
- The tunes are synthesized in code, and the screen says so.
- Shazam's real system uses millions of tracks and its own settings.
- The video doesn't claim where in the song the clip was found, because of the repeat.
