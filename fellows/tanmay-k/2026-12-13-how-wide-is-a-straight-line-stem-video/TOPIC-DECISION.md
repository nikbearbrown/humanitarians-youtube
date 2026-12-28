# Week 35 topic selection (2026-12-13)

**Rule:** the topic comes from a `claude-for-<topic>/<topic>` folder in `humanitarians-youtube` and is available only if no fellow (including us) has covered it. A library film that is already built is a starting point, not a reason to drop the topic.

**Pick:** `claude-for-design/kolmogorov-turbulence-spectrum` (library title "Kolmogorov Turbulence: The -5/3 Power Law Hidden in Chaos"; random draw, `random.SystemRandom`, from the six clear candidates).

## Method (read-only)
- **Pool:** 2,170 `claude-for-*/<topic>` folders. Dropped lectures, chapters, profiles, numbered series, political words and the third-party remakes (`vox-`, `youtubers-`, `medhavy-vox-`, `yt-`). Dropped any folder whose key words are used in more than 3 fellow folder names or appear in our own Week 15 to 34 notes: 604, then 60. Hand-trimmed to topics we can simulate ourselves, with no politics, finance or medical claims, no personal projects and no non-simulable proofs: **8 candidates**.
- **Draw 1, `vol3-born-validity-map`: rejected.** No fellow film, but our own Week 20 film (`a-quantum-sphere-is-never-the-size-it-looks`) measures hard-sphere scattering by partial waves on the same `ka` axis. Close enough to be a new instance of an old claim.
- **Draw 2, `prime-factorization-timer`: rejected.** Clean on the Dec 7 cache, but `likhith-r/2026-12-09-rsa-the-math-behind-the-padlock` (trial division, Pollard's rho, semiprimes, Shor's algorithm) was pushed after the cache, and `chinnasurya-v/2026-12-10-the-modulus` touches RSA.
- **Draw 3, this topic.** Checks below.

## Checks for this topic
- **Our own films, Weeks 15 to 34** (ANGLE, README, TOPIC-DECISION, READ-ALOUD, FACTCHECK files): no hit for Kolmogorov, turbulence, energy cascade or Reynolds.
- **Cached refs** (105 remote-tracking refs, `origin/main` last commit 2026-12-07): "kolmogorov" and "turbulence" appear, but none is a turbulence film. Kolmogorov hits are the Kolmogorov-Smirnov test in ML drift checks and similar; "turbulence" is boilerplate in three Suno/Midjourney pipeline files and one Medhavy component. Checked with GitHub code search on `main` (12 and 4 files).
- **Moved branches** (77 of 142 live branches differ from the cache): read through GraphQL, folder names only (2,286 folder paths). **No folder name mentions** fractal, turbulence, cascade, eddy, Kolmogorov, Rabi, Zeeman, hairy ball or uncertainty. 96 folders are dated on or after 2026-12-07; none is on fluids or turbulence. Two neighbours read and cleared: `heet-k/2026-12-10-spin-angular-momentum` (a weekly report about a Medhavy playlist) and `jainil-s/2026-12-04-ai-ten-dimensions-in-a-thousand` (embedding dimension).

## What this check did not cover
- File contents on the moved branches were only partly read: 1,520 of 3,320 blobs not already local, before the GitHub API rate limit stopped the read. That partial read found no turbulence content. The decision for the other 1,800 rests on folder names and the code search on `main`, so a film on this topic with an unrelated folder name, on a moved branch, would not be seen.
- Code search covers the default branch only.
- Media and files over 400 KB were not scanned.
- **Re-run the sweep, with a content check on moved branches, immediately before staging.**

## What the library film states (read before forming an angle)
Only the title claim: a -5/3 power law in the turbulence energy spectrum. Beats B02 to B06 are a generic slider-simulation template ("drag main slider from 0.01 to 10"); no measurement, no stated range, no equation. Nothing to restage.

## The two risks, and how the build handles them
**1. Channel safety.** The folder is a generic template with no third-party text or visuals. Our film uses none of it: own code, own data, own wording, own pictures; no third-party video, image, music or phrasing. The library title is not used as the film's title. Sources cited are papers and textbooks (Kolmogorov 1941, Frisch, Pope, Kraichnan for 2D). Check at PROOF: nothing in the ANGLE, narration or visuals comes from any other video.
**2. Physics scope.** The -5/3 law is a statement about the inertial range of homogeneous, isotropic 3D turbulence at high Reynolds number (K41), and measured exponents show small intermittency corrections. The film states claims for our own solver, on finite grids, and says once, near the end, what that does and does not show: not a wind tunnel, not weather, not a statement about any real flow, nothing claimed outside the measured range. FACTCHECK marks each sentence "model" or "textbook" with its source. 2D turbulence has a different spectrum (k^-3 for the enstrophy range); keep 2D and 3D apart.

## Angle candidates (for Tanmay to choose; none built)
**A. "How Wide Is a Straight Line?"** A power law is a claim about a range. Our own pseudo-spectral solver at several resolutions shows the -5/3 stretch is narrow and widens with Reynolds number; fit the slope inside a stated window and show where it fails. Teachable move: ask over what range a power law holds before quoting an exponent.
**B. "The Slope You Fit Depends on Where You Look."** Same spectrum, different fit windows: how far the exponent moves, with error bars. Narrowest scope; risks overlapping A.
**C. "Energy Goes Down the Stairs."** A shell model of the cascade (cheap, fast): constant flux down the scales, the slope, and the small intermittency departure from -5/3. Must be labelled a model, not Navier-Stokes. Widest scope; hardest to keep inside the public record.

Compute note: A is the heavy one (3D grids). Plan the runs with `nice`, one job at a time, and keep the grid sizes small enough not to run out of memory (the Week 34 lesson).

## Staging note (2026-12-13)
The sweep with a content check on moved branches was not re-run at staging; Tanmay decided it is not needed ("Leave it as is, not an issue"). The coverage limits listed above still stand.
