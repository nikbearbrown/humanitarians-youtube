# SOURCES — How Vinyl Records Store Sound

Full notes, confidence levels and the "don't say" items: `week-15/_research/facts-vinyl.md`. Checked 2026-12-03.
No person is named here, in the narration or on screen (fellows-repo rule); organisations (RIAA, Columbia, Westrex)
are named only where a source needs it, and only RIAA is named in the video.

## The groove

- Library of Congress, "Inside the archival box: the first long-playing disc" (2019): an LP side holds one
  continuous spiral groove; Columbia's 33⅓ rpm LP, 1948.
  <https://blogs.loc.gov/now-see-hear/2019/04/inside-the-archival-box-the-first-long-playing-disc/>. B01, B06.
- Wikipedia, "Phonograph record": up to about 260 grooves per inch on vinyl (the simulation's average spacing, 129 µm,
  is about 198 per inch, inside that); sideways motion carries L+R and up-and-down L−R; "200–210 mm per second" at
  the end of a side. <https://en.wikipedia.org/wiki/Phonograph_record>. B01, B02, B06.
- Sound On Sound, "Q. Why is vinyl not the best medium?": inner grooves are slower, slopes steeper, and short
  wavelengths "approach the grain size of the vinyl"; digital is measurably better.
  <https://www.soundonsound.com/sound-advice/q-why-vinyl-not-best-medium>. B06, B07; why the film never says vinyl
  is better than CD.
- Engineering commentary on tracing distortion (a rounded stylus cannot exactly follow a groove cut by a sharp
  chisel; fact sheet §4, MED): why B01 says the needle "traces" the wiggle, not that it "follows every bump"
  (FACTCHECK row 8). Background; not stated.

## Stereo

- PS Audio, "50 ways to read a record, part 5": one groove "cut at +/- 45 degrees", one channel on each 45° axis.
  <https://psaudio.com/article/50-ways-to-read-a-record-part-5/>. B02.
- The Westrex 45/45 paper, Proc. IRE 1958 (DOI 10.1109/JRPROC.1958.286745): the sum-and-difference result behind B02's
  "side to side … what both speakers share; up and down … the difference". B02.
- Audio, March 1975, on the Westrex system: the one-wall-per-channel picture is "the wrong idea".
  <https://gammaelectronics.xyz/audio_03-1975_westrex.html>. Why B02 never says each wall is a channel. Background;
  not stated.
- microgroove.jp, "Stereo LP: RIAA or not?": the 45/45 standard's dates and stereo LPs on sale in 1958.
  <https://microgroove.jp/history-of-phono-eq-curves/en/FAQ/stereo-lp-riaa-or-not/>. Background; not stated (the
  first stereo record's date is disputed, so the film gives none).
- Tufts Now, "Does music sound better on vinyl records or CDs?" (2016), and Masterdisk (below): bass in one channel
  "can push the needle out of the groove", so engineers keep low bass centred.
  <https://now.tufts.edu/2016/07/11/does-music-sound-better-vinyl-records-cds>. B02.

## Side length and bass

- Masterdisk, "Q&A: how to balance the side times for vinyl": "Don't go over 20 mins" (18–22 minutes typical); more
  bass "will use more disk space". <https://www.masterdisk.com/post/q-a-how-to-balance-the-side-times-for-vinyl>.
  B01 (the simulation's 20-minute side), B02, B03.
- microgroove.jp, "All-analog cutting vs digital delay line" (2024): lathes use variable pitch, so a real side's
  groove length differs from the simulation's uniform spiral.
  <https://microgroove.jp/2024/04/vinyl-all-analog-cutting-vs-digital-delay-line-en/>. Background; not stated (why
  B01 says "in my simulation").

## The RIAA curve

- microgroove.jp, "What is RIAA?": the RIAA characteristic was approved on 29 Jan 1954; time constants 3180, 318 and
  75 µs. <https://microgroove.jp/history-of-phono-eq-curves/en/FAQ/what-is-riaa/>. B03.
- Wikipedia, "RIAA equalization": bass cut and treble boosted when cutting, the exact inverse on playback; the bass
  cut permits "greater recording times (by decreasing the mean width of each groove)"; turning the treble down on
  playback turns down "high-frequency noise such as hiss and clicks"; the changeover date "is difficult to
  determine"; the 7950 µs rumble pole is a later IEC amendment, not RIAA.
  <https://en.wikipedia.org/wiki/RIAA_equalization>. B03, B04.
- HiFi Hub, "What is RIAA equalization", and musicdsp, "Digital RIAA equalization filter coefficients": about −19.3 dB
  at 20 Hz and +19.6 dB at 20 kHz on the cutting curve, against 1 kHz; the run computes −19.27 and +19.62 from the
  time constants. <https://hifihub.ai/articles/what-is-riaa-equalization>,
  <https://musicdsp.readthedocs.io/en/latest/Filters/122-digital-riaa-equalization-filter-coefficients.html>. B03,
  B04.

## The inner grooves

- Standards table (secondary; IEC 98, RIAA and DIN values): outermost recorded diameter 11.5 in (radius about 146 mm),
  RIAA-1963 minimum inner diameter 4¾ in (radius about 60.3 mm).
  <https://www7a.biglobe.ne.jp/yosh/standards_table.htm> (MED: IEC 60098 itself is paywalled). B01, B06.
- Speeds and wavelengths are computed from those radii at 33⅓ rpm (v = 2πr × 33⅓/60), matching Wikipedia's figure
  for the end of a side (above). B06.

## Noise and care

- Tufts Now (above): an LP manages "about 70 decibels" of dynamic range; "Dust particles in the grooves of an LP cause
  crackles and ticks". B05 (the simulation's 32.8 dB signal-to-noise is far noisier than a real record, which is why
  B05 says so), B07.
- Not used: the vinyl revival and sales figures (fact sheet §6), the 45 rpm single (§2).

## Evidence and tools

- `vinyl.py`, `mix_listen.py`, `build_hf.py`, `author_sheet.py`, `hyperframes/scenes/` and `evidence/` in this
  folder; the shared week kit in `week-15/_kit/` (`hfkit.py`, `hfparts.py`, `kit3.js`, `author.py`, `add_qc.py`,
  `inkfloor.py`, `vertical_strings.py`); `week-15/run_audio.sh`, `snap.sh`, `render_hf.sh`, `hfgate.py`.
- three.js 0.187.0 (MIT licence), shipped in `hyperframes/assets/` (`three.module.min.js`, `three.core.min.js`,
  `three-LICENSE.txt`); vendored for the week in `week-15/_vendor`.
- HyperFrames 0.8.43 (HTML rendered to video, GSAP timeline); Kokoro `af_bella` for the narration; Source Serif 4 and
  Inter for type; NumPy and SciPy for the simulation.
