# FACTCHECK.md — hai-data-center-power

Every claim that reaches the screen or the narration. Verified 2026-11-10 against the PDFs of both
sources, fetched that day and read as text (`pdftotext -layout`); quotes below are from them. Page
numbers are the reports' own printed page numbers.

Verdicts: **SUPPORTED (primary)** · **ARITHMETIC** · **AUTHOR'S FRAMING / ILLUSTRATION**.

Primary sources:

- **LBNL** — [Shehabi, Smith, Hubbard, Newkirk, Lei, Siddik, Holecek, Koomey, Masanet & Sartor,
  *2024 United States Data Center Energy Usage Report*, LBNL-2001637](https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report),
  Lawrence Berkeley National Laboratory, December 2024 (report to Congress under the Energy Act of 2020).
  PDF: `eta-publications.lbl.gov/sites/default/files/2024-12/us_data_center_energy_usage_report_lbnl-2001637.pdf`.
- **IEA** — [International Energy Agency, *Energy and AI* (World Energy Outlook Special Report)](https://www.iea.org/reports/energy-and-ai),
  April 2025, CC BY 4.0. iea.org blocks scripted downloads; the PDF read is the IEA file (Author:
  International Energy Agency, created 9 Apr 2025, 304 pp.) as mirrored by the European Commission's
  BUILD UP portal.

**Keeping the years straight.** LBNL's 176 TWh is the **United States, 2023**. IEA's ~180 TWh is the
**United States, 2024**. IEA's ~415 TWh is the **world, 2024**. LBNL's range is **2028**; IEA's
cases are **2030**. Every number on screen carries its year and its source.

**"Measured" vs "estimated".** Both reports say their historical figures are modelled, not metered
(B04). The reel therefore says *estimated* for the past and *projected* for the future, and the
subtitle is "Estimated vs Projected".

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | Headlines often give one big number; the reports behind them are more careful | AUTHOR'S FRAMING | Our setup; no news coverage is quoted |
| B01 | Berkeley Lab on the United States, December 2024 | SUPPORTED (primary) | LBNL cover: "LBNL-2001637… December 2024"; Executive Summary (p. 6): "This report, designed to meet that Congressional request, estimates historical data center electricity consumption back to 2014… and provides a scenario range of future demand out to 2028" |
| B01 | The International Energy Agency on the world, April 2025 | SUPPORTED (primary) | IEA cover / PDF metadata, created 9 Apr 2025; Ch. 2 (p. 63) "Global results" |
| B02 | 2014–2016: about 60 TWh a year, nearly flat (minimal growth since about 2010) | SUPPORTED (primary) | LBNL Exec. Summary (p. 6): "U.S. data center annual energy use remained stable between 2014–2016 at about 60 TWh, continuing a minimal growth trend observed since about 2010." Same in §5 (p. 51) |
| B02 | Held flat by efficiency — better cooling, busier servers | SUPPORTED (primary) | LBNL Exec. Summary (p. 7): "efficiency improvements that allowed data center electricity use to remain nearly constant at a time when the data center industry grew significantly… improved cooling and power management, increased server utilization rates, increased computational efficiencies, and reduced server idle power" |
| B03 | From 2017, AI servers began to add up; 2018: ~76 TWh (on screen) | SUPPORTED (primary) | LBNL Exec. Summary (p. 6): "In 2017, the overall server installed base started growing and Graphic Processing Unit (GPU)-accelerated servers for artificial intelligence (AI) became a significant enough portion of the data center server stock that total data center electricity use began to increase again, such that by 2018 data centers consumed about 76 TWh, representing 1.9%" |
| B03 | 2023: about 176 TWh = 4.4% of US electricity | SUPPORTED (primary) | LBNL Exec. Summary (p. 7): "reaching 176 TWh by 2023, representing 4.4% of total U.S. electricity consumption." Same in §5 "Total Electricity Use" (p. 51), Figure ES-1 / 5.5 |
| B04 | It is an estimate built up from installed equipment | SUPPORTED (primary) | LBNL Exec. Summary (pp. 7–8): "The estimates in this report are based on a 'bottom-up' energy use model that calculates total electricity use from an installed base of data center equipment"; total includes "servers, storage, network equipment, and infrastructure" (p. 6) |
| B04 | Operators mostly don't report their use | SUPPORTED (primary) | IEA Ch. 2 (p. 61): "companies operating in the sector, including hyperscale and colocation providers, largely do not report their data centre electricity consumption specifically." LBNL (p. 8): "The lack of direct energy data available… limits the analysis in this report" |
| B04 | IEA: past figures are "modelled estimates, not measured data" | SUPPORTED (primary) | IEA Ch. 2 (p. 61): "all historical data regarding global data centre electricity consumption are modelled estimates, not measured data, and the range of estimates is wide (Figure 2.9)." Narration says "modeled" (US spelling, same word) |
| B05 | 2028: about 325–580 TWh = 6.7% to 12.0% of forecast US electricity | SUPPORTED (primary) | LBNL Exec. Summary (p. 7): "a range of total data center energy estimates, with the low and high end of roughly 325 and 580 TWh in 2028… This annual energy use also represents 6.7% to 12.0% of total U.S. electricity consumption forecasted for 2028." Same in §5 (p. 51) |
| B06 | The range depends on AI chips shipped, how hard and how long they run, and cooling | SUPPORTED (primary) | LBNL §2 "Historical Best Estimates and Future Scenarios" (p. 17): "The scenarios are based on possible variations in future accelerator shipments, the operational time for AI servers, the operational power draw of AI servers, and the efficiency of specific data center cooling systems." Exec. Summary (p. 7): "the assumed number of GPUs shipped each year… how much computational power, and how often AI hardware… is used… cooling system selection type and efficiency" |
| B06 | The high end is almost twice the low | ARITHMETIC | 580 ÷ 325 = 1.78 |
| B07 | World, 2024: around 415 TWh, about 1.5% of all electricity | SUPPORTED (primary) | IEA Exec. Summary (p. 14): "Data centres accounted for around 1.5% of the world's electricity consumption in 2024, or 415 terawatt-hours (TWh)." Ch. 2 Summary (p. 49): "estimated to amount to around 415 terawatt hours (TWh), or about 1.5% of global electricity consumption in 2024" |
| B07 | United States, 2024 (IEA): about 180 TWh | SUPPORTED (primary) | IEA Ch. 2 (p. 57): "Data centres accounted for around 180 TWh of electricity consumption in 2024 in the United States, nearly 45% of the global total and more than 4% of US electricity consumption from all sources (Figure 2.6)." On screen beside LBNL's 176 TWh (2023) — different year, different study |
| B08 | 2030 base case: about 945 TWh, more than double | SUPPORTED (primary) | IEA Exec. Summary (p. 14): "Data centre electricity consumption is set to more than double to around 945 TWh by 2030." Ch. 2 (p. 63): "just under 3% of total global electricity consumption in 2030" |
| B08 | Other cases (AI uptake, efficiency, bottlenecks): ~670 to over 1,260 TWh; High Efficiency ~800 | SUPPORTED (primary) | IEA Ch. 2 Summary (p. 49): "Three sensitivity cases (Lift-Off, High Efficiency and Headwinds) capture uncertainties in efficiency improvements in hardware and software, AI uptake and energy sector bottlenecks… The Lift-Off Case… consumption reaches over 1 260 TWh by 2030. The High Efficiency Case… around 800 TWh by 2030. In the Headwinds Case, it reaches around 670 TWh." |
| B09 | Berkeley's 2016 report expected flat use through 2020 and didn't capture the rise of AI | SUPPORTED (primary) | LBNL §5 "Comparison to Previous Report" (p. 54): "The 'Current Trends' scenario in the 2016 report displayed a future where data center electricity use remained constant through 2020. Additional efficiency scenarios showed the potential for electricity use of the industry to decrease… The scenarios in the 2016 report did not capture the rise of AI" |
| B09 | Today's estimates for those years are higher than all its scenarios | SUPPORTED (primary) | LBNL (p. 54): "the current study estimates historical electricity use for 2018-2020 that is higher than any of the 2016 report scenario results" (Figure 5.8) |
| B10 | Past figures are estimates, future ones are ranges; ask which end and which year | AUTHOR'S FRAMING | Summary of B04–B09; the habit is ours, not the reports' |
| — | Timeline, bands, levers, bars | ILLUSTRATION | Shapes; bar heights follow the numbers above |

## Cut, and why

- **"Measured" for 2023 or 2024.** Both reports say their historical numbers are modelled (B04), so
  the reel never calls them measured — the subtitle says "Estimated vs Projected".
- **Water.** LBNL does give direct water use (p. 56, Figure 5.9: 21.2 billion litres in 2014, 66 billion in
  2023). Accurate and primary, but a second resource needs its own reel; the angle here is
  electricity and how projections are built.
- **IEA's 2035 range.** The Executive Summary says "700 to 1 700 TWh" (p. 15) and the Chapter 2
  summary says "700 TWh to 1 720 TWh" (p. 49). Small, but the reel stops at 2030 rather than pick one.
- **74–132 GW.** LBNL converts the 2028 range to power demand assuming 50% utilisation (p. 7) —
  another unit and an extra assumption; cut for clarity.
- **"Tripling."** LBNL's conclusion (p. 66) mentions "an approximate tripling of energy use by 2024";
  the reel uses the specific figures instead.
- **US share of IEA's world total (45%), China, Europe, "more than Japan".** True in IEA (p. 14), but
  more numbers than 100 seconds can hold.
- **"About 1% in 2005."** IEA Spotlight (p. 68): share "only increased from 1% in 2005 to 1.5% in
  2024" — dropped with the global history to keep one historical arc (the US one).
- **News headlines.** None quoted; B00 describes the pattern without naming outlets or figures.
- **Any claim that data centers are "too much" or "fine".** Describe, don't advocate.
