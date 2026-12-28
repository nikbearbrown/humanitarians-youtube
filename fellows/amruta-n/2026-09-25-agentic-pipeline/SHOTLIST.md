# SHOTLIST — agentic-pipeline-week-2
# Typed work order per beat. Generated from beat_sheet.json (build 2026-09-24).
# 9/9 filled · 0 slates · locked total 163.39s (2:43).
# Durations are Kokoro audio ground truth (am_onyx), not estimates.

## COLD OPEN (B00)

B00 · ClaudeComposerAsk · 19.20s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B00.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B00.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: AGENTIC PIPELINE · SPRINT 2 · THE RESEARCH AGENT
    segment: Teaching an Agent When to Stop
    command: # the agentic part: an agent that gathers data on its own
  status: FILLED (VIDEO, via media)

## PROBLEM (B01)

B01 · ClaudeComposerAsk · 20.07s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B01.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B01.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE PROBLEM · AN AGENT THAT WON'T QUIT
    segment: Why 'stop' is the hard part
    command: # search → read → repeat ... forever? or invent data?
  status: FILLED (VIDEO, via media)

## ASK (B02)

B02 · ClaudeComposerAsk · 19.52s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/B02.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B02.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: THE ASK · A DECISION LOOP WITH A BRAKE
    segment: Plan → search → decide → loop or stop
    command: claude "build the agent as a LangGraph state machine with a hard stop"
  status: FILLED (VIDEO, via media)

## CODE (B03)

B03 · ClaudeCodeBeat · 19.07s
  source: own (Remotion)
  action: render ClaudeCodeBeat → media/B03.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B03.mp3
  props: code, title
    title: the agent's decide step — three ways to stop
  status: FILLED (VIDEO, via media)

## OUTPUT (B04)

B04 · ClaudeCodeBeat · 19.22s
  source: own (Remotion)
  action: render ClaudeCodeBeat → media/B04.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B04.mp3
  props: code, title
    title: the agent running — it escalates, then stops
  status: FILLED (VIDEO, via media)

## CHANGE (B05)

B05 · ClaudeCodeBeat · 19.29s
  source: own (Remotion)
  action: render ClaudeCodeBeat → media/B05.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-B05.mp3
  props: code, title
    title: the principle holds — even with an autonomous agent
  status: FILLED (VIDEO, via media)

## VERDICT (BVDT)

BVDT · ClaudeVerdictArtifact · 19.26s
  source: own (Remotion)
  action: render ClaudeVerdictArtifact → media/BVDT.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BVDT.mp3
  props: artifactHeading, artifactLines, artifactTitle
    artifactTitle: Teaching an Agent When to Stop
    artifactHeading: A real agent knows when to quit
  status: FILLED (VIDEO, via media)

## YOUR TURN (BHTF)

BHTF · ClaudeComposerAsk · 16.09s
  source: own (Remotion)
  action: render ClaudeComposerAsk → media/BHTF.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BHTF.mp3
  props: command, folderLabel, greeting, output, runningText, segment, topic
    topic: YOUR TURN
    segment: Ask when it stops
    command: # building/using an agent? don't ask 'can it act?'
  status: FILLED (VIDEO, via media)

## OUTRO (BOUT)

BOUT · HaiTitleOutro · 11.67s
  source: own (Remotion)
  action: render HaiTitleOutro → media/BOUT.mp4
  voice: am_onyx (kokoro) · audio: mp3/beat-BOUT.mp3
  props: handle, subline, title
    title: Teaching an Agent When to Stop
    handle: @HumanitariansAI
  status: FILLED (VIDEO, via media)
