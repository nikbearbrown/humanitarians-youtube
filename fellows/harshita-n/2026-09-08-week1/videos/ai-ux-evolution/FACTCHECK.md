# FACTCHECK — ai-ux-evolution

Status: **GATE F — NOT SIGNED (all 3 BLOCKED rows resolved 2026-09-11; B03's
caveat remains open, non-blocking).** This is an original-topic episode (no
source chapter), so unlike a book-sourced reel there is no first-party
document to check claims against — every row below is checked against
independent primary/secondary sources. Products are now named per human
decision: **Windows 95** (B03/B04), **Netflix** (B10), **v0 by Vercel**
(B13), **Claude's desktop/web app** (B18, revised 2026-09-11 — see row 13).

| # | Beat | Claim (as spoken) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B03 | "Nineteen eighty-four to twenty-ten: the graphical interface matures" — using 1984 as the GUI's mainstream start | ✓ PASS | Apple Macintosh shipped Jan 24, 1984, the first commercially mass-marketed GUI computer (Xerox Alto/Star, 1973/1981, were the research/commercial predecessors but not mass-market) | Keep as "the GUI goes mainstream," not "the GUI is invented" — Xerox precedes it |
| 1b | B03/B04 | Screenshot subject: **Windows 95** (chosen 2026-09-11), tight icon-grid crop, one plate serving both beats | ✓ PASS | Windows 95 shipped Aug 24, 1995 (Microsoft) — comfortably inside the claimed "1984–2010" window and a defensible, iconic instance of "skeuomorphic buttons that looked like real switches" (raised 3D buttons, embossed icons). Sourcing/rights: Tier 2 — verify Microsoft's own screenshot/press-kit terms before use, same as any named real product | `beat_sheet.json` prompt field updated to name Windows 95 explicitly; on-screen serif label now reads "Windows 95, 1995" |
| 2 | B03 | "...to twenty-ten" as the end of the static-UI era | ⚠ CAVEAT | Production ML-driven personalization predates 2010: Amazon's item-to-item collaborative filtering shipped ~2003 (Linden, Smith & York, IEEE Internet Computing 2003); the Netflix Prize ran 2006–2009 | "2010" is a rhetorical bookend, not a hard boundary — B05's own line ("personalization existed — but a human had to notice the pattern") already covers this nuance. Recommend either dropping the specific end-year or adding "roughly" before it |
| 3 | B03 | "skeuomorphic buttons that looked like real switches" | ✓ PASS | Skeuomorphism was the dominant OS design language through the 1990s–2000s and especially iOS pre-2013 (Apple's own iOS 7, 2013, was publicized as the break FROM skeuomorphism) | — |
| 4 | B04 | Static-era software "had no idea who was using it — and it never asked" | ✓ PASS (as generalization) | Pre-recommendation-era software did have user accounts/profiles (e.g. Windows 95 multi-user logon) but layout/structure did not adapt per-user — the claim is about UI structure, not account existence | Keep the claim scoped to "the interface," not "the software," to avoid a literal-account-systems nitpick |
| 5 | B05 | "Personalization existed — but a human had to notice the pattern and hard-code the exception" | ✓ PASS | Accurate characterization of rule-based/segmentation-driven personalization that predates ML recommender systems (e.g. manually configured merchandising rules) | — |
| 6 | B06 | "Nielsen's heuristics" as a real named framework | ✓ PASS | Jakob Nielsen & Rolf Molich, "Heuristic evaluation of user interfaces," CHI 1990; Nielsen's 10 Usability Heuristics finalized 1994 (Nielsen Norman Group) | — |
| 7 | B06 | "A/B tests read by hand" in the pre-AI era | ✓ PASS (as generalization) | Web A/B testing as a discipline predates ML-driven optimization (Google ran controlled experiments from ~2000; Optimizely founded 2010 as a self-serve tool) — "read by hand" means human-interpreted, not automated, which holds for this period | — |
| 8 | B09 | Progression "autocomplete, then predictive text, then a search box finishing your sentence" | ✓ PASS (approximate ordering) | Text-editor autocomplete: 1980s–90s word processors. Predictive text on mobile: T9 (Tegic Communications), deployed on phones from 1995. Search-query autocomplete: Google Suggest launched 2004, rolled out broadly by 2008 | Chronology is approximate/illustrative, not a precise timeline — acceptable as narration shorthand |
| 9 | B08 | "A recommendation model watches what you click, and the layout itself starts to fork" (unnamed, conceptual) | ✓ PASS (as concept, no product named) | General description of collaborative-filtering/recommendation-driven personalization — real and well-documented as a category (Amazon, Netflix, YouTube all publish on this) | No product named in this beat — no further citation needed unless a screenshot is added later |
| 10 | **B10** | "Netflix doesn't have one front page — it has hundreds of millions, each one assembled live from what you, specifically, tend to watch" (named 2026-09-11) | ✓ PASS | Netflix's own tech blog states each member effectively gets a unique personalized homepage, including personalized row ordering and per-title artwork (Netflix Technology Blog, "Netflix Recommendations: Beyond the 5 stars," 2012; "Artwork Personalization at Netflix," 2017). Netflix reported ~300M paid memberships as of 2024, supporting "hundreds of millions" | Sourcing: Tier 2 — verify Netflix's screenshot/press-kit rights before use |
| 11 | B11–B12 | Generative interfaces: "a model reads the request and assembles the screen... generated new, every time" (unnamed, conceptual) | ✓ PASS (as concept) | Real, active product category — text-to-UI generation tools exist and are documented (e.g. Vercel's v0, Google's Stitch, Uizard) | No product named in these two beats — fine as conceptual/Manim beats, no screenshot involved |
| 12 | **B13** | "v0, from Vercel, is one of them... What's behind me is its direct output for one prompt" (named 2026-09-11; "unedited" claim dropped) | ✓ PASS | v0 (v0.dev) is Vercel's real, publicly documented generative-UI product — type a prompt, get a generated interface (Vercel's own v0 product pages/announcements). The narration no longer claims "unedited," only "direct output for one prompt," which is verifiable at capture time by not editing the screenshot afterward | Sourcing: Tier 2 — verify Vercel's screenshot/press-kit rights; when capturing, take the output as generated, no manual touch-up, so the "direct output" claim holds |
| 13 | **B18** | "a real screenshot of Claude, not a mockup. The sidebar still holds your history and your files. But the work itself happens in one box" (revised 2026-09-13 — the sourced screenshot turned out to be Claude's desktop/web app, not mobile, and it shows a visible sidebar with Chats/Projects/Artifacts/Code) | ✓ PASS | Claude (claude.ai, Anthropic) is a real, publicly available product. This claim is scoped to match the actual screenshot: it explicitly acknowledges the sidebar/navigation exists, and only claims the task itself is accomplished through one composer box — no longer an overclaim about a chrome-free surface | Sourcing: Tier 2 — verify Anthropic's screenshot/press-kit rights before use. Product corrected from "mobile app" to "desktop/web app" to match the sourced image |
| 14 | B14, B20 | Feedback-loop / agentic-workspace mechanics (unnamed, conceptual) | ✓ PASS (as concept) | General, accurate descriptions of recommender feedback loops and agentic tool-use workspaces (e.g. Claude Code, Cursor's agent mode, ChatGPT's agent/task features all show a visible plan → tool-call → check pattern) | No product named — fine as conceptual beats |
| 15 | B16, B21 | "Watch the toolbar itself start to vanish... collapses into a chat box" / "it becomes a layer that meets you inside whatever you're already doing" | N/A — editorial framing | These are the episode's own visual metaphors and forward-looking thesis (ambient computing), not empirical claims requiring a citation | Label as argument, not finding — already implicit in Teardown register; no on-screen citation needed |
| 16 | B22, B23 | Verdict recap and Your Turn prompt | N/A — synthesis of the episode's own argument | Recap of claims already checked above; no new factual content | — |

## Open items blocking Gate F sign-off

All three product-naming blockers are resolved (2026-09-11): B10 → Netflix,
B13 → v0 by Vercel (with the "unedited" overclaim fixed), B18 → Claude's
mobile app (with the "no second screen" overclaim fixed). One non-blocking
item remains, a human call rather than an error:

1. **B03** — "to twenty-ten" is still a rhetorical bookend, not a hard
   historical boundary (see row 2's caveat). Leaving as-is is a defensible
   editorial choice; softening to "roughly" remains optional.

**Remaining before this reel can render for real:** the 5 vox screenshots
themselves still need to be captured/sourced (Windows 95, Netflix, v0,
Claude) and dropped into `pantry/` — naming the products clears
FACTCHECK, it doesn't source the pixels. See `SHOTLIST.md` / `ToDo.md`.

## Editorial flourishes (labeled, no verification needed)

"For forty years" (B00, rhetorical framing) · "no elevator"-style framing —
none used in this script · "reality has left"-style framing — none used ·
"the interface... bends toward disappearing entirely" (B21, the episode's
own forward-looking thesis, explicitly framed as where the trend points, not
a documented fact).

## Sources referenced above

- Nielsen, J. & Molich, R., "Heuristic evaluation of user interfaces," CHI '90.
- Nielsen Norman Group, "10 Usability Heuristics for User Interface Design," 1994 (updated).
- Linden, G., Smith, B., York, J., "Amazon.com Recommendations: Item-to-Item Collaborative Filtering," IEEE Internet Computing, 2003.
- Netflix Technology Blog, "Netflix Recommendations: Beyond the 5 stars," 2012.
- Netflix Technology Blog, "Artwork Personalization at Netflix," 2017.
- Netflix Q4 2024 shareholder letter (paid membership figures).
- Apple Macintosh launch, Jan 24, 1984 (widely documented; Apple press archives).
- Microsoft, Windows 95 launch, Aug 24, 1995 (Microsoft press archives).
- Vercel, v0 (v0.dev) product pages/announcements — generative-UI-from-prompt tool.
- Anthropic, Claude (claude.ai desktop/web app) — official product listings.
