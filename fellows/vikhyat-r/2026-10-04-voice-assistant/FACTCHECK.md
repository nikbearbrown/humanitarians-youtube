# FACTCHECK.md — hai-voice-assistant

Every claim that reaches the screen or the narration. Verified 2026-10-03 against
the sources linked, fetched that day.

Verdicts: **SUPPORTED (primary)** · **SUPPORTED (secondary)** — a verbatim quote of a
primary source I could not open directly · **AUTHOR'S FRAMING / REASONING**.

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | An assistant has a fraction of a second before the conversation feels wrong | AUTHOR'S FRAMING | Set up by B01's human timing data |
| B01 | People leave very little silence between turns | SUPPORTED (primary) | [Stivers et al., PNAS 2009](https://doi.org/10.1073/pnas.0903616106), abstract: "a general avoidance of overlapping talk and a minimization of silence between conversational turns" |
| B01 | A study of ten languages, from major world languages to small indigenous communities | SUPPORTED (primary) | Same abstract: "a worldwide sample of 10 languages drawn from traditional indigenous communities to major world languages" |
| B01 | The same pattern everywhere | SUPPORTED (primary) | Same abstract: "striking universals in the underlying pattern of response latency" |
| B01 | The gap is most often under a fifth of a second | SUPPORTED (secondary) | The paper reports a modal turn-transition offset of 0–200 ms across the languages (as summarised from the paper body; the abstract adds that average gaps differ "within a range of 250 ms from the cross-language mean"). The reel says "most often", which is the mode, not the mean |
| B02 | The classic assistant: four separate parts in a row — end of turn, speech→text, a language model, text→speech | SUPPORTED (primary) | [Moshi, Défossez et al., arXiv 2410.00037](https://arxiv.org/abs/2410.00037): "pipelines of independent components, namely voice activity detection, speech recognition, textual dialogue and text-to-speech" |
| B03 | A pause might be the end of a turn or a breath | AUTHOR'S FRAMING | The problem VAD settings exist to solve; see next row |
| B03 | One widely used framework waits 0.55 s of silence by default | SUPPORTED (primary) | [LiveKit Agents — Silero VAD](https://docs.livekit.io/agents/logic/turns/vad/): `min_silence_duration` "Duration of silence to wait after speech ends to determine if the user has finished speaking", default `0.55` |
| B03 | Already longer than a typical human gap | SUPPORTED (inference) | 0.55 s against the 0–200 ms mode (B01) |
| B04 | Each stage adds its own delay | SUPPORTED (primary) | Moshi abstract: such pipelines yield "a latency of several seconds between interactions" |
| B04 | Until May 2024 ChatGPT's voice mode chained three models | SUPPORTED (secondary) | OpenAI, *Hello GPT-4o* (13 May 2024), quoted verbatim in coverage: Voice Mode "is a pipeline of three separate models" |
| B04 | Average 2.8 s with GPT-3.5, 5.4 s with GPT-4 | SUPPORTED (secondary) | Same post: "average latencies of 2.8 seconds (GPT-3.5) and 5.4 seconds (GPT-4)". OpenAI's page returns 403 to automated fetches; the figures are quoted identically across [coverage](https://www.lesswrong.com/posts/KtCgWunZqgbTnP94a/openai-releases-gpt-4o-natively-interfacing-with-text-voice) |
| B05 | Pipelines recover time by streaming — speech starts before the reply is finished | AUTHOR'S DESCRIPTION | Standard practice in voice-agent frameworks (streamed LLM tokens into streaming TTS); described, not measured |
| B06 | Converting speech to text loses tone — emotion, laughter, hesitation | SUPPORTED (primary) | Moshi abstract: the text bottleneck "loses non-linguistic information that modifies meaning — such as emotion or non-speech sounds". "Hesitation" is my example of the same class |
| B06 | The language model only reads the words | SUPPORTED (inference) | In a cascade the model's input is the transcript (B02 row) |
| B07 | Newer models skip the text step; OpenAI's (GPT-4o) is trained end to end across text, vision and audio | SUPPORTED (primary) | [GPT-4o System Card, arXiv 2410.21276](https://arxiv.org/abs/2410.21276): "trained end-to-end across text, vision, and audio, meaning that all inputs and outputs are processed by the same neural network" |
| B07 | 320 ms average, similar to a person in conversation | SUPPORTED (primary) | Same: "respond to audio inputs in as little as 232 milliseconds, with an average of 320 milliseconds, which is similar to human response time in a conversation" |
| B08 | Moshi listens and speaks at the same time, without strict turns | SUPPORTED (primary) | Moshi abstract: "the first real-time full-duplex spoken large language model"; it removes "explicit speaker turns" |
| B08 | 200 ms latency in practice, reported by its designers | SUPPORTED (primary) | Moshi abstract: "a theoretical latency of 160ms, 200ms in practice". Attributed to the authors, as the reel does |
| B09 | Pipelines can be swapped, inspected and tested part by part, and leave a transcript | AUTHOR'S REASONING | The "when not to" beat the Plain register asks for; a property of modular design |
| B10 | Feeling natural is mostly a timing achievement; the budget is about a fifth of a second | AUTHOR'S REASONING | From B01 and B07 |

## Cut, and why

| Considered | Why it is not in the reel |
|---|---|
| Saying "GPT-4o" aloud | The voice renders it as "GPT forty"; the model is named on screen instead |
| Saying "Kyutai" aloud | No spelling the voice pronounces correctly; named on screen |
| "232 ms minimum" | True, but the average is the fairer figure; the reel uses 320 ms |
| Specific VAD thresholds from other frameworks (100 ms, 140 ms, 750 ms) | Defaults vary; the reel cites one documented default and says "one widely used framework" |
