# Carry the Couch, Week Nine — script (narration as rendered)

Voice: Kokoro `am_onyx` · Persona: Liam (in for Kriti)

Narration copied word for word from `narration_text` in [`beat_sheet.json`](beat_sheet.json).

### B00 · cold open
> Hello! This is Liam, in for Kriti, sharing the week nine update on the Carry the Couch project.

### B01 · overview (BLUF)
> Week nine hit the level one target, then took on every layout.

### B02 · body — v12 failures
> Most of version twelve's failures came at the very end: the couch reached the goal, then drifted while fixing its angle.

### B03 · body — v13 changes
> Version thirteen, trained from scratch, added a tolerance curriculum that tightens to official, a precision reward that can't be farmed, a hold near the goal, and value normalisation from the MAPPO paper.

### B04 · body — v13 result
> Level one jumped to ninety-five percent official, and ninety-four on hidden seeds never used before.

### B05 · body — cleanup
> Then cleanup: starts that never overlap, for any team size, and a calibration showing one agent can still move the twenty-kilogram couch. At a hundred, even teams struggle, so it stays at twenty for now.

### B06 · body — baseline
> A frozen-weights test across all five layouts and up to twelve agents showed where version thirteen breaks: ninety-two percent on the open floor with two agents, but near zero elsewhere, though bigger teams lift the wall and gate past fifty.

### B07 · body — L3 bug
> The corridor's zero was a bug: the couch started partly outside the arena, so no agent could get behind it.

### B08 · body — v15 lidar
> Agents also couldn't see walls. Version fifteen added lidar and trained on all five layouts: the corridor rose to eighty-nine percent, but the open floor fell to eleven, because it stopped steering.

### B09 · verdict
> Week nine: level one is solved, and lidar cracked the corridor.

### B10 · your turn handoff
> Your turn: 'Training on a mix of tasks made my agent forget a skill it had mastered. How do I add new tasks without losing the old one?'

### B11 · outro
> Carry the Couch, Week Nine. At Nik Bear Brown.
