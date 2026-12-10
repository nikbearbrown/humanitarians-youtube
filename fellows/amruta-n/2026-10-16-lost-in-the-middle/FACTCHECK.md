# FACTCHECK — lost-in-the-middle

Status: **GATE F OPEN — pending author sign-off (2026-11-03).**

Checked by Claude against `beat_sheet.json` (verbatim props + narration). The reel makes
**no numeric claims** about measured accuracy. Its claims rest on one well-known result:
Liu et al., *Lost in the Middle: How Language Models Use Long Contexts* (arXiv 2023; TACL 2024),
which found a U-shaped curve: multi-document QA and key-value retrieval accuracy is highest when
the relevant item is at the start or end of the input and lowest when it is in the middle.
Checked from Claude's own knowledge (no sources were fetched; nothing was installed or executed).

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Matches the cited result or is a plainly true statement. |
| ⚠️ AUTHOR-ATTESTED | Illustrative example offered by the author; not a measured fact. |
| 📝 NOTE | Holds as a simplification, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | Greeting "Hello, this is Amruta" | ✅ VERIFIED | `metadata.hello` matches B00 `greeting` verbatim |
| 2 | B00 / B01 | Facts near the top or bottom are found; facts in the middle are often missed | ✅ VERIFIED | Liu et al.: U-shaped accuracy by position of the relevant document (20- and 30-document QA) |
| 3 | B00 / B03 | "Bigger context didn't help" / bigger window doesn't fix it | ✅ VERIFIED · 📝 | Liu et al. found extended-context versions of models were not better at *using* their context. 📝 Newer models have narrowed the gap on simple retrieval ("needle in a haystack" tests), though harder multi-fact tasks still degrade with length. The reel states no date, so it holds as a general effect |
| 4 | B01 | "A model's attention is strongest at the beginning and end, weakest in the middle" | 📝 NOTE | Liu et al. measured **accuracy by position**, not attention weights. Attention-level explanations (e.g. heavy weight on initial "attention sink" tokens and recency bias from positional encoding) are proposed causes, not settled. "Attention" is fair shorthand for "how much the model uses it" |
| 5 | B01 / B02 | Like people remembering the first and last list items | ✅ VERIFIED | The serial-position effect (primacy and recency), a classic memory finding (Murdock, 1962); Liu et al. draw the same comparison |
| 6 | B02 | 20-item to-do list, "turn off the stove" at #10 | ⚠️ AUTHOR-ATTESTED | Analogy. Consistent with row 5 |
| 7 | B03 | Stretch the input and the weak middle gets bigger; capacity ≠ attention | 📝 NOTE | Consistent with Liu et al. (more documents → lower middle accuracy). "The middle gets bigger" is an intuitive gloss, not a measured mechanism |
| 8 | B04 | Long contract: the middle clause gets overlooked | ⚠️ AUTHOR-ATTESTED | Illustration of row 2; no specific case cited |
| 9 | B04 | Ten retrieved documents: the one with the answer in slot five gets ignored | ✅ VERIFIED · ⚠️ | Matches the multi-document QA setup in Liu et al. "Gets ignored" is stronger than the paper's result (accuracy *drops*, it is not zero) |
| 10 | BVDT / BHTF | Put the key context near the start or end; keep prompts tight; move the key fact and try again | ✅ VERIFIED | Advice that follows from row 2; common published prompting guidance (e.g. putting long documents first and the question last) |
| 11 | BOUT | Outro handle `@HumanitariansAI` | ✅ VERIFIED — **pattern changed** | Sheet named `ClaudeTitleOutro`, which hardcodes `@NikBearBrown` and ignores `handle`/`subline`. Swapped to `HaiTitleOutro`, as sibling STEM reels use |

## Copy changes

- BOUT `pattern`: `ClaudeTitleOutro` → `HaiTitleOutro` (reel copy only; props untouched).
  Requested by the author 2026-11-03.
- BVDT `artifactLines` lengthened to full sentences (117–145 chars) so the card clears the 55%
  fill check. Each line keeps its claim and adds only facts already in the narration:
  line 1 ↔ rows 4–5, line 2 ↔ rows 3 and 7, line 3 ↔ rows 8–9, line 4 ↔ row 10.
  No narration changed; no claims added.
- B03 `code` prop: the middle comment lines turned into pseudo-code
  (`window = 100_pages`, `attention = strong_ends(window)`, `middle = window - edges`) so the
  pane passes the contrast check. Same claims as rows 3 and 7. No narration changed.
