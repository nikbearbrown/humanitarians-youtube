# Weekly Report — Backfill: October 26 – November 1, 2026

**Backfill.** Posted in the week of December 7, 2026, covering work done October 26 – November 1, 2026. Written from that week's [hours record](../../weekly-hours/2026-10-26-weekly-hours.md) and the work folders it links.

**Name:** Likhith R.  
**Team / project:** YouTube team · Brutalist  
**Project manager:** Sanjana R.  
**Hours:** 22 · [weekly-hours/2026-10-26-weekly-hours.md](../../weekly-hours/2026-10-26-weekly-hours.md)  
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two explainer videos** (22 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *Quantization: Big AI on a Laptop* and *RLHF: How Chatbots Learned to Help*.

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| Quantization: Big AI on a Laptop | 11 | [16:9](https://drive.google.com/file/d/1gz_G1vxSHPHhb5byQDPp-lIFATdTrIkK/view?usp=sharing) · [9:16](https://drive.google.com/file/d/19YVC5UiqeGUAIsy9Ut-muXOzJk-exz1e/view?usp=share_link) | [2026-10-29-quantization-big-ai-on-a-laptop/](../../2026-10-29-quantization-big-ai-on-a-laptop/) | [Fact-check](../../2026-10-29-quantization-big-ai-on-a-laptop/FACTCHECK.md) (signed off) · [Sources](../../2026-10-29-quantization-big-ai-on-a-laptop/SOURCES.md) · [Evidence](../../2026-10-29-quantization-big-ai-on-a-laptop/evidence/) · [Script](../../2026-10-29-quantization-big-ai-on-a-laptop/SCRIPT.md) · [Build log](../../2026-10-29-quantization-big-ai-on-a-laptop/BUILD-LOG.md) · [Frictional log](../../2026-10-29-quantization-big-ai-on-a-laptop/FRICTIONAL.md) |
| RLHF: How Chatbots Learned to Help | 11 | [16:9](https://drive.google.com/file/d/1lXLXzY4oQ50z0bAMgx537mw72Y9boz3D/view?usp=share_link) · [9:16](https://drive.google.com/file/d/1DEehENGIIhRoajutDbnKw9GKTeabat_3/view?usp=share_link) | [2026-10-31-rlhf-how-chatbots-learned-to-help/](../../2026-10-31-rlhf-how-chatbots-learned-to-help/) | [Fact-check](../../2026-10-31-rlhf-how-chatbots-learned-to-help/FACTCHECK.md) (signed off) · [Sources](../../2026-10-31-rlhf-how-chatbots-learned-to-help/SOURCES.md) · [Evidence](../../2026-10-31-rlhf-how-chatbots-learned-to-help/evidence/) · [Script](../../2026-10-31-rlhf-how-chatbots-learned-to-help/SCRIPT.md) · [Build log](../../2026-10-31-rlhf-how-chatbots-learned-to-help/BUILD-LOG.md) · [Frictional log](../../2026-10-31-rlhf-how-chatbots-learned-to-help/FRICTIONAL.md) |

- **Quantization: Big AI on a Laptop.** A 60-second explainer on quantization: how a 70-billion-weight model that needs 140 GB at 16 bits can still run on a laptop, by rounding each weight onto a small grid and storing it in 8 or 4 bits. Sources: the GPTQ and AWQ papers, the llama.cpp and Ollama docs, and published low-bit evaluations.
- **RLHF: How Chatbots Learned to Help.** A 60-second explainer on reinforcement learning from human feedback: how a raw model that only continues text becomes an assistant, through example answers, a reward model trained on people's rankings, and RL with a penalty for drifting. Sources: OpenAI's InstructGPT paper (2022), the GPT-3 paper, the DPO paper, Anthropic's Constitutional AI and sycophancy papers, and Gao et al. on reward-model overoptimization.

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## Records

- Hours: [weekly-hours/2026-10-26-weekly-hours.md](../../weekly-hours/2026-10-26-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [Quantization: Big AI on a Laptop](../../2026-10-29-quantization-big-ai-on-a-laptop/FRICTIONAL.md) · [RLHF: How Chatbots Learned to Help](../../2026-10-31-rlhf-how-chatbots-learned-to-help/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)
