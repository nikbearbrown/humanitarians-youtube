# FACTCHECK — right-input-for-ai

Status: **GATE F — claims verified via live web search 2026-09-18, prior to
scripting.** This episode names four real products plus one real legal
settlement on screen — every named claim below was checked against primary
or clearly-attributed reporting before it was written into the beat sheet
(DOUBLE-CHECK LAW). No verbatim quotes are used from any source; all product
descriptions are paraphrased and cited on screen via the `cite` prop.

| # | Beat | Claim (as spoken/shown) | Verdict | Source | Fix if needed |
|---|---|---|---|---|---|
| 1 | B02 | Google Assistant Driving Mode launches with "Hey Google, let's drive" and routes texts, calls, and music through voice, designed for hands-free use while driving | ✓ PASS | [blog.google, "Upgrade your drive with Google as your copilot"](https://blog.google/products/assistant/upgrade-your-drive-google-your-copilot/); [Android Auto official site](https://www.android.com/auto/); [9to5Google, "'Driving Mode' is your replacement for mobile Android Auto"](https://9to5google.com/2022/06/02/how-to-use-android-driving-mode/) | — |
| 2 | B03 | GitHub Copilot suggests code inline as dimmed "ghost text"; nothing runs, saves, or commits until the user presses Tab (or keeps typing to dismiss it) | ✓ PASS (reused verbatim from youtube/human-in-the-loop/FACTCHECK.md row 2 — same fact, same source) | [VS Code docs, "Inline suggestions from GitHub Copilot"](https://code.visualstudio.com/docs/editing/ai-powered-suggestions); [Microsoft Learn, "Copilot Completions"](https://learn.microsoft.com/en-us/visualstudio/ide/visual-studio-github-copilot-extension?view=visualstudio) | — |
| 3 | B04 | Naming "voice / text / neither" as three input modes matched to context, framed as one feature branching into three jobs | ✓ PASS (episode's own synthesis) | Not a citation of an external taxonomy — the three-mode framework is this episode's own teaching device, built from the four verified examples in rows 1, 2, 4, 5 | Presented as the episode's own framing, not attributed to a named source |
| 4 | B05 | Gmail's spam filter blocks more than 99.9% of spam, phishing, and malware, processing billions of emails a day, with no user input required | ✓ PASS | Google published the 99.9% figure in 2017 and restated it in December 2024; reported via [Drag, "Gmail Statistics: What Google Has Actually Published"](https://www.dragapp.com/blog/gmail-stats/) and corroborating aggregator coverage | Kept to Google's own published figure; did not invent a specific daily-volume number beyond "billions," which is the order of magnitude consistently reported |
| 5 | B06 | The Nest Learning Thermostat watches the temperatures a user manually sets over about a week, then builds an automatic schedule with no app configuration or voice command required | ✓ PASS | [Google Nest Help, "How Nest thermostats learn"](https://support.google.com/googlenest/answer/9247510?hl=en-CA); [Google Home Help, "Temperature schedules for the Nest Learning Thermostat"](https://support.google.com/googlehome/answer/10184481?hl=en) | — |
| 6 | B07 | "The wrong input adds a tax" — fumbling to type while driving is dangerous, speaking a private query aloud is embarrassing, asking permission for something trivial is annoying | ✓ PASS (reasoned inference from rows 1, 2, 4, 5, 9 — not a new factual claim) | Directly follows from the verified examples: driving requires hands-free (row 1), typing keeps queries private (row 2), ambient tools skip permission-asking entirely (rows 4-5) | — |
| 7 | B08 | Mapping "mismatched vs. matched" across voice/text/neither, using the same situational logic established in B02, B03, B05, B06 | ✓ PASS (episode's own synthesis, not a new claim) | Restates rows 1, 2, 4, 5 as a comparison table; no new facts introduced | — |
| 8 | B09 | Apple agreed to pay $95 million to settle a lawsuit alleging Siri recorded private conversations by accident, including medical and business details, without users intentionally activating it | ✓ PASS | [NPR, "Apple to settle lawsuit over Siri eavesdropping"](https://www.npr.org/2025/01/03/g-s1-40940/apple-settle-lawsuit-siri-privacy); [Forbes, "Siri Privacy Breach: Apple To Pay $95 Million Settlement"](https://www.forbes.com/sites/moinroberts-islam/2025/01/03/siri-privacy-breach-apple-to-pay-95m-settlement-amid-spying-claims/); [Reuters/Axios settlement coverage](https://www.axios.com/2025/01/03/apple-siri-lawsuit-settlement-claim-form) | Narration says "found to record" and "settle a lawsuit" — did not say Apple was found liable in court, since the settlement explicitly involved no admission of wrongdoing; kept the claim to what's undisputed (the settlement amount, the allegation, the accidental-activation mechanism) |
| 9 | B10 | The three questions (hands/eyes busy? wording exact or private? small and reversible enough to skip asking?) as a decision framework | ✓ PASS (episode's own synthesis, not a new claim) | Restates the three-mode framework from B04 as an actionable checklist; no new facts | — |
| 10 | B00, B01, B11, B12 | Framing, BLUF, your-turn, outro | N/A — synthesis / argument | No new factual content beyond what's checked above | — |

## Open items blocking Gate F sign-off

None. All named-product/incident claims (rows 1, 2, 4, 5, 8) are corroborated
by at least one primary or directly-attributed source, checked live on
2026-09-18 — after the topic was scoped but before any beat was scripted.
Rows 3, 6, 7, 9 are the episode's own argument/synthesis, not factual claims
requiring an external citation, and are labeled as such in the narration.

## Editorial framing (labeled, no verification needed)

- The Apple Siri settlement (B09) is this episode's "where it bites" moment
  (Teardown register) — included so the ambient/"neither" mode isn't
  presented as a costless default.
- No screenshots or lifted product UI are used for any of the four named
  products (REBUILD LAW) — each is represented by a native Remotion concept
  card (`SkillTeardownMechanism`) with a small on-screen citation, never a
  simulated or implied interface.
- Row 2 (GitHub Copilot) is intentionally reused from `youtube/human-in-the-loop/`
  rather than re-verified from scratch — the underlying fact and its source
  haven't changed between the two builds (both checked 2026-09-18), and the
  human explicitly asked to reuse what fits from that reel.
