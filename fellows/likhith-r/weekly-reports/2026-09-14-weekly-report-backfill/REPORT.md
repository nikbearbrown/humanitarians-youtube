# Weekly Report — Backfill: September 14 – 20, 2026

**Backfill.** Posted in the week of December 7, 2026, covering work done September 14 – 20, 2026. Written from that week's [hours record](../../weekly-hours/2026-09-14-weekly-hours.md) and the work folders it links.

**Name:** Likhith R.  
**Team / project:** YouTube team · Brutalist  
**Project manager:** Sanjana R.  
**Hours:** 21 · [weekly-hours/2026-09-14-weekly-hours.md](../../weekly-hours/2026-09-14-weekly-hours.md)  
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two explainer videos** (21 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *How KV Caching Speeds Up LLMs* and *Mixture of Experts*.

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| How KV Caching Speeds Up LLMs | 10 | [16:9](https://drive.google.com/file/d/1Xy6othbPhBSzyHP9TeK2ntNN0AoTNo9M/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1_I2KVjicjc6NRAZ-hIXaMgNZOM3OIAPM/view?usp=sharing) | [2026-09-17-how-kv-caching-speeds-up-llms/](../../2026-09-17-how-kv-caching-speeds-up-llms/) | [Fact-check](../../2026-09-17-how-kv-caching-speeds-up-llms/FACTCHECK.md) (signed off) · [Sources](../../2026-09-17-how-kv-caching-speeds-up-llms/SOURCES.md) · [Evidence](../../2026-09-17-how-kv-caching-speeds-up-llms/evidence/) · [Script](../../2026-09-17-how-kv-caching-speeds-up-llms/SCRIPT.md) · [Build log](../../2026-09-17-how-kv-caching-speeds-up-llms/BUILD-LOG.md) · [Frictional log](../../2026-09-17-how-kv-caching-speeds-up-llms/FRICTIONAL.md) |
| Mixture of Experts | 11 | [16:9](https://drive.google.com/file/d/146cSoc_6OaWLajMeMQ5mjK7P8hXikI7_/view?usp=sharing) · [9:16](https://drive.google.com/file/d/120-Qra8qRX85nIsqNY9kqXlF1TjkWODs/view?usp=sharing) | [2026-09-18-mixture-of-experts/](../../2026-09-18-mixture-of-experts/) | [Fact-check](../../2026-09-18-mixture-of-experts/FACTCHECK.md) (signed off) · [Sources](../../2026-09-18-mixture-of-experts/SOURCES.md) · [Script](../../2026-09-18-mixture-of-experts/SCRIPT.md) · [Build log](../../2026-09-18-mixture-of-experts/BUILD-LOG.md) · [Frictional log](../../2026-09-18-mixture-of-experts/FRICTIONAL.md) |

- **How KV Caching Speeds Up LLMs.** A 60-second explainer on the KV cache: each new token reuses the stored keys and values of earlier tokens instead of recomputing them, which is why text streams quickly after the first word, and why long contexts cost memory. Sources: Vaswani et al. (2017), Pope et al. (2022), Touvron et al. (2023).
- **Mixture of Experts.** A 60-second explainer on Mixture of Experts: a router sends each token to a few small expert blocks, so a model can hold far more parameters than it runs per token, at the cost of keeping every expert in memory. Sources: Shazeer et al. (2017), Mistral AI's Mixtral paper (2024), DeepSeek-V3 technical report (2024).

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## Records

- Hours: [weekly-hours/2026-09-14-weekly-hours.md](../../weekly-hours/2026-09-14-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [How KV Caching Speeds Up LLMs](../../2026-09-17-how-kv-caching-speeds-up-llms/FRICTIONAL.md) · [Mixture of Experts](../../2026-09-18-mixture-of-experts/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)
