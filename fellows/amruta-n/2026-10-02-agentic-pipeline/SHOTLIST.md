# SHOTLIST — agentic-pipeline-week-3
# Typed work order per beat. Generated from beat_sheet.json (build 2026-10-04).
# 9/9 to fill · 0 slates planned · locked total 184.94s (3:05).
# Durations are Kokoro audio ground truth (am_onyx), not estimates.

## COLD OPEN (B00)

B00 · ClaudeComposerAsk · 21.08s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B00.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B00.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: AGENTIC PIPELINE · SPRINT 3 · LLM EXTRACTION
    segment: Teaching a Model to Read the News
    command: # raw headline -> precise, typed signal
  status: PENDING (render via remotion_scenes.py)

## PROBLEM (B01)

B01 · ClaudeComposerAsk · 21.61s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B01.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B01.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE PROBLEM · A HEADLINE ISN'T A SIGNAL
    segment: From vague text to structured meaning
    command: # every gathered headline: tagged generically as 'news_mention'
  status: PENDING (render via remotion_scenes.py)

## ASK (B02)

B02 · ClaudeComposerAsk · 22.25s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B02.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B02.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE ASK · EXTRACT, DON'T DECIDE
    segment: The model structures; the human judges
    command: claude "use an LLM to extract typed signals — but keep the human gate"
  status: PENDING (render via remotion_scenes.py)

## CODE (B03)

B03 · ClaudeCodeBeat · 20.46s
  source: own (Remotion)
  action: render ClaudeCodeBeat → media/B03.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B03.mp3
  props: code, title
    title: the extraction schema — typed, not free text
  status: PENDING (render via remotion_scenes.py)

## OUTPUT (B04)

B04 · ClaudeCodeBeat · 29.11s
  source: own (Remotion)
  action: render ClaudeCodeBeat → media/B04.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B04.mp3
  props: code, title
    title: the model reading real headlines (real output)
  status: PENDING (render via remotion_scenes.py)

## CHANGE (B05)

B05 · ClaudeCodeBeat · 21.59s
  source: own (Remotion)
  action: render ClaudeCodeBeat → media/B05.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B05.mp3
  props: code, title
    title: the line that keeps it honest
  status: PENDING (render via remotion_scenes.py)

## VERDICT (BVDT)

BVDT · ClaudeVerdictArtifact · 18.99s
  source: own (Remotion)
  action: render ClaudeVerdictArtifact → media/BVDT.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BVDT.mp3
  props: artifactHeading, artifactLines, artifactTitle
    artifactTitle: Teaching a Model to Read the News
    artifactHeading: Let the LLM read — keep the decision human
  status: PENDING (render via remotion_scenes.py)

## YOUR TURN (BHTF)

BHTF · ClaudeComposerAsk · 19.14s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/BHTF.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BHTF.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: YOUR TURN
    segment: Reading, or deciding?
    command: # putting an LLM in a workflow? ask: reading or deciding?
  status: PENDING (render via remotion_scenes.py)

## OUTRO (BOUT)

BOUT · HaiTitleOutro · 10.71s
  source: own (Remotion)
  action: render HaiTitleOutro → media/BOUT.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BOUT.mp3
  props: handle, subline, title
    title: Teaching a Model to Read the News
    handle: @HumanitariansAI
  status: PENDING (render via remotion_scenes.py)
