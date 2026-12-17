Project manager: Shilpa V.

# November 9–15, 2026

**Project:** Relief Dispatch (the RL Environment project)  
**Author:** Poojith K.  
**Status:** Backfill prepared December 4, 2026

## Work and results

I reproduced the initial model scores from the saved episode records and ran scripted dispatch policies on the same worlds. I checked when impossible requests became detectable and found that the missed cases first became impossible on their deadline tick. I then built the runner for the follow-up study, verified the interim episode scores and documented which comparisons could enter the preregistered analysis. At the end of the week, the pushed updates looked promising in a subset of complete comparisons, and a repeat using the same settings scored differently. The interim findings were descriptive while the preregistered analysis was pending. [Initial implementation and replay viewer, private team PR #19](https://github.com/Nenyax-AI/team-work/pull/19) and [follow-up runner and interim update, private team PR #22](https://github.com/Nenyax-AI/team-work/pull/22)

## Team presentation and source submissions

On November 12, I presented Relief Dispatch at the team meeting. I walked through a recorded replay of a dispatch shift and ran a shorter Qwen shift live so the team could see the model’s decisions as they appeared in the viewer. [Dated retrospective process note](FRICTIONAL.md).

On November 15, I submitted source for “ReAct v2” and “Relief Dispatch week two.” The ReAct explainer uses a fictional room-scheduling example to show how observations inform the next action. The Relief Dispatch update covers the first model runs and early follow-up results, including the limitation of drawing conclusions from one run. [Public video source PR #405](https://github.com/nikbearbrown/humanitarians-youtube/pull/405) · [Video playback folder](https://drive.google.com/drive/folders/1a6qficdkK4hhBwQk3d8hYRQUoLMdi93g)

## Next step

Complete the preregistered analysis using eligible complete comparisons and report the reruns separately as descriptive evidence.
