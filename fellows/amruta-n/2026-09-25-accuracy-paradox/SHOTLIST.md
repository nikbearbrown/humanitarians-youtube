# SHOTLIST — accuracy-paradox
# Typed work order per beat. Generated from beat_sheet.json (build 2026-09-25).
# 8/8 filled · 0 slates · locked total 133.06s (2:13).
# Durations are Kokoro audio ground truth (am_onyx), not estimates.

## COLD OPEN (B00)

B00 · ClaudeComposerAsk · 19.18s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B00.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B00.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE ACCURACY PARADOX · 99% AND USELESS
    segment: AI/STEM Explainer
    command: # fraud detector, 99% accuracy, one line: always say 'not fraud'
  status: FILLED (VIDEO, via media)

## BLUF (B01)

B01 · ClaudeComposerAsk · 17.58s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B01.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B01.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE ONE-BREATH VERSION
    segment: BLUF
    command: # accuracy = fraction correct — dominated by the common class
  status: FILLED (VIDEO, via media)

## ILLUSTRATE (B02)

B02 · ClaudeCodeBeat · 17.92s
  source: own (Remotion)
  action: render ClaudeCodeBeat → media/B02.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B02.mp3
  props: code, title
    title: precision vs. recall — the honest metrics
  status: FILLED (VIDEO, via media)

## MECHANISM (B03)

B03 · ClaudeComposerAsk · 18.90s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B03.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B03.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE TRADE-OFF · NO FREE LUNCH
    segment: Mechanism
    command: # flag more → catch more (recall↑) but more false alarms (precision↓)
  status: FILLED (VIDEO, via media)

## CONSEQUENCE (B04)

B04 · ClaudeComposerAsk · 19.69s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B04.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B04.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE CONSEQUENCE · THE METRIC IS A DECISION
    segment: Consequence
    command: # cancer screen → favor recall; spam filter → favor precision
  status: FILLED (VIDEO, via media)

## VERDICT (BVDT)

BVDT · ClaudeVerdictArtifact · 15.68s
  source: own (Remotion)
  action: render ClaudeVerdictArtifact → media/BVDT.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BVDT.mp3
  props: artifactHeading, artifactLines, artifactTitle
    artifactTitle: Why 99% Accuracy Can Be a Terrible Model
    artifactHeading: One big number can hide total failure
  status: FILLED (VIDEO, via media)

## YOUR TURN (BHTF)

BHTF · ClaudeComposerAsk · 16.47s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/BHTF.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BHTF.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: YOUR TURN
    segment: Ignore accuracy, check recall
    command: # great accuracy? find the rare class, then check recall on it
  status: FILLED (VIDEO, via media)

## OUTRO (BOUT)

BOUT · HaiTitleOutro · 7.64s
  source: own (Remotion)
  action: render HaiTitleOutro → media/BOUT.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BOUT.mp3
  props: handle, subline, title
    title: Why 99% Accuracy Can Be a Terrible Model
    handle: @HumanitariansAI
  status: FILLED (VIDEO, via media)
