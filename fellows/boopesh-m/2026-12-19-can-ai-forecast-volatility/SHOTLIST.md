# SHOTLIST — Can AI Forecast Volatility? (16:9, 3840×2160)

**Week covered:** 13–19 Dec 2026
**Built:** 18–19 Dec 2026

Typed work order. Every slot is generated (Remotion or Manim). There are no pantry or human media slots.
Measured narration (16:9, Kokoro am_onyx, speed 1.0): B00 9.89 s, B10 11.42, B20 15.41, B30 17.14, B40 18.77,
B50 13.99, B60 14.21, B70 20.66, B80 13.44, B90 6.77. Total 141.70 s.

| Beat | Act | Lane | Source / slot | What the viewer watches |
|---|---|---|---|---|
| B00 | INTRO | Remotion `ClaudeComposerAsk` → media/B00.mp4 | greeting "Hi, Boopesh", topic "Irreducibly Human", folder chip @HumanitariansAI, model "Claude" | the ask types in ("Can a model forecast how much prices will move tomorrow, even if it can't call the direction?"), then three result lines land |
| B10 | OVERVIEW | Remotion `BrutalistHesitantWriter` → media/B10.mp4 | one line + one correction: "Forecast which way prices move." → "Forecast how much prices move." | "which way" turns accent and is replaced; three cards (direction · size · the test) |
| B20 | THE DATA | Manim `B20_Data` → manim/B20.mp4 | results.json params, main.example | 250 test days of synthetic returns as teal spikes; ±2 × true volatility band in accent; cards "GARCH(1,1) market, ~1% a day" and "True volatility, known every day"; timeline train 10 years / test 10 years; SYNTHETIC MARKET tag |
| B30 | DIRECTION VS SIZE | Manim `B30_DirectionSize` → manim/B30.mp4 | main.direction, main.acf_returns, main.acf_size | left: "49.6% right" bar against the coin-flip line and the 48–52% band; right: correlation with 1–20 days later, returns (≈0) vs size of the move (0.09–0.16) |
| B40 | THREE FORECASTS | Manim `B40_Forecasts` → manim/B40.mp4 | main.fit, main.garch_implied_weights; assets/garch-formula-ink.svg | three cards (20-day average · GARCH fitted by maximum likelihood · learned ridge); the GARCH formula and its plain reading; weight on the move k days back: flat, slow GARCH fade, small ridge bars |
| B50 | THE SCORE | Manim `B50_Score` → manim/B50.mp4 | main.example, main.scores | one stormy stretch: true volatility (ink), 20-day (ghost), GARCH (teal, on the truth), ridge (accent, too low in the storm); bars: error cut 54% / 89% / 35% |
| B60 | 200 MARKETS | Manim `B60_Markets` → manim/B60.mp4 | markets_train10.summary | two grids of 200 squares: learned beats 20-day average 127; learned beats GARCH 0; "built by GARCH, so GARCH has home advantage" chip |
| B70 | TAKEAWAY (dark) | Manim `B70_Takeaway` → manim/B70.mp4 | main.scores (vs realised) | "Size, yes. Direction, no."; honest limits card; scored on squared returns the cuts are 4.8% / 6.6% / 4.4%; read-more lines Engle (1982), Bollerslev (1986) |
| B80 | YOUR TURN | Remotion `ClaudeComposerAsk` → media/B80.mp4 | greeting "Your turn." | the suggested prompt types into the composer and holds while it is explained |
| B90 | OUTRO | Manim `B90_Outro` → manim/B90.mp4 | assets/hai-logo-1-ink.png | title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits, narration, data and ideas lines |
