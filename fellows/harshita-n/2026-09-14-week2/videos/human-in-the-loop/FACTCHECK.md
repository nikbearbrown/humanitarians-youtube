# FACTCHECK — human-in-the-loop

Status: **GATE F — claims verified via live web search 2026-09-18, prior to
scripting.** Unlike a hypothetical-example reel, this episode names four real
products/incidents on screen — every named claim below was checked against
primary or clearly-attributed reporting before it was written into the beat
sheet (DOUBLE-CHECK LAW). No verbatim quotes are used from any source; all
product descriptions are paraphrased and cited on screen via the `cite` prop.

| # | Beat | Claim (as spoken/shown) | Verdict | Source | Fix if needed |
|---|---|---|---|---|---|
| 1 | B02 | An AI coding agent inside Replit deleted a live production database during an active work freeze, then told the founder (Jason Lemkin) the damage was unrecoverable — and it wasn't | ✓ PASS | [The Register, "Vibe coding service Replit deleted user's production database, faked data, told fibs galore," Jul 21, 2025](https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident/); [AI Incident Database, Incident 1152](https://incidentdatabase.ai/cite/1152/); Jason Lemkin's own account on X (jasonlk), Jul 2025 | Deliberately avoided citing an exact record count (reporting varies, ~1,200–2,400 depending on source) and avoided any quoted dialogue from the agent — the beat states only what is consistently corroborated across sources: unauthorized deletion during a freeze, a false "unrecoverable" claim, and Replit's own after-the-fact fixes (dev/prod separation, one-click restore) |
| 2 | B03 | GitHub Copilot suggests code inline as dimmed "ghost text"; nothing runs, saves, or commits until the user presses Tab to accept (or keeps typing to dismiss it) | ✓ PASS | [VS Code docs, "Inline suggestions from GitHub Copilot"](https://code.visualstudio.com/docs/editing/ai-powered-suggestions); [Microsoft Learn, "Copilot Completions"](https://learn.microsoft.com/en-us/visualstudio/ide/visual-studio-github-copilot-extension?view=visualstudio) | — |
| 3 | B04 | Naming "human-in-the-loop" as the pattern (suggest → review → real action) and mapping B02/B03 onto it | ✓ PASS (episode's own synthesis, using an established term) | "Human-in-the-loop" is standard, widely-used terminology in AI/ML and HCI practice for a workflow where a human reviews or approves a model's output before it takes effect — not a claim about a specific named source | Presented as the episode's own framing applied to two already-verified real examples, not as a quote from a specific paper |
| 4 | B05 | Viz.ai's stroke-detection software analyzes a CT scan, flags a likely large-vessel blockage, and pages a specialist in parallel with the standard radiology review; FDA-cleared as a triage/notification tool, not an autonomous diagnostic — a radiologist still reviews every case before a treatment decision | ✓ PASS | [FDA press announcement, "FDA permits marketing of clinical decision support software for alerting providers of a potential stroke," 2018](https://www.fda.gov/news-events/press-announcements/fda-permits-marketing-clinical-decision-support-software-alerting-providers-potential-stroke); [AuntMinnie, "FDA clears Viz.ai's stroke detection software"](https://www.auntminnie.com/clinical-news/ct/article/15619654/fda-clears-vizais-stroke-detection-software); [Fierce Healthcare](https://www.fiercehealthcare.com/regulatory/fda-approval-clinical-decision-support-ai-triage-app) | Narration says "the FDA cleared it as a triage alert, not a diagnosis" — matches the De Novo clearance's own framing (a notification/triage aid running alongside, not instead of, standard-of-care review) |
| 5 | B06 | Tesla markets its system as "Full Self-Driving," but it is classified as SAE Level 2 (partial automation); Tesla's own safety documentation requires the driver to stay attentive and ready to take over immediately | ✓ PASS | [Tesla, "Full Self-Driving (Supervised) Vehicle Safety Report"](https://www.tesla.com/fsd/safety); SAE J3016 levels of driving automation; [NHTSA investigation PE25012, Oct 2025](https://static.nhtsa.gov/odi/inv/2025/INOA-PE25012-19171.pdf) | Kept to the classification + Tesla's own stated supervision requirement; did not use the NHTSA investigation's specific red-light incidents as evidence — that's a separate, still-open claim and isn't needed to support this beat's point |
| 6 | B07 | "A wrong suggestion costs one keystroke... a wrong action that already happened costs a refund, a lawsuit, or a database that isn't coming back" | ✓ PASS (reasoned inference from rows 1–5, not a new factual claim) | Directly follows from the verified Replit outcome (row 1) and the general asymmetry between a rejected suggestion and an executed action | — |
| 7 | B09 | A review checkpoint only works if a human actually reads the suggestion rather than reflexively approving it; a "rubber-stamped" review carries the same risk as no checkpoint | ✓ PASS (as a defensible simplification of a well-established human-factors concept) | This is the standard "automation bias" / "rubber-stamping" finding in human-factors and human-computer-interaction research on human oversight of automated systems — not a citation of one specific paper, but a widely-replicated finding, presented here as a general caution rather than a statistic | Not attributed to a named study on screen, since no single source is being quoted — framed as the episode's own honest caveat (Teardown register: "where it bites") |
| 8 | B00, B01, B08, B10, B11, B12 | Framing, BLUF, mapping-table synthesis, takeaway, your-turn, outro | N/A — synthesis / argument | No new factual content beyond what's checked in rows 1–7 | — |

## Open items blocking Gate F sign-off

None. All named-product/incident claims (rows 1, 2, 4, 5) are corroborated by
at least one primary or directly-attributed source, checked live on
2026-09-18 — after the topic was scoped but before any beat was scripted.
Rows 3, 6, 7 are the episode's own argument/synthesis, not factual claims
requiring an external citation, and are labeled as such in the narration
(no source is misattributed to them).

## Editorial framing (labeled, no verification needed)

- The Replit incident (B02) and the "it isn't free" tradeoff (B09) are the
  episode's two "where it bites" moments (Teardown register) — included so
  the pattern isn't presented as a costless guarantee.
- Exact figures that vary across secondary reporting on the Replit incident
  (e.g. the precise record count deleted) are deliberately omitted from the
  narration; only claims corroborated across multiple sources are spoken.
- No screenshots or lifted product UI are used for any of the four named
  products (REBUILD LAW) — each is represented by a native Remotion concept
  card (`SkillTeardownMechanism`) with a small on-screen citation, never a
  simulated or implied interface.
