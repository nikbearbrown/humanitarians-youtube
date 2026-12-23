# FACTCHECK — skydive-terminal-velocity

| # | Claim (beat) | Verdict | Note |
|---|---|---|---|
| 1 | Jump from ~4,000 m (B00) | OK | Typical skydive exit altitude 3,000–4,500 m. |
| 2 | Stops speeding up after ~10 s (B00) | OK, approximate | ~10–12 s to reach near-terminal speed belly-to-earth. |
| 3 | Drag grows with speed; terminal when drag = weight (B01) | OK | Newton's 2nd law, net force zero. |
| 4 | Belly ~200 km/h; head-down often >250 km/h (B02) | OK | Commonly cited ~195–200 km/h and ~240–290 km/h. |
| 5 | Drag = ½ ρ v² Cd A; v_t = √(2mg / (ρ Cd A)) (B03) | OK | Verified by running `evidence/terminal_velocity.py` (output in `evidence/terminal_velocity.out.txt`). |
| 6 | 2× speed → 4× drag (B03) | OK | Script output 4.0. |
| 7 | Thinner air higher up → slightly faster fall early (B03) | OK | v_t ∝ 1/√ρ. |
| 8 | Parachute → a few m/s down (B04) | OK | Script: Cd 1.5, A 35 m² → 5.0 m/s. Illustrative values; real ram-air canopies also glide. |
| 9 | Raindrops, meteors, spacecraft (B04) | OK, simplified | Meteorites reach terminal velocity; capsules use drag + parachutes. |
| 10 | Double the area → top speed × 1/√2 ≈ 0.71 (BHTF answer) | OK | Script output 0.7071. Not stated on screen (it's the viewer's task). |

Illustrative inputs in B03 (m = 80 kg, ρ = 1.2 kg/m³, Cd·A = 0.42 / 0.252 m²) were chosen to
reproduce the narration's figures; they are labelled as code inputs, not measurements.

## Copy changes from the supplied sheet

1. **BOUT**: `ClaudeTitleOutro` → `HaiTitleOutro` (props `title`, `slug`), to keep `@HumanitariansAI`
   (author request; ClaudeTitleOutro is locked to @NikBearBrown).
2. **B03**: the formula-as-comments card (`sqrt( 2*m*g / ... )`, `v^2`) broke docs/MATH-TYPESETTING.md
   (no raw caret/ambiguous formula strings in text cards; real program source is allowed). Replaced
   with real Python that was executed; the `# ->` values are its actual output. Narration unchanged.
3. **BVDT**: `artifactLines` lengthened to full sentences (same four claims). At textScale 1.3 the
   short lines filled only 41% of the safe area (floor 55%); now 0 MAJOR. Narration unchanged.
4. **B03 (at `./art final`)**: GATE T §8.1 failed on B03 (code type below the size floor). Set
   `largeText: true` and removed two blank lines so all 11 code lines fit the card. Same code, same
   output values; the on-screen calls are the expression form of `evidence/terminal_velocity.py`'s prints.
