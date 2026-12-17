# FACTCHECK.md — hai-ai-weather

Every claim that reaches the screen or the narration. Verified 2026-09-26 against
the sources linked, which were fetched that day. Written **before** any narration
was synthesised.

Verdicts:
- **SUPPORTED (primary)** — the publisher, agency or paper says it
- **SUPPORTED (secondary)** — reliable reporting of a primary source
- **AUTHOR'S FRAMING / REASONING** — my argument, stated as such

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | While attention was on chatbots, AI changed forecasting | AUTHOR'S FRAMING | Opening line; the rest of the reel substantiates "changed" |
| B01 | ECMWF put AIFS into operation on 25 February 2025, side by side with its physics model (IFS) | SUPPORTED (primary) | [ECMWF, 25 Feb 2025 — *ECMWF's AI forecasts become operational*](https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ai-forecasts-become-operational): runs "side by side with its traditional physics-based Integrated Forecasting System (IFS)" |
| B01 | About 1,000× less energy per forecast | SUPPORTED (primary) | Same page: "a reduction of approximately 1,000 times in energy use for making a forecast". **Per forecast** — not training. The narration says "making a forecast" |
| B02 | Traditional forecasting solves the atmosphere's equations on a global grid, step by step, on a supercomputer | SUPPORTED (general) | Standard description of numerical weather prediction; consistent with the IFS page above |
| B02 | Each model needing a supercomputer and a large team | SUPPORTED (primary) | [University of Cambridge, Mar 2025](https://www.cam.ac.uk/research/news/fully-ai-driven-weather-prediction-system-could-start-revolution-in-forecasting): "many models – each requiring a supercomputer and a large support team to run" |
| B03 | GraphCast learns from the historical record instead of solving the equations | SUPPORTED (primary) | [Lam et al., Science 2023](https://www.science.org/doi/10.1126/science.adi2336) / [arXiv 2212.12794](https://arxiv.org/abs/2212.12794): "trained directly from reanalysis data" |
| B03 | A 10-day global forecast in under a minute on a single machine | SUPPORTED (primary) | [DeepMind](https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/): under a minute "on a single Google TPU v4 machine". The reel says "machine", not "chip" |
| B04 | GraphCast beat the leading deterministic system on 90% of 1,380 targets | SUPPORTED (primary) | Science 2023 abstract: outperforms "the most accurate operational deterministic systems on 90% of 1380 verification targets" (ECMWF HRES) |
| B04 | GenCast beat Europe's ensemble (ENS) on 97.2% of 1,320 targets | SUPPORTED (primary) | [Price et al., Nature, 4 Dec 2024](https://www.nature.com/articles/s41586-024-08252-9) |
| B05 | In 2025 the US National Hurricane Center worked with a DeepMind cyclone model through the season | SUPPORTED (primary) | [DeepMind, 12 Jun 2025](https://deepmind.google/blog/how-were-supporting-better-tropical-cyclone-prediction-with-ai/): partnership "to support their forecasts and warnings this cyclone season"; the NHC report below confirms forecasters used it |
| B05 | For Hurricane Humberto, it was the best track model from 12 to 48 hours | SUPPORTED (primary) | [NHC Tropical Cyclone Report, Hurricane Humberto (AL082025)](https://www.nhc.noaa.gov/data/tcr/AL082025_Humberto.pdf): "The Google DeepMind Ensemble Mean (GDMI) was the best performing track model from 12–48 h" |
| B06 | For the same storm, the physics-based GFS was generally best from 60 to 120 hours | SUPPORTED (primary) | Same sentence continues: "and the GFS model (GFSI) was generally the best performing model from 60–120 h" |
| B06 | The AI forecast was sometimes not ready early enough for forecasters to use | SUPPORTED (primary) | Same report: "the GDMI model was sometimes not available early enough to be utilized by NHC forecasters" |
| B06 | These systems run alongside physics, not instead of it | SUPPORTED (primary) | ECMWF runs AIFS side by side with IFS (B01 row) |
| B07 | Most AI weather models train on reanalysis — observations combined with physics models | SUPPORTED (primary + general) | GraphCast is "trained directly from reanalysis data" (B03 row); reanalysis is by definition observations assimilated into a physics model |
| B07 | In 2025, Cambridge's Aardvark: raw observations in, forecast out, in minutes on a desktop | SUPPORTED (primary) | [Allen et al., Nature 2025](https://www.nature.com/articles/s41586-025-08897-0): the first end-to-end system "with no input from conventional NWP"; Cambridge release: forecasts "can now be produced in minutes on a desktop computer" |
| B08 | In 2025, 60% of countries reported a multi-hazard early warning system; 43% of small island developing states | SUPPORTED (primary) | [WMO, 12 Nov 2025](https://public.wmo.int/news/media-centre/early-warning-systems-reach-new-heights-critical-gaps-jeopardize-global-progress): "119 countries, or 60% of all countries"; small island states "only 43%" |
| B08 | Aardvark's team says it could transform prediction in developing countries | SUPPORTED (primary) | Cambridge release: "the potential to transform weather prediction in developing countries where access to the expertise and computational resources … is not typically available". Attributed to the team, as a potential |
| B09 | A forecast that costs far less to run | SUPPORTED | ECMWF energy figure (B01) and Aardvark compute (B07). "To run" — not to develop |
| B09 | Whether it reaches people is not a modelling question | AUTHOR'S REASONING | The reel's closing argument |
| B10 | Narration is an AI voice (Kokoro) | SUPPORTED | Build fact |

## Cut, and why

| Considered | Why it is not in the reel |
|---|---|
| "One-third of the world is not covered by early warnings" | A 2022 launch-era figure. The WMO's Nov 2025 report does not restate it; the reel uses the 2025 country figures instead |
| "DeepMind: 165 nautical miles vs 360 for GFS at 5 days" | From a secondary newsletter, season-wide. The reel uses the NHC's own storm report, which is more modest and primary |
| "140 km closer than ENS at 5 days" | DeepMind's own evaluation on past storms. Not independent |
| "AI beat the NHC's official forecast" | NHC's seasonal verification (via secondary reporting) says GDMI "slightly outperformed" official track forecasts at 12–72 h in the Atlantic. Too qualified to headline; not used |
| "Trained on decades of data" | The GraphCast abstract does not give the span |
| Ocean emulators "1,000 years of climate per day on one GPU" | Could not trace to a primary source |
