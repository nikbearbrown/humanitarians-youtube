# Weekly Report — Week of December 21, 2026

**Name:** Likhith R.
**Team / project:** YouTube team · Brutalist · YouTube Agents
**Project manager:** Vikhyat R.
**Hours:** 27 · [weekly-hours/2026-12-21-weekly-hours.md](../../weekly-hours/2026-12-21-weekly-hours.md)
**Presentation:** My project manager stated that presentations have not been required for this team to date.

## Summary

1. **Two explainer videos** (21 h), each in 16:9 (3840×2160) and native 9:16 (2160×3840): *GPT-6.3 Astra: The AI That Works All Day* and *How Your Login Codes Work: One Secret, One Clock*.
2. **Agreed the pipeline flow with Vikhyat** over several meetings from December 21 (2 h).
3. **Met Heet K. and Varun N. with Vikhyat** (1 h) to agree how our uploaded videos feed the shared analytics catalog.
4. **Checked the earlier pipeline's uploads with Vikhyat** on December 24 (1 h): some videos reach the private playlist and others don't, and the log Sheet shows errors for them.
5. **The test files for the dry run are ready, and the draft revision email is drafted** (2 h).

## 1. Videos

| Video | Hours | Watch | Work folder | Proof |
|---|---:|---|---|---|
| GPT-6.3 Astra: The AI That Works All Day | 10 | [16:9](https://drive.google.com/file/d/1e2cvtq3kODdSGj00QOUnAeaInyEgoofM/view?usp=sharing) · [9:16](https://drive.google.com/file/d/11-WgeZfYqYKYpbZgEQft10gs5EPV5m9E/view?usp=sharing) | [2026-12-23-gpt-6-3-astra-the-ai-that-works-all-day/](../../2026-12-23-gpt-6-3-astra-the-ai-that-works-all-day/) | [Fact-check](../../2026-12-23-gpt-6-3-astra-the-ai-that-works-all-day/FACTCHECK.md) (signed off) · [Sources](../../2026-12-23-gpt-6-3-astra-the-ai-that-works-all-day/SOURCES.md) · [Evidence](../../2026-12-23-gpt-6-3-astra-the-ai-that-works-all-day/evidence/) · [Script](../../2026-12-23-gpt-6-3-astra-the-ai-that-works-all-day/SCRIPT.md) · [Build log](../../2026-12-23-gpt-6-3-astra-the-ai-that-works-all-day/BUILD-LOG.md) · [Frictional log](../../2026-12-23-gpt-6-3-astra-the-ai-that-works-all-day/FRICTIONAL.md) |
| How Your Login Codes Work: One Secret, One Clock | 11 | [16:9](https://drive.google.com/file/d/1eCsI3mpjgYOdCT8JmAKKADdqfIUXm5VZ/view?usp=sharing) · [9:16](https://drive.google.com/file/d/1HG9dV3cxZBTtl5i_RsptiNaV3nMysDwW/view?usp=share_link) | [2026-12-23-how-your-login-codes-work-one-secret-one-clock/](../../2026-12-23-how-your-login-codes-work-one-secret-one-clock/) | [Fact-check](../../2026-12-23-how-your-login-codes-work-one-secret-one-clock/FACTCHECK.md) (signed off) · [Sources](../../2026-12-23-how-your-login-codes-work-one-secret-one-clock/SOURCES.md) · [Evidence](../../2026-12-23-how-your-login-codes-work-one-secret-one-clock/evidence/) · [Script](../../2026-12-23-how-your-login-codes-work-one-secret-one-clock/SCRIPT.md) · [Build log](../../2026-12-23-how-your-login-codes-work-one-secret-one-clock/BUILD-LOG.md) · [Frictional log](../../2026-12-23-how-your-login-codes-work-one-secret-one-clock/FRICTIONAL.md) |

- **GPT-6.3 Astra: The AI That Works All Day.** A 60-second explainer on Persistent mode in OpenAI's GPT-6.3 Astra (released December 11, 2026), which keeps working on one request for hours: why small slips pile up over long jobs, how long-running agents use checkpoints and condensed notes to keep going, the scores OpenAI reports, the token cost and OpenAI's own caution, and how to stay in control. Sources: OpenAI's "Introducing GPT-6.3 Astra" post and system card, and the OpenAI API docs on persistent reasoning and pricing.
- **How Your Login Codes Work: One Secret, One Clock.** A 60-second explainer on TOTP, the 6-digit codes in authenticator apps: how your phone and the server share one secret and one clock, how HMAC and a fixed rule turn them into the same 6 digits on both sides, why guessing fails, and why passkeys are stronger against phishing. A Python run reproduces all of RFC 6238's official test codes. Sources: RFC 6238, RFC 4226 and RFC 2104, NIST SP 800-63B-4, CISA and the FIDO Alliance.

All videos are 12 beats, built with Brutalist (`ai-explainer`, `claude-hai`), narrated by an AI voice (Kokoro `am_onyx`). Each work folder's README has the full work report, the SHA-256 of each master and the commands to rebuild it.

## 2. YouTube Agents pipeline

| Work | Hours | Evidence |
|---|---:|---|
| Meetings with Vikhyat to agree the pipeline flow | 2 | — |
| Meeting with Heet K., Varun N. and Vikhyat on the shared analytics catalog | 1 | — |
| Checking the earlier pipeline's uploads with Vikhyat (December 24) | 1 | — |
| Test files for the dry run and the draft revision email | 2 | [Implementation plan](https://github.com/nikbearbrown/youtube-seo/blob/humanitarians-video-preflight/docs/humanitarians-video-pipeline.md) |

The test files cover every case in the dry run: good 4K landscape and portrait, 1080p, wrong orientation, no audio, silent audio, no manifest, an unclear transcript and a duplicate retry. Each one is routed to PASS, FAIL, HOLD or SKIP as expected. The draft revision email is for FAIL results only, as drafts, never sent automatically.

| Blocker or open item | Status |
|---|---|
| Earlier pipeline: some uploads don't reach the private playlist | Open. Fixing it needs access to the Apps Script project, which Vikhyat has requested from Prof. Brown |
| Matching a Fellow's beat sheet to their video, since beat sheets reach GitHub only when the pull request is merged | Open. Included in Vikhyat's update to Prof. Brown |
| Write access to youtube-seo | Requested by Vikhyat (December 24) |

| Item | Link |
|---|---|
| Implementation plan | [docs/humanitarians-video-pipeline.md](https://github.com/nikbearbrown/youtube-seo/blob/humanitarians-video-preflight/docs/humanitarians-video-pipeline.md) |
| Preflight branch | [humanitarians-video-preflight](https://github.com/nikbearbrown/youtube-seo/tree/humanitarians-video-preflight) |
| Part 2 Apps Script code (mine) | [evidence/apps-script/](../../2026-11-29-fellows-youtube-publishing-script/evidence/apps-script/) · [Project update](../../2026-11-29-fellows-youtube-publishing-script/README.md) |

## Next week

- Team dry run with the test files (December 28).
- Finish the draft revision email template with Vikhyat.
- Fix the failing uploads once we have access to the Apps Script project.
- Prepare for the first demo on January 4: one pass, one failure with a draft revision email, and one video held for review.

## Records

- Hours: [weekly-hours/2026-12-21-weekly-hours.md](../../weekly-hours/2026-12-21-weekly-hours.md) · [all weeks](../../weekly-hours/README.md)
- Frictional logs: [GPT-6.3 Astra: The AI That Works All Day](../../2026-12-23-gpt-6-3-astra-the-ai-that-works-all-day/FRICTIONAL.md) · [How Your Login Codes Work: One Secret, One Clock](../../2026-12-23-how-your-login-codes-work-one-secret-one-clock/FRICTIONAL.md) · [this report](FRICTIONAL.md)
- Fellow page: [likhith-r/README.md](../../README.md) · [all weekly reports](../README.md)
