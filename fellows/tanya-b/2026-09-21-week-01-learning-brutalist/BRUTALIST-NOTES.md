# What brutalist.art is and how it makes a video (study notes)

Sources I read: the toolkit's `README.md`, `CLAUDE.md`, `HOW-TO.md`, `skills/TIERS.md`,
`RENDER-TARGETS.md`, and the `SKILL.md` files under `skills/make/`.
Toolkit: <https://github.com/nikbearbrown/brutalist.art>

## The idea in one line
Claude cannot watch a video, so it cannot judge taste, but it is very fast at the build.
Brutalist splits the work: **the human is the conductor** (decides what the piece is,
listens for the wrong note, owns the result) and the machine builds one beat at a time.

## The pipeline

```
IDEAS → SCRIPT/BEATS → AUDIO (the clock) → VISUALS → ASSEMBLE/QC → done
```

- **Beat sheet (`beat_sheet.json`)**: one beat per moment of the video. Narration, the
  on-screen visual and the shot instructions all live here; everything else is derived from it.
- **Audio-first**: narration MP3s are generated with Kokoro (a free, local text-to-speech
  model that ships inside the toolkit) and *measured* first. Those real durations are the
  master clock. Timing is never fixed by hand: change the text, regenerate audio, recompile.
- **Fill-in**: the machine renders every beat it can (Manim, Remotion, cards). A beat it
  cannot honestly make becomes a labelled **slate**, a request card for the real asset.
  The human drops that asset into `pantry/` and only that slot rebuilds.
- **Never publish**: the toolkit renders a master into a folder. Uploading is a human decision.
- **Free by default**: no API keys for the fellow tier. If a step asks for a key, that is a bug.

## The tools inside it
| Tool | What it does in a video |
|---|---|
| Kokoro | Local text-to-speech; voices such as `af_bella`, `af_kore`, `am_onyx` |
| Manim | Code-drawn animation (math, mechanisms, diagrams) |
| Remotion | React-based motion graphics: Claude-style composer, title cards, outros |
| ffmpeg / ffprobe | Assembles clips and audio, measures durations |
| faster-whisper | Word-level timestamps for captions (`align.py`) |

## The `./art` entry point
| Command | What it is for |
|---|---|
| `./setup --install` | installs dependencies and checks every one live |
| `./art --list` | lists every skill |
| `./art todo <reel>` | per-video ledger of which beats are filled |
| `./art run <reel>` | compiles a review cut |
| `./art final <reel>` | clean master without beat markers |
| `./art scenes "<need>"` | searches the library before authoring a new visual |

## How it helps video making for Medhavy
- One file (the beat sheet) is the whole video, so a change is one edit plus a rebuild.
- Narration timing is measured, not guessed, so audio and panels never drift.
- Human artwork (our Illustrae panels) slots in through `pantry/` without touching code.
- Quality gates (pedagogy review, frame checks) are built in, so mistakes are caught
  before a render, not after.

## Rules I noted
- Videos are built in the book's own folder (`<book>/youtube/<slug>/`), never in the toolkit.
- Renders are verified by looking at frames (`_qc/`), not just by the file existing.
- A person is never shown as an icon; a company is shown by its logo.

⟪TODO⟫ Delete anything above you did not actually read; add what you noticed yourself.
