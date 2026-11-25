# FACTCHECK — agentic-pipeline-week-1

Status: **GATE F OPEN — pending author sign-off (last updated 2026-09-21).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration) **and,
for the first time in this library, against the underlying repository** —
`githubbss/runway-risk-scorer-Agentic-Pipeline` (`schema/signal.py`,
`ingest/fetch_news.py`, `ingest/load_signals.py`, `data/raw/news_signals.json`).
Weeks 2–5 of the predecessor series could only be checked against their own beat
sheets; this reel's central claims were checked by **running the code**. Read the
verdict key before trusting a row.

**Headline: the two load-bearing beats (B03 schema, B04 real-data proof) are
verified by execution, not attestation.** The schema rejects every malformed
input the narration names — including the exact typo it names — and the ingestion
output shown on screen matches the validator's real stdout. Two claims originally
overstated what the gate does (rows 6 and 17); **both were corrected on
2026-09-20/21 at the author's request** and the reel re-mastered. Every capability
the reel now claims was verified by executing the code.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED-BY-EXECUTION | Claude **ran** the code in the repo and observed this result. Strongest tier available. |
| ✅ VERIFIED | Checked mechanically against the beat sheet, the repo source, or a sibling reel's sheet. Claim holds. |
| ⚠️ AUTHOR-ATTESTED | First-person claim about the author's own process/intent. **Outside Claude's verification** — only the author can confirm. |
| 📝 NOTE | Holds, but with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | "I already built a runway-risk scorer that reads a company's funding signals and produces a sourced brief" | ✅ VERIFIED | Backward reference holds. The library carries five predecessor reels (`runway-risk-scorer` + weeks 2–5); week 5 ("The Honest Handoff") delivered it. The new repo's `README.md` describes itself as "the production-grade extension of the delivered runway-risk-scorer (RUNNABLE-SAMPLE)" — matching the status week 4 asserted |
| 2 | B00 | This is "week one" / "SPRINT 1" of a **new** project | ✅ VERIFIED | `metadata.slug` = `agentic-pipeline-week-1`; B00 `topic` = "AGENTIC PIPELINE · SPRINT 1 · FOUNDATION & SCHEMA". A separate repo from the predecessor. **Resolves a gap flagged in week 5's factcheck (row 3):** that series had no week-1 artifact; this one starts at week 1 |
| 3 | B00 | Greeting "Hello, this is Amruta" | ✅ VERIFIED | `metadata.hello` = "Hello, this is Amruta"; B00 prop `greeting` matches verbatim. 📝 The predecessor series used "Hello Amruta" (no "this is"); the new form reads as a deliberate reset for a new series |
| 4 | B00 / B02 | "an agentic pipeline that gathers real data on its own" — the next version | ✅ VERIFIED | `README.md` architecture block: research agent (LangGraph) → LLM extraction → embedding dedup → schema validation → human gate → scoring → storage → serving → Airflow. The reel's forward promise matches the repo's stated design |
| 5 | B02 | **"No agent yet, no language model yet"** | ✅ VERIFIED-BY-EXECUTION | The strongest row in the reel, because it is a claim about *absence* and the repo confirms it. Non-vendor source tree is exactly: `schema/signal.py`, `ingest/fetch_news.py`, `ingest/load_signals.py`, `data/`, `README.md`, `requirements.txt`. **No agent module, no LLM call, no LangGraph/LangChain/Ollama import anywhere.** `fetch_news.py`'s own header says the smart gathering "is Sprint 2" and extraction "is Sprint 3". The reel claims less than it could and the code agrees |
| 6 | B03 | "The source URL must be **well-formed**" | ✅ VERIFIED — **corrected 2026-09-20** | Originally spoken as "must be **real**", which was the reel's one substantive inaccuracy: `source_url: HttpUrl` validates URL *syntax*, not existence. Claude constructed a Signal with `https://this-domain-does-not-exist-9f8a7b.invalid/article` and it was **ACCEPTED**. Narration was re-recorded to say "well-formed", which is exactly what the field enforces (malformed URL → REJECTED, row 10; missing → REJECTED). The on-screen code comment `# must be a real URL (provenance, P3)` was **deliberately left verbatim** — it is the author's actual line in `signal.py`, and the pane's value is that it quotes the real file. 📝 B01's matching phrasing was corrected the next day — see row 17 |
| 7 | B03 | The date can't be in the future | ✅ VERIFIED-BY-EXECUTION | `occurred_date='2099-01-01'` → **REJECTED**, `occurred_date 2099-01-01 is in the future`, raised by the `not_in_future` `@field_validator`. Shown code comment matches: `# validated: cannot be in the future` |
| 8 | B03 | The score must sit between 0 and 100 | ✅ VERIFIED-BY-EXECUTION | `score=101` → **REJECTED** ("less than or equal to 100"); `score=-1` → **REJECTED** ("greater than or equal to 0"). Source: `score: int = Field(..., ge=0, le=100)`. Shown code matches |
| 9 | B03 | "a typo like **'funding-rnd'** is rejected automatically" | ✅ VERIFIED-BY-EXECUTION | Tested the exact string the narration speaks: `signal_type='funding-rnd'` → **REJECTED**. 📝 Precision note: the docstring in `signal.py` names the variant `'funding_rnd'` (underscore); narration says "funding-rnd" (hyphen). Claude tested **both** — both rejected, since `SignalType` is a 7-value `str, Enum`. Claim holds either way; the mismatch is cosmetic |
| 10 | B03 | "Build a signal that breaks any of these rules, and it never gets created" | ✅ VERIFIED-BY-EXECUTION | 7/7 malformed constructions rejected (future date, both enum typos, score 101, score −1, malformed URL, missing `source_url`), and a **control** valid record was ACCEPTED — so the gate is discriminating, not simply refusing everything. This is the reel's thesis and it is mechanically true |
| 11 | B03 | The shown code **is** `schema/signal.py` | 📝 NOTE | Faithful excerpt, not verbatim. The real `Signal` also carries `signal_title`, `validation_note`, `validation_date` and `ingested_at`; the pane shows 8 of 12 fields and drops the `Field(...)` required-ellipsis on `score`. Normal compression for a code beat and nothing shown is false — flagged only because the pane's title names the file |
| 12 | B03 / B05 | `validated_by` is null until a human validates — tagged `(P2)` | ✅ VERIFIED | Source: `validated_by: Optional[str] = None` with the comment `# P2: a signal only counts once a human has validated it. Null until then.`, plus the `is_validated` property. **Cross-series:** the same `(P2)` tag and behaviour appear in predecessor weeks 2, 4 and 5. The principle tag survives the repo change |
| 13 | B04 | "It pulled **two** real signals" — Valid 2, Rejected 0 | ✅ VERIFIED-BY-EXECUTION | Claude ran `python -m ingest.load_signals data/raw/news_signals.json`. Real stdout: `Valid signals:    2` / `Rejected records: 0`. **Exact match to the numbers on screen** |
| 14 | B04 | "an actual Google Gemini article and an actual Nvidia one, each with a real date and a real source link" | ✅ VERIFIED | `data/raw/news_signals.json` holds exactly two records: `google-ai`, TechCrunch, `occurred_date` 2026-09-19; `nvidia`, The Verge, `occurred_date` 2026-09-20. Both carry full article URLs on real news domains. Dates are the day before and the day of the ingestion run, i.e. genuinely fresh at capture |
| 15 | B04 / B05 | "both came through marked UNVALIDATED" / "won't score" | ✅ VERIFIED-BY-EXECUTION | Real stdout: `- google-ai / news_mention / neutral  [UNVALIDATED (won't score)]` and the same for `nvidia`. Both records carry `"validated_by": null`. The label on screen is the validator's own string, verbatim |
| 16 | B04 | The shown terminal output | ✅ VERIFIED | Compressed but accurate. `Candidate signals found: 2` is `fetch_news.py`'s exact line; `Valid signals:` / `Rejected records:` are `load_signals.py`'s exact lines. The pane drops the `INGESTION SUMMARY` header and the `/ neutral` middle field from each accepted row. No number or label is altered |
| 17 | B01 | Real data is messy: "missing fields, impossible dates, **malformed values**, source links that aren't even valid URLs" | ✅ VERIFIED — **corrected 2026-09-21** | Originally "sources that don't exist", with the on-screen `command` reading `# real data: missing fields, bad dates, fake sources` — both implied the gate catches nonexistent sources, which it does not (row 6). Narration now says "source links that aren't even valid URLs" and the `command` prop reads `# real data: missing fields, bad dates, malformed URLs`. **Every item in the list is now something the schema actually rejects:** missing fields (row 10), impossible dates (row 7), out-of-range/unknown-enum values (rows 8, 9), malformed URLs (row 10). With row 6 this closes the reel's provenance-accuracy gap end to end. 📝 One honest limit remains, unchanged and *not* claimed by this beat: "malformed values" is only partly enforced — free-text fields are length-checked, not sanitised, and the shipped data proves it. The real nvidia record's title is `No one is surprised that Nvidia&#8217;s Jensen Huang…`, an unescaped HTML entity that **passed the gate**; a mojibake title and an arbitrary `signal_value` were both ACCEPTED under test. The gate is a type/range gate, not a cleanliness gate — see §Still open item 2 |
| 18 | B05 | "the machine gathers, but it does not get to decide it counts. A human validates first" | ✅ VERIFIED | Editorial framing of row 12, and true of the code as written: nothing in `ingest/` ever sets `validated_by`. `fetch_news.py`'s header states it explicitly ("Every candidate is UNVALIDATED… Per P2, a human must…"). Consistent with the predecessor series' P1/P2 doctrine |
| 19 | B05 | "The pipeline can pull a thousand signals automatically" | 📝 NOTE | Rhetorical scale, not a measurement. Observed throughput is 2 signals from a fixed feed list; `fetch_news.py` is explicitly "BASIC ingestion". Nothing false — "a thousand" is plainly hypothetical — but it is the one unbounded number in a reel that otherwise states only what it ran |
| 20 | BVDT | "no agent, no AI reasoning yet… a schema that rejects bad data automatically, proven with real news flowing through it, and a human gate that holds" | ✅ VERIFIED | All four artifact lines map to verified rows: line 1 ↔ row 10, line 2 ↔ rows 13–15, line 3 ↔ rows 12/18, line 4 ↔ rows 4/5. **No new claim is introduced in the verdict** — the failure mode week 5 was flagged for (its row 5: a verdict asserting something no beat showed) does not recur. 📝 The four lines were **lengthened** to clear a Gate V underfill MAJOR (see §Copy changes). The four claims are unchanged; line 2 now names TechCrunch and The Verge and states "zero rejected" — both newly explicit and both already verified in rows 13–14 |
| 26 | BOUT | **The outro renders `@NikBearBrown`, not the `@HumanitariansAI` handle the sheet specifies** | 📝 NOTE | **The one known defect shipping in this master, accepted by the author on 2026-09-20.** `ClaudeTitleOutro` in this toolkit hardcodes `const HANDLE = '@NikBearBrown'` and renders no subline, so BOUT's `handle` and `subline` props are silently ignored. `OUTRO-LOCK.md` §Scope states the card is for claude-liam / @NikBearBrown reels **only**, and that other channels — naming **hai** — "NEVER get this card, handle, or mascot". This reel declares `metadata.channel` = `@HumanitariansAI`. **Series regression:** weeks 2–5 shipped `@HumanitariansAI` *with* a subline, because the older toolkit copy's `ClaudeTitleOutro` took `handle`/`subline` as real props; the newer one locked the handle to a constant (OUTRO-LOCK cites the prop-driven version as "the bug that shipped `@Musinique`"). So the beat sheet is written against the older contract. Author was shown both renders and chose to ship as-is. The doctrinally clean fix is a `HAITitleOutro`, or `OutroSeries`/`OutroCTA` per `brands/hai.md` §Outro |
| 21 | BHTF | Handoff asks the viewer to find their data's front door and gate it | ✅ VERIFIED | Generic and actionable; asserts no external fact. Mirrors B01/B03 and the reel's thesis |
| 22 | BOUT | "Next week, the agent that gathers the data starts taking shape" | ⚠️ AUTHOR-ATTESTED | A forward promise — unverifiable by definition. Consistent with the repo README's Sprint 2 ("an agent deciding what to search, looping") and with `fetch_news.py`'s in-code roadmap. 📝 The predecessor series made next-episode promises in weeks 3 and 4 and kept both, so the track record supports it |
| 23 | BOUT | Title / handle / subline | ✅ VERIFIED | `title` "Building the Foundation" = `metadata.title` stem = B00 `segment` = BVDT `artifactTitle`; `handle` `@HumanitariansAI` = `metadata.channel`; subline "sprint 1: schema & real ingestion" tracks B02's two-job ask exactly |
| 24 | meta | `metadata.date` = **2026-09-20** | ✅ VERIFIED — **corrected 2026-09-21** | Was **2026-09-18**, which put the reel two days *before* the news it shows: B04's evidence carries `occurred_date` 2026-09-19 (TechCrunch) and 2026-09-20 (The Verge), and `data/raw/news_signals.json` was written 2026-09-20. Now set to **2026-09-20**, the ingestion date — so the sheet's date no longer precedes its own evidence. **No re-cut was needed:** `metadata.date` is read by nothing in the render path (not `compile.py`, not the QC gates, not any of the four scene components), and the string `2026-09-18` appeared in no beat prop or narration line — verified before the edit. The master is byte-identical to cut 3 |
| 25 | meta | `series` = "Weekly Progress", but beats say "week one" and props say "SPRINT 1" | 📝 NOTE | Two vocabularies for one unit. `metadata.series` = "Weekly Progress" and the slug says `week-1`, while every on-screen `topic` says "SPRINT 1" and BOUT's subline says "sprint 1". Narration mixes both ("week one" spoken, sprint shown). Not a contradiction — just worth settling before the series has five episodes of drift |

