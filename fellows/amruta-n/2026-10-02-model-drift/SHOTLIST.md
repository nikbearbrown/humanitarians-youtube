# SHOTLIST — model-drift
# Typed work order per beat. Generated from beat_sheet.json (build 2026-10-09).
# 8/8 to fill · 0 slates planned · locked total 135.64s (2:16).
# Durations are Kokoro audio ground truth (am_onyx), not estimates.

## COLD OPEN (B00)

B00 · ClaudeComposerAsk · 16.28s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B00.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B00.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: MODEL DRIFT · IT ROTS WHILE YOU DO NOTHING
    segment: AI/STEM Explainer
    command: # deployed, working — 6 months later, quietly worse. no code changed.
  status: PENDING (render via remotion_scenes.py)

## BLUF (B01)

B01 · ClaudeComposerAsk · 19.78s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B01.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B01.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE ONE-BREATH VERSION
    segment: BLUF
    command: # the model is frozen at training time; the world keeps moving
  status: PENDING (render via remotion_scenes.py)

## ILLUSTRATE (B02)

B02 · ClaudeComposerAsk · 20.50s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B02.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B02.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE TWO FLAVORS · DATA & CONCEPT DRIFT
    segment: Illustrate
    command: # data drift: the INPUTS change (new customer behavior)
  status: PENDING (render via remotion_scenes.py)

## MECHANISM (B03)

B03 · ClaudeCodeBeat · 19.22s
  source: own (Remotion)
  action: render ClaudeCodeBeat → media/B03.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B03.mp3
  props: code, title
    title: why drift slips past monitoring
  status: PENDING (render via remotion_scenes.py)

## CONSEQUENCE (B04)

B04 · ClaudeComposerAsk · 19.18s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B04.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B04.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE CONSEQUENCE · EROSION, NOT A CRASH
    segment: Consequence
    command: # no crash, no alert — just a slow decline you get used to
  status: PENDING (render via remotion_scenes.py)

## VERDICT (BVDT)

BVDT · ClaudeVerdictArtifact · 17.07s
  source: own (Remotion)
  action: render ClaudeVerdictArtifact → media/BVDT.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BVDT.mp3
  props: artifactHeading, artifactLines, artifactTitle
    artifactTitle: Drift: Why Your Model Gets Worse While You Do Nothing
    artifactHeading: Shipping is the start of a model's life, not the end
  status: PENDING (render via remotion_scenes.py)

## YOUR TURN (BHTF)

BHTF · ClaudeComposerAsk · 16.68s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/BHTF.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BHTF.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: YOUR TURN
    segment: Check if it's still right
    command: # old production model? don't check uptime — check correctness
  status: PENDING (render via remotion_scenes.py)

## OUTRO (BOUT)

BOUT · HaiTitleOutro · 6.93s
  source: own (Remotion)
  action: render HaiTitleOutro → media/BOUT.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BOUT.mp3
  props: handle, subline, title
    title: Drift: Why Your Model Gets Worse While You Do Nothing
    handle: @HumanitariansAI
  status: PENDING (render via remotion_scenes.py)
