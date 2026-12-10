# PROMPTS — Why a Like Count Looks Different on Two Phones

**No open generation slots.** Three Remotion compositions (`ClaudeComposerAsk` twice, `BrutalistHesitantWriter`), two
more bookends (`ClaudeVerdictArtifact`, `LogoOutro`), and six Manim scenes per orientation (B02 and B04 to B09). No image
model and no paid API. Narration is generated locally with Kokoro voice `af_bella`.

## B01: the on-screen typed ask

> Explain why a like count can look different on two phones.

Result lines that land under it (all taken from ideas already in `SCRIPT.md`, none new):

> Many copies of one count
> Each phone sees a different moment
> Neither phone is broken

## B03: the hesitant writer

Typed first, then deleted and replaced in one correction (no commas on screen, so the writer swaps the whole sentence at once):

> One of the phones is wrong.

Replaced by:

> That phone is just behind.

The on-screen words are the ones in `SCRIPT.md`. The narration is unchanged. The text is set large on three short lines in both
orientations. The sentences are short, so the correction finishes typing well before the middle of the beat. There is no lead
silence on B03: the toolkit's audio step does not read one, so the beat is long enough because of the narration itself, which is
9.69 s with `SCRIPT.md` unchanged.

## BHTF: Your Turn (typed on screen, and read aloud in the narration)

> Explain eventual consistency using a like count on two phones, and why a ticket site might need every copy to agree.

The spoken version first adds: "Open the same post on two devices, like it on one, and watch how long the other takes to
change." That sentence is in the narration only, not on screen, as in `SCRIPT.md`. The prompt on screen and in the
narration is the same text.

What a good answer should show, so you can judge what Claude gives back. Only what your sources support should count as a
good answer:

- It explains replication: many copies of the count, in different places.
- It says that copies can differ for a moment and that, if no new changes are made, they all end up showing the latest value. That is eventual consistency.
- It ties a ticket site to the other choice: for a seat, every copy agreeing matters more than being fast. This is your example, not a sourced claim, so treat Claude's detail here as an opinion.

If Claude's answer is certain about how one particular app or ticket site works, it is guessing: no source here says how any
specific app stores or shows a count. A good answer talks about the general idea, and says "might", as the prompt does.

## Pronunciation (voice only; the on-screen text and the narration text are untouched)

Set in `metadata.pronounce`:

| Word | IPA | Notes |
|---|---|---|
| Keya | `kˈeɪjɛə` | "Kay-yeah" |
| TAO | `tˈaʊ` | the word "tau", like "Tao", rhyming with "how" (B08). Not the letters T-A-O. |
| CAP | `kˈæp` | the word "cap", not the letters (B06: "the CAP theorem") |

The lexicon matches whole words without regard to capitals, so a plain "cap" or "tao" elsewhere in a line would also take
these sounds; neither occurs in this script. The earlier first-pass audio spelled TAO and CAP out as letters. B04, B06,
B08, B09, BVDT and BHTF were regenerated after your script edits; only B06 (CAP) and B08 (TAO) contain these words now,
because beat 9 no longer says "TAO". Still on Kokoro's defaults: "zero point two percent" (B08), which is yours to listen to.