## What the author should decide before sign-off

~~1. Row 6 — the "real URL" overstatement in B03.~~ **FIXED 2026-09-20.**
Narration now says "well-formed". Audio re-recorded (20.78s → 21.06s), B03
re-rendered, master re-cut.

~~2. Row 17 — B01 claiming the gate stops "sources that don't exist".~~
**FIXED 2026-09-21.** Narration and the on-screen `command` both corrected.
Audio re-recorded (20.93s → 21.70s), B01 re-rendered, master re-cut.

**Both provenance overstatements are now closed.** Every capability the reel
claims on screen or in narration is one Claude verified by executing the code.

~~3. Row 24 — `metadata.date` preceding its own evidence.~~ **FIXED 2026-09-21**
(2026-09-18 → 2026-09-20). No re-cut needed: the field reaches nothing in the
render path, so the master is byte-identical to cut 3.

**All three accuracy items raised against this reel are now closed.**

Still open; none blocks a render, none is a factual error in the reel:

1. **Row 17 — the HTML entity in the shipped data.** `Nvidia&#8217;s` passed the
   gate and sits in `data/raw/news_signals.json` today. **Not a reel defect** —
   the reel no longer claims the gate sanitises free text. It is a real (small)
   finding in the repo the reel is about; `html.unescape()` in
   `make_candidate()` closes it.
