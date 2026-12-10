# FRICTIONAL — Where It Looks

Append-only. Newest entry at the bottom.

Built 5 November 2026 alongside `hai-prompt-injection`; shared friction is logged here.

---

## 2026-11-05 — A number the paper disagrees with itself on

The abstract (v7) gives English→French as 41.8 BLEU; §6.1 says 41.0. Rather than pick one, the
reel uses only English→German (28.4, the same in both places). Table 2 didn't survive text
extraction cleanly — its rows shifted — so the "best earlier" bar is drawn from the sentence in
§6.1 ("by more than 2.0 BLEU") and labelled "2+ lower", not given a value of its own.

---

## 2026-11-05 — The sentence wouldn't link in portrait

**Where it resisted.** In 9:16 the Figure 4 sentence first wrapped into four rows of three. Every
link from "its" to "Law" then had to cross other words — a line on a label, which Gate B rejects
and a viewer can't read.

**What I did next.** Two columns of six. "its" now sits level with "Law" and directly above
"application", so both links run through empty space. 16:9 keeps two rows with the same property.

---

## 2026-11-05 — Pre-check, then by eye

- Gate A's stub returns a plain list when a group is sliced, so `words[:6].arrange()` failed. The
  halves are wrapped in their own groups now.
- Boxes that hug a word count as text to Gate A: two scenes that only changed outlines read as
  static. An underline under "its", and in portrait a small weights chart, fixed both.
- The two-row sentence filled 52% of the frame at the halfway mark; larger type in 16:9.
- **By eye:** "its" vanished in the scores scene. I had played `Indicate` on it in the same step as
  its fade-in, so it rewound to the invisible start — the same mistake as the spinner needle in
  `hai-ask-twice`. Replaced with an underline drawn on the first word.
