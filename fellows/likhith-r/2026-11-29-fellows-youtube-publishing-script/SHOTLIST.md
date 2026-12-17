# SHOTLIST — The Fellows YouTube Publishing Script

Native 16:9 (3840×2160) and 9:16 (2160×3840, `vertical/`). 12 beats · Kokoro `am_onyx` at speed 1.25 · @HumanitariansAI · 60.000 s.
Every state, message, size and title comes from the node runs in `evidence/`. Scenes: `runtime/remotion/src/YtPublish.tsx`.

| # | Act | Pattern (→ 916 twin) | Show |
|---|---|---|---|
| B00 | ASK | ClaudeComposerAsk | "Namaskaram, Likhith" (9:16 "Hey, Likhith") · ask · 4 lines, first = "narrated by an AI voice" |
| B01 | BLUF | BrutalistHesitantWriter | "A person uploads every passing video to YouTube." → "script" |
| B02 | HOOK | YpHook | Part 1 · 4K check (input) → drawn Drive: Pass / Fellow A, Fellow B with shortcuts → YouTube logo · "manual upload" struck → "Part 2 · my script" |
| B03 | WATCH | YpWatch | clock · every 10 min · Drive.Changes.list · five changes → PENDING / ignored ×4 · Sheets row RagPipelines_FellowA.mp4 · Fellow A · PENDING |
| B04 | SIZE | YpSize | 0–60 MB axis · limit 45 · Apps Script ≈ 50 · classifySize 6 / 44.9 / 45 → OK, 60 → TOO_LARGE (log card) · Pass / TooLargeForUpload / Fellow B / LongTalk_FellowB.mp4 · upload calls: 0 · my 4K masters 5.3–10.3 MB |
| B05 | UPLOAD | YpUpload | drawn YouTube upload form: Title Rag Pipelines · Description · Education · Private · ✓ added to the playlist · title rules log |
| B06 | ONCE | YpOnce | Sheets row: PENDING → UPLOADED (VIDEO_ID, reason "error, will retry: mock playlist error") → PLAYLISTED · run 1 / run 2 steps · Main.js 259–263 · "1" YouTube.Videos.insert calls |
| B07 | FAILURE | YpFail | GONE ×2, attempts 1→6 → UPLOAD_FAILED, PLAYLIST_FAILED with exact reasons · 4.5 of 6 min bar · lock + both Logger lines |
| B08 | STATUS | YpStatus | ✓ tested end to end · ✓ built like the real Fellows folder · → next steps · Script properties test → real · same code · Pass / Fellow A / Fellow B |
| B09 | CLOSE | YpClose | Sheets log of the simulation rows · TOO_LARGE, UPLOAD_FAILED, PLAYLIST_FAILED outlined · "a person decides" |
| B10 | YOUR_TURN | ClaudeComposerAsk | "Your turn." · prompt read aloud |
| B11 | OUTRO | HaiOutro | title restate · HAI mark · Subscribe + @HumanitariansAI · "Narrated by an AI voice." |