2. **Row 25 — "week" vs "sprint" vocabulary drift.** Cosmetic.
3. **Row 26 — the outro handle.** Decided: shipping as-is with `@NikBearBrown`.

Rows 1–5, 7–16, 18, 20–23 need nothing. Row 26 is a decided, accepted defect.

## Copy changes made during the build (2026-09-20 / 21)

Two beats were edited to clear Gate V MAJORs, with the author's approval. Gate V
runs without `--lenient` on the final path, so a MAJOR blocks a master outright;
in both cases the cause was reel content, not the component.

| Beat | Defect measured | Change | Claims affected |
|---|---|---|---|
| B05 | `low-contrast` 0.29 < 0.30 | All 8 lines began with `#`, so `ClaudeCodeBeat` coloured the entire pane grey (`COMMENT_CLR #8B8878`). The two thesis lines were moved out of comment position — **wording character-identical** — so they render in `CLAUDE.INK`. Their annotations stay as trailing comments | **None.** Same words, different colour |
| BVDT | `underfill` 45% < 55% | Four short lines made a wide, shallow card. The same four claims were rewritten as fuller sentences so each wraps to two lines and the card grows vertically. Measured 45% → 49% (one line wrapped) → **passing** once all four exceeded the ~100-char wrap point | **None added.** Line 2 makes two already-verified facts explicit: the sources (TechCrunch, The Verge — row 14) and the rejection count (zero — row 13) |

