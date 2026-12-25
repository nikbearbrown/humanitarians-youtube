# How panels are generated in Illustrae (study notes)

Illustrae turns each storyboard image prompt into a flat, professional 2D
scientific-illustration panel: solid fills, thin clean outlines, no gradients, no 3D,
white background.

## The base-asset + edit workflow
Illustrae has **no memory between separate generations**, so:
1. Design ONE canonical base asset (for Figure 20: a navy DNA double helix across a
   split canvas) and generate it once. Save it with a versioned name.
2. Write every panel prompt as an **edit of that base asset**, never as a reference to
   another panel. Each prompt must stand on its own.
3. Because every panel starts from the same base, the shared element stays consistent
   and only what is being taught in that panel changes.

## Fixed visual vocabulary
Same shape and colour for the same concept in every panel; once a colour is assigned to
a concept it is never reused for anything else in that figure. This is how a viewer
tracks an element across panels without a label.

## Export
- Landscape; the target is 1920×1080 (exports have come out around 1696×1200, which
  the toolkit pads rather than crops, so it is acceptable).
- Name exports in panel order (`Image1.png` …). Illustrae sometimes exports generic names
  (`UC.png`, `UC(1).png` …) in an order that does NOT match the panels; match them by
  looking at each image.

## Revising a panel later
Save the new file with a distinguishing name and note which panel it replaces.

## Screenshots
- `screenshots/illustrae-workspace.png`: the Illustrae workspace
- `screenshots/illustrae-edit-style.png`: the edit dialog with Style options
(Captured on 2026-11-05 for the handoff videos; included here because they show the tool
as I learned it.)

⟪TODO⟫ what you tried in Illustrae this week: test prompts, what surprised you.
