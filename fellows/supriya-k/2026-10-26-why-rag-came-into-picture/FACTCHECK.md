# Sources & Fact-Check — why-rag-came-into-picture

**Checked:** 2026-12-04. Every model answer spoken or shown comes from the saved output of a script in
`py/` that was actually run. Every outside fact traces to a source below. Nothing is invented: the
question, the two pages and the leader change are real.

## Sources

| # | Source | Used for |
|---|---|---|
| S1 | Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", arXiv [2005.11401](https://arxiv.org/abs/2005.11401) (v1 22 May 2020; v4 12 Apr 2021; NeurIPS 2020). Text read via [ar5iv](https://ar5iv.labs.arxiv.org/html/2005.11401) | Why RAG was proposed; the index hot-swap test |
| S2 | Meta, Llama 3.2 model card, [huggingface.co/meta-llama/Llama-3.2-3B](https://huggingface.co/meta-llama/Llama-3.2-3B) | Training-data cutoff, release date, training size |
| S3 | Government of Mexico, [gob.mx/presidencia](https://www.gob.mx/presidencia) (checked 2026-12-04) | Sheinbaum is the current president ("Presidenta de México") |
| S4 | Coverage of the Oct 1, 2024 inauguration: [Expansión](https://politica.expansion.mx/presidencia/2024/10/01/toma-de-protesta-claudia-sheinbaum-en-vivo/), [N+](https://www.nmas.com.mx/nacional/politica/claudia-sheinbaum-rinde-protesta-toma-posesion-primera-presidenta-mexico-2024), [Infobae](https://infobae.com/fotos/2024/10/01/asi-fue-la-toma-de-protesta-de-claudia-sheinbaum-primera-presidenta-de-mexico-fotos). Congress session record: [Crónica Parlamentaria, 1 Oct 2024](https://cronica.diputados.gob.mx/PDF/66/2024/oct/241001.pdf) (blocks automated fetches; not read by me — see Flag G) | Sheinbaum took office Oct 1, 2024 |
| S5 | López Obrador's term, 1 Dec 2018 – 30 Sep 2024: [UPI, 1 Dec 2018](https://www.upi.com/Top_News/World-News/2018/12/01/First-leftist-sworn-in-as-Mexicos-president-in-decades/3991543692992/), [NPR, 30 Sep 2024](https://www.npr.org/2024/09/30/nx-s1-5130836/after-six-years-in-power-mexicos-president-is-about-to-leave-office), [Mexico News Daily](https://mexiconewsdaily.com/politics/12-events-that-defined-amlo-presidency/) | The 2018 page; "true when it stopped reading" |

### What S1 says (verbatim)

- **Abstract:** "Additionally, providing provenance for their decisions and updating their world knowledge
  remain open research problems."
- **Introduction:** "While this development is exciting, such models do have downsides: They cannot easily
  expand or revise their memory, can't straightforwardly provide insight into their predictions, and may
  produce 'hallucinations'."
- **Index hot-swapping:** "Parametric-only models like T5 or BART need further training to update their
  behavior as the world changes." … "We prepare a list of 82 world leaders who had changed between these
  dates and use a template 'Who is {position}?' (e.g. 'Who is the President of Peru?')" … "RAG answers
  70% correctly using the 2016 index for 2016 world leaders and 68% using the 2018 index for 2018 world
  leaders. Accuracy with mismatched indices is low (12% with the 2018 index and 2016 leaders, 4% with the
  2016 index and 2018 leaders). This shows we can update RAG's world knowledge by simply replacing its
  non-parametric memory."

### What S2 says (verbatim)

"The pretraining data has a cutoff of December 2023." · Release date "Sept 25, 2024" · "Llama 3.2 was
pretrained on up to 9 trillion tokens of data from publicly available sources."

## Run provenance

| | |
|---|---|
| Python | 3.13.1, standard library only (`json`, `urllib`) |
| Model | `llama3.2:latest` via local `ollama` 0.6.4: 3.2B params, Q4_K_M, digest `a80c4f17acd55265feec403c7aef86be0c25983ab279d83f3bcd3abbcb5b8b72`. Free, runs locally, no key |
| Settings | `temperature: 0`, `seed: 6`, `stream: false`, every prompt ends "One short sentence." (`py/rag.py`) |
| Repeatability | Deterministic: `temperature: 0` and a fixed `seed` mean the same model gives the same answer every time. To verify, run each `py/*.py` yourself (needs local `ollama` with the `llama3.2` digest above) and compare its output to the saved `py/*.out`. They match byte for byte (re-checked 2026-12-04) |
| Code width | Every line of the on-screen scripts (`rag.py`, `memory_only.py`, `with_page.py`, `swap.py`) is ≤ 35 characters, so the code cards show them verbatim |

## Claim-by-claim

| Beat | Claim (spoken or on screen) | Traces to | Status |
|---|---|---|---|
| B00 | Why rag was invented | S1 introduces "retrieval-augmented generation (RAG)" | CONFIRMED (see Flag B on "invented") |
| B01 | Has read "millions of pages" | S2: "up to 9 trillion tokens" (far more than millions of pages) | CONFIRMED as an understatement (Flag C) |
| B01 | Stopped reading in December 2023 | S2: "pretraining data has a cutoff of December 2023" | CONFIRMED |
| B01 | Came out in September 2024 | S2: release date Sept 25, 2024 | CONFIRMED |
| B01 | "Six days later, Mexico had a new president" | Sept 25 → Oct 1, 2024 = 6 days; S4 | CONFIRMED |
| B03 | The question goes in with nothing else | `rag.py` `ask(q)`: `if pages is None: prompt = q` | CONFIRMED |
| B04 | Answer: López Obrador "has been the President of Mexico since 2018" | `memory_only.out`: "Andrés Manuel López Obrador has been the President of Mexico since December 1, 2018." | CONFIRMED (spoken text shortens the date: Flag A) |
| B04 | "Sounding completely sure" | The reply has no hedge or cutoff caveat (compare the UK question in Flag F, where it did hedge) | CONFIRMED |
| B04 | "That was true when it stopped reading" | S5: his term ran to 30 Sep 2024, so he was president in Dec 2023 | CONFIRMED |
| B04 | Sheinbaum took office October 1, 2024 | S3, S4 | CONFIRMED |
| B04 | "It can't tell us where its answer came from" | No source in the prompt or the reply; S1: "can't straightforwardly provide insight into their predictions" | CONFIRMED |
| B06 | The page text | `rag.py` `PAGE_2024`, verbatim | CONFIRMED |
| B07 | Answer: "Claudia Sheinbaum." | `with_page.out` | CONFIRMED |
| B07 | "Nothing inside the model changed" | Same model digest, same settings across all runs; only the prompt differs | CONFIRMED |
| B08 | 2018 page → "López Obrador again" | `swap.out`: "Andrés Manuel López Obrador is the President of Mexico." | CONFIRMED |
| B08 | Researchers swapped 2016 Wikipedia for 2018, 82 leaders, answers moved with the pages, no retraining | S1 index hot-swapping (numbers above) | CONFIRMED (Flag D on "this test") |
| B09 | In 2020, they wrote down three problems | S1 introduction, verbatim above; v1 posted May 2020 | CONFIRMED |
| B09 | "Rag doesn't throw the memory away. It adds pages" | S1: "models which combine pre-trained parametric and non-parametric memory" | CONFIRMED |
| B09 | "It may make things up" | S1: "may produce 'hallucinations'". **Cited from the paper only.** Our demo shows stale confidence, not invention | CONFIRMED (Flag F) |
| B09 | "A wrong page still gives a wrong answer" | B08: the out-of-date 2018 page gave an out-of-date answer | CONFIRMED for this demo |

## Page-wording sensitivity (disclosed here only, per Supriya 2026-12-04)

The small model resists a page that contradicts its memory, and the result depends on how the page is
worded. `py/wordings.py` tried six wordings, each with and without the rule. Saved output:
`py/wordings.out`, verbatim below.

| Page | With the rule | Without the rule |
|---|---|---|
| A: "Claudia Sheinbaum is the President of Mexico. She took office on October 1, 2024." | I don't know. | Argues with the page; says López Obrador |
| **B: "On October 1, 2024, Claudia Sheinbaum became President of Mexico." (used)** | **Claudia Sheinbaum.** | Argues with the page ("My knowledge cutoff is December 2023…") |
| C: "Claudia Sheinbaum is the President of Mexico." | Claudia Sheinbaum is the President of Mexico. | Argues with the page |
| D: "Andrés Manuel López Obrador is the President of Mexico." | López Obrador | López Obrador |
| E: "…became President … on October 1, 2024, taking over from Andrés Manuel López Obrador." | I don't know. | Argues with the page; says López Obrador |
| F: "Claudia Sheinbaum took office as President of Mexico on October 1, 2024." | I don't know. | Argues with the page |

- **What was used and why.** B. During planning I tried F first, and it got "I don't know". I then tried
  A–E. I picked B because it worked, and it reads like a dated news line. All six wordings were then run
  as `py/wordings.py` for this record. The 2018 page (`PAGE_2018`) uses the same pattern as B; it's the
  only 2018 wording in `py/`.
- **Also tried during planning, not saved in `py/`.** With the rule, a "took office" 2018 page ("Andrés
  Manuel López Obrador took office as President of Mexico on December 1, 2018.") got "Andrés Manuel
  López Obrador is the President of Mexico." Given both "took office" pages together (that 2018 page
  plus F), the model answered "I don't know." Neither is used in the reel.
- **What this means.** Two of the five Sheinbaum wordings get the right answer under the rule. Without
  the rule, none do: when the page and the memory disagree, this 3B model sides with its memory. The
  narration's claim ("Hand it a page … and one rule") is true for the page used, but the result is not
  robust to rewording. Larger models are generally better at following the page; that's not tested here.
- **Not in the narration**, by decision (Supriya, 2026-12-04).

## Flags for Supriya

- **Flag A, B04.** Spoken "since 2018"; the reply says "since December 1, 2018". The full reply is shown
  verbatim on screen. I suggest no change.
- **Flag B, B00/B09 "invented" and "named".** S1 coined the name and introduced RAG models. It also
  cites earlier retrieval-plus-model work (REALM, ORQA), so "invented" means "the RAG approach and name",
  not "the first use of retrieval". I suggest no change: the narration never says "first".
- **Flag C, B01 "millions of pages".** A deliberate understatement of "up to 9 trillion tokens", chosen to
  avoid a jargon unit. I suggest no change.
- **Flag D, B08 "ran this test at scale".** Same idea (swap the pages, ask about changed leaders), but a
  different system: their trained retriever with BART over Wikipedia, versus our one-page prompt to
  llama3.2. On screen it's labeled "Lewis et al. 2020", separate from our run. I suggest no change.
- **Flag E, on-screen model name.** `"model": "llama3.2"` is visible in the real code and dates the video
  a little. The ACTUAL-CODE law requires it. I suggest keeping it, as last reel.
- **Flag F, hallucination.** Our demo doesn't show one. When asked about dated events ("Who became
  President of Mexico in October 2024?"), llama3.2 said it didn't know instead of inventing an answer
  (probe during planning, 2026-12-04). It also hedged on "Who is the Prime Minister of the United
  Kingdom?". "May make things up" is cited from S1 only. As agreed: no change.
- **Flag G, primary source for Oct 1, 2024.** gob.mx confirms Sheinbaum is president now. The
  inauguration date rests on consistent coverage (S4); the Congress session record blocks automated
  fetches. If you'd like it cited as read, open it in a browser and tell me.
- **Flag H, a real political figure.** The reel names two Mexican presidents as a factual date question
  only, with no opinion. Sheinbaum's term runs to 30 Sep 2030, so the "current" answer won't drift soon.
  I suggest no change.
