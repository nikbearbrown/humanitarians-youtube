# Sources — How Shazam Finds a Song

Checked 2026-12-12 (the text of each source was read).

1. Avery Li-Chun Wang (Shazam Entertainment), "An Industrial-Strength Audio Search Algorithm", ISMIR 2003: https://www.ee.columbia.edu/~dpwe/papers/Wang03-shazam.pdf. It covers:
   - spectrogram peaks called "constellation maps"
   - anchor points paired with points in a target zone, "yielding two frequency components plus the time difference"
   - a match is "a diagonal line within the scatterplot", found as a peak in a histogram of time offsets
   - the method is "noise and distortion resistant"
   - "It is not expected to generalize to live recordings", and it is "very sensitive to which particular version of a track has been sampled"
2. Apple Newsroom, "Apple acquires Shazam", 24 September 2018: https://www.apple.com/newsroom/2018/09/apple-acquires-shazam-offering-more-ways-to-discover-and-enjoy-music/ ("completed its acquisition of Shazam").
3. Wikipedia, "Shazam (music app)": https://en.wikipedia.org/wiki/Shazam_(music_app). Lists Avery Wang among the 1999 founders.
4. Traditional tunes in the demo are all public domain: Twinkle Twinkle Little Star, Ode to Joy (Beethoven melody), Frère Jacques, Row Row Row Your Boat, Mary Had a Little Lamb.
5. My own experiment: `demo/fingerprint_demo.py`, output in `demo/fingerprint_output.json`. It uses numpy and scipy (STFT, maximum filter).