For B05 and BVDT, narration text and all nine `actual_duration_s` values were
asserted unchanged, so the Kokoro audio clock (173.42s) was never invalidated and
no audio was regenerated. Verified after the edit: **0 BLOCKER / 0 MAJOR** on 18
marker-free frames extracted from the `media/` beat renders.

### B03 narration correction (author-requested, 2026-09-20)

| | |
|---|---|
| Was | "…Every field is typed. **The source URL must be real.** The date can't be in the future…" |
| Now | "…Every field is typed. **The source URL must be well-formed.** The date can't be in the future…" |
| Why | Row 6. `HttpUrl` enforces syntax, not existence — a `.invalid` domain was accepted under test. "Well-formed" is exactly what the field guarantees |
| Code pane | **Unchanged.** `# must be a real URL (provenance, P3)` is verbatim from `signal.py`; the pane quotes the real file and should keep doing so |

Unlike the B05/BVDT fixes, this one changed narration, so the audio clock moved:
B03 **20.78s → 21.06s**, reel total **173.42s → 173.70s**. Audio was regenerated
first (`--only B03`), the beat re-rendered to conform to the new length, Gate V
re-tested at 0/0 on marker-free frames, then the master re-cut. Timing was never
adjusted by hand.

### B01 provenance correction (author-requested, 2026-09-21)

The same inaccuracy one beat earlier, closed the same way.

| | |
|---|---|
| Narration was | "Real-world data is messy — missing fields, impossible dates, malformed values, **sources that don't exist**." |
| Narration now | "…missing fields, impossible dates, malformed values, **source links that aren't even valid URLs**." |
| `command` prop was | `# real data: missing fields, bad dates, fake sources` |
| `command` prop now | `# real data: missing fields, bad dates, malformed URLs` |
| Why | Row 17. Both phrasings implied the gate detects nonexistent sources; `HttpUrl` checks form only. Every item in the revised list is one the schema demonstrably rejects |

The on-screen prop was changed here (unlike B03's code pane) because
`command` is the reel's own editorial line, not a quotation from the repo.

Audio clock moved again: B01 **20.93s → 21.70s**, reel total **173.70s →
174.47s**. Same order every time — audio first, re-render to conform, Gate V
pre-test on marker-free frames (0/0), then re-cut.
