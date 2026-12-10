# CHECKS-REPORT — backfill-why-you-dont-see-competitor-ads

7 content beats, all visual (no HOLD cards). Beat lint, frame QC and type-lock gates (GATE L/V/T) belong to the brutalist.art/Remotion toolkit and were **not run** for this build.

What was checked instead
- Both exports probed with ffprobe: H.264 + AAC, 3840×2160 and 2160×3840, 133.8 s.
- Contact sheets (one frame per 9 s) reviewed for overflow, clipping and chip placement in both formats.
- 4K caveat: frames are laid out at 1080p and upscaled 2x with Lanczos, so edges are slightly softer than a native 4K render.
- Not done: end-to-end listen of the narration; formal contrast/min-size checks.

Teaching arc: hook → framework/definition → worked example → advice → bookend closing line. No statistics (FACTCHECK.md).
