# SHOTLIST — data-leakage
# Typed work order per beat. Regenerated from beat_sheet.json AFTER the master was cut (2026-09-23).
# 8/8 filled · 0 slates · locked total 134.24s (2:14) — durations below are the measured
# Kokoro mp3 lengths, which are the master clock.

All eight beats are Remotion compositions registered in `runtime/remotion/src/Root.tsx`
and confirmed renderable via `./art scenes --check`. No Manim, no stills, no pantry
assets, no Higgsfield, no Smithsonian. Nothing in this reel cost money.

## ASK (B00)

B00 · ClaudeComposerAsk · 18.01s
  source: own (Remotion) — `./art scenes --check ClaudeComposerAsk` → RENDERABLE 16:9
  action: render ClaudeComposerAsk → media/B00.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B00.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    command: # model scores 99%. you ship. it collapses. why?
    folderLabel: @HumanitariansAI
    greeting: Hello, this is Amruta
    output: (4 lines)
      - Model scores 99% — you celebrate and ship
      - In the real world, it collapses
      - The usual culprit: data leakage
      - It didn't get brilliant — it cheated
    runningText: it didn't get smart — it cheated, silently
    segment: AI/STEM Explainer
    topic: DATA LEAKAGE · THE BUG THAT FAKES BRILLIANCE
  status: FILLED (VIDEO, via media) · rendered 2026-09-23T04:23:10.031363+00:00

## BLUF (B01)

B01 · ClaudeComposerAsk · 17.07s
  source: own (Remotion) — `./art scenes --check ClaudeComposerAsk` → RENDERABLE 16:9
  action: render ClaudeComposerAsk → media/B01.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B01.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    command: # training saw something it shouldn't have — the answers
    folderLabel: @HumanitariansAI
    greeting: In short
    output: (4 lines)
      - Leakage: info the model shouldn't see, sneaks into training
      - Usually a peek at the answers or the future
      - Test looks amazing — it's still peeking
      - Production removes the peek — performance vanishes
    runningText: great test score because it's still peeking; prod has no peek
    segment: BLUF
    topic: THE ONE-BREATH VERSION
  status: FILLED (VIDEO, via media) · rendered 2026-09-23T04:28:52.298328+00:00

## ILLUSTRATE (B02)

B02 · ClaudeComposerAsk · 19.22s
  source: own (Remotion) — `./art scenes --check ClaudeComposerAsk` → RENDERABLE 16:9
  action: render ClaudeComposerAsk → media/B02.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B02.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    command: # feature: 'treatment_prescribed' — known only AFTER diagnosis
    folderLabel: @HumanitariansAI
    greeting: The trap
    output: (4 lines)
      - Predict disease; data has 'treatment prescribed'
      - Model learns: treatment → had the disease
      - But you only know treatment AFTER diagnosis
      - At predict time that column is empty — it cheated
    runningText: the model learned to read a column that won't exist at predict time
    segment: Illustrate
    topic: THE EXAMPLE · READING THE ANSWER KEY
  status: FILLED (VIDEO, via media) · rendered 2026-09-23T04:33:51.555678+00:00

## MECHANISM (B03)

B03 · ClaudeCodeBeat · 19.61s
  source: own (Remotion) — `./art scenes --check ClaudeCodeBeat` → RENDERABLE 16:9
  action: render ClaudeCodeBeat → media/B03.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B03.mp3
  props: code, title
    code: # 1. a feature known only AFTER the outcome 
 #      (treatment_prescribed, refund_issued, ...) 
 # 2. scal...
    title: where leakage hides
  status: FILLED (VIDEO, via media) · rendered 2026-09-23T04:35:26.677155+00:00

## CONSEQUENCE (B04)

B04 · ClaudeComposerAsk · 20.14s
  source: own (Remotion) — `./art scenes --check ClaudeComposerAsk` → RENDERABLE 16:9
  action: render ClaudeComposerAsk → media/B04.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B04.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    command: # no error, no warning — just a suspiciously great score
    folderLabel: @HumanitariansAI
    greeting: Why it matters
    output: (4 lines)
      - No error, no warning — just a great-looking score
      - Good numbers sail through review unquestioned
      - It only surfaces in production, at the worst time
      - Confidently, invisibly wrong
    runningText: good numbers don't get questioned — that's the danger
    segment: Consequence
    topic: THE CONSEQUENCE · IT HIDES BEHIND GOOD NUMBERS
  status: FILLED (VIDEO, via media) · rendered 2026-09-23T04:38:51.557619+00:00

## VERDICT (BVDT)

BVDT · ClaudeVerdictArtifact · 15.81s
  source: own (Remotion) — `./art scenes --check ClaudeVerdictArtifact` → RENDERABLE 16:9
  action: render ClaudeVerdictArtifact → media/BVDT.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BVDT.mp3
  props: artifactHeading, artifactLines, artifactTitle
    artifactHeading: When a model looks too good to be true, suspect leakage first — not last
    artifactLines: (6 lines)
      - Leakage: training touches info it won't have at prediction time.
      - It produces fake-perfect scores that collapse in production.
      - Split first — then scale, encode, and engineer only on training data.
      - For every feature ask: would I really have this at predict time?
      - If not, it's a leak — catch it before production does.
      - Watch the classics: after-the-fact features, full-data scaling, random time splits.
    artifactTitle: Data Leakage
  status: FILLED (VIDEO, via media) · rendered 2026-09-23T05:11:46.031320+00:00
  note: heading + line count were enlarged to clear a Gate V underfill MAJOR
        (45% → clean, min 55%). Narration unchanged. See QC-VERIFY.md note 6.

## YOUR TURN (BHTF)

BHTF · ClaudeComposerAsk · 16.34s
  source: own (Remotion) — `./art scenes --check ClaudeComposerAsk` → RENDERABLE 16:9
  action: render ClaudeComposerAsk → media/BHTF.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BHTF.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    command: # suspiciously great score? check your top feature
    folderLabel: @HumanitariansAI
    greeting: Your turn.
    output: (4 lines)
      - 1. Model score looks great — don't celebrate yet
      - 2. Take your most powerful feature
      - 3. Ask: available at predict time, in the real world?
      - 4. 'Only after the outcome' = your leak, caught early
    runningText: would I have this value at prediction time, for real?
    segment: Interrogate your best feature
    topic: YOUR TURN
  status: FILLED (VIDEO, via media) · rendered 2026-09-23T04:45:55.587733+00:00

## OUTRO (BOUT)

BOUT · HaiTitleOutro · 8.04s
  source: own (Remotion) — `./art scenes --check HaiTitleOutro` → RENDERABLE 16:9
  action: render HaiTitleOutro → media/BOUT.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BOUT.mp3
  props: handle, subline, title
    handle: @HumanitariansAI
    subline: AI/STEM Explainers — if it looks too good, suspect leakage. Thank you.
    title: Data Leakage
  status: FILLED (VIDEO, via media) · rendered 2026-09-23T04:50:42.540496+00:00
  note: uses HaiTitleOutro, NOT the OUTRO-LOCK'd ClaudeTitleOutro — that component
        hardcodes @NikBearBrown. SKIN LINT warns about this on every compile and the
        warning is expected. See QC-VERIFY.md note 2/3.
