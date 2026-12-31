# Quality control

Automated technical QC PASS; sampled visual review recorded separately; final human audiovisual approval pending.

Python assertions and TypeScript checks were executed during production. Final media validation includes streams, dimensions, frame counts, duration, decode, loudness/peaks, source/export audio correlation, sentence audibility, sampled motion, typography and representative-frame inspection. Detailed results are recorded only after execution. Continuous human playback and real-pilot recomputation remain unverified.

[Executed media results](QC-RESULTS.json).

Final validation completed December 30, 2026. All eight scenes were sampled at two interior times per format, plus beginning/end frames. The pixel gate is heuristic; manual sampled review caught and corrected the Week 15 STEM portrait label spacing. Full continuous human listening/viewing remains pending.

Additional final checks: no black intervals detected by ffmpeg blackdetect (minimum 0.05 s, pixel threshold 0.05); first, one-second, penultimate-second and final frames inspected. Caption text exactly covers the narration script in order, with non-overlapping timed cues bounded by the export duration. AAC streams and source hashes reconfirmed.
