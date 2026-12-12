# 11b · Art direction

> `/gdd w4` · SILENT MODE · revision 1 · 2026-12-11
> Gate systems unsigned at time of writing.
> No `design/GAME-BRIEF.md`, pillars (`v2`), or PX Goals (`v4`) exist yet; every
> design reason below that would cite a pillar or PX-xx is an `[ASSUMPTION]`.
> No Godot project exists yet (no `project.godot`, no scenes), so there is no
> in-engine capture.

**State of the art.** Art exists only as placeholders. The three PNGs under
`assets/img/` are each a 64×64 solid fill of `#C87828` with no shape in them, and
`assets/glb/robot.glb` is a 3-byte file that is not a valid GLB. The rules below
are therefore the target the next generation pass builds to; the table at the end
describes what is actually on disk.

## Visual style

- **Style:** flat-color 2D, top-down orthographic, one object per grid tile,
  128×128 px per tile at 1080p. `[ASSUMPTION]` The ledger prompts point both ways:
  "flat colors" for the crate (2D), but a "3/4 view" robot that was then sent to
  Tripo3D for a GLB (3D). 2D is chosen here because a crate-pushing puzzle is read
  as a grid, and a 2D tile set is cheaper to keep consistent. The 2D-vs-3D call is
  logged in `design/decisions.md` (D-01).
- **Camera:** fixed top-down, whole puzzle on screen, no scrolling inside a level.
  `[ASSUMPTION]`
- **Design reason:** the player must read the whole board state at a glance to plan
  pushes; a fixed flat grid view is what lets them do it. Serves the proposed PX
  goal "I can see the solution before I make it" (`[ASSUMPTION]`, pending `v4`).

### Readability pairs (micro loop: look, plan, push)

| Pair the player must tell apart | Separating cue | Today (placeholders) |
|---|---|---|
| Robot vs crate | Shape (round-cornered body with a cyan eye vs square crate with plank lines) and value (grey 237 vs 135) | Fails: identical `#C87828` squares |
| Crate vs wall | Value (135 vs 31) and wall edge highlight | Fails: no wall asset exists |
| Wall vs floor | Shape: walls are raised, with a 1-tile `#5A616B` top edge; value alone is weak (contrast 1.6:1) | Fails: no wall or floor tile exists |
| Goal tile vs floor | Shape (ring marker inset in the tile) and color | Fails: no goal asset exists |
| Crate on goal vs crate off goal | Value (135 → 195) plus a shape change (lit band across the crate) | Fails: no state art exists |
| Background vs play area | Play area is the only region with tiles; background is dimmed and has no grid | Fails: `bg.png` is the same color as the robot and crate |

## Palette

All values `[ASSUMPTION]` except the crate, which keeps the one color already on
disk. Grey is Rec.601 luma (0–255); contrast is against the floor.

| Name | Hex | Job | Grey | Contrast vs floor |
|---|---|---|---|---|
| Robot body | `#E8EEF2` | Player | 237 | 9.1:1 |
| Robot accent | `#22B8CF` | Player (eye, facing indicator) | 142 | 4.5:1 |
| Crate | `#C87828` | Interactive (pushable) — `[OBSERVED]` in all three PNGs | 135 | 3.1:1 |
| Crate on goal | `#F2C14E` | Interactive, solved state | 195 | 6.3:1 |
| Goal marker | `#3FB950` | Interactive (target) | 137 | 4.2:1 |
| Floor | `#3A3F47` | Background (walkable) | 62 | — |
| Wall | `#1C1F24` | Background (blocking) | 31 | 1.6:1 |
| Wall edge | `#5A616B` | Background (wall top highlight) | 96 | 1.7:1 |
| Outline | `#14161A` | All sprites, 4 px at 128 px tile | 22 | — |
| UI text | `#F5F5F5` | UI | 245 | 9.7:1 |
| UI accent | `#FFCC33` | UI (move counter, buttons) | 202 | 7.0:1 |

- **Player vs background:** robot body 237 on floor 62, 9.1:1. Passes.
- **Greyscale check:** crate (135) and goal marker (137) are the same grey, so the
  goal must be carried by shape (a ring inset in the floor, never a filled square).
  Wall (31) vs floor (62) is weak; the wall edge highlight and raised silhouette carry it.
- **Color alone carries meaning:** crate orange vs goal green is a red–green pair
  and both share a grey value. Flag against the colorblind modes in `uiux`
  (`design/sections/16-uiux.md` does not exist yet). Crate-on-goal must change shape
  as well as color.

## References

All `[ASSUMPTION]`, chosen for the genre; the user has not named references.

| Work | Element taken | NOT taken |
|---|---|---|
| *Sokoban* (Thinking Rabbit, 1982) | One object per tile; board fully visible; the crate/goal/wall vocabulary | Monochrome tiles; the warehouse-keeper character |
| *Baba Is You* (Hempuli, 2019) | Bright flat sprites on a dark, quiet floor; nothing on the floor competes with interactive pieces | The hand-drawn wobble animation and line style: a living artist's signature, a `p4` risk |
| *Patrick's Parabox* (Patrick Traynor, 2022) | Solid color blocks with a single dark outline weight; solved state shown by a value change | Recursive box-in-box framing; its pastel palette |

## The art itself

Every image the project has is embedded below. None is an in-engine capture.

| Asset | Image | Label | What it shows |
|---|---|---|---|
| Robot (player) | ![robot](../../assets/img/robot.png) | CONCEPT / MOCK-UP | 64×64 solid `#C87828` fill; no robot in it |
| Crate (interactive) | ![crate](../../assets/img/crate.png) | CONCEPT / MOCK-UP | 64×64 solid `#C87828` fill; identical to the robot file |
| Warehouse background | ![bg](../../assets/img/bg.png) | CONCEPT / MOCK-UP | 64×64 solid `#C87828` fill; identical to both above |
| Robot 3D model | `assets/glb/robot.glb` (not an image) | — | 3-byte file containing the text `glb`; not loadable |
| Hazard or enemy | none | — | A crate-pushing puzzle may have none; walls are the obstacle and have no art yet |
| UI screen | none | — | No UI exists |
| Key art | none | — | — |

## Sources and licenses

Rows from `python3 .claude/skills/asset-gen/tools/asset_gen.py ledger`, run
2026-12-11. License and hand edits filled by hand. All four assets are generated
art and are labelled as generated here, in any pitch, and in the credits.

| Asset | Source | Tool or model | Provider | License | Credit line | Hand edits | Cost |
|---|---|---|---|---|---|---|---|
| assets/img/crate.png | generated | grok-imagine-image | xAI | UNKNOWN | Generated with grok-imagine-image (xAI) | File on disk is 64×64 solid `#C87828`, not the 1K image the ledger records; changed after generation, by whom unknown | 2¢ |
| assets/img/robot.png | generated | gemini-3.1-flash-image-preview | Google | UNKNOWN | Generated with gemini-3.1-flash-image-preview (Google) | File on disk is 64×64 solid `#C87828`, not the 1K image the ledger records; changed after generation, by whom unknown | 7¢ |
| assets/glb/robot.glb | generated | tripo3d v3.1-20260211 | Tripo3D | UNKNOWN | Generated with tripo3d v3.1-20260211 (Tripo3D) | File on disk is 3 bytes and not a valid GLB; changed after generation or never written, unknown | 30¢ |
| assets/img/bg.png | generated | gemini-3.1-flash-image-preview | Google | UNKNOWN | Generated with gemini-3.1-flash-image-preview (Google) | File on disk is 64×64 solid `#C87828`, not the 2K 16:9 image the ledger records; changed after generation, by whom unknown | 10¢ |

Total spend: 51¢ across 5 paid calls. One recorded file (`assets/img/bg_draft.png`)
is no longer on disk and is left out of the table; its 2¢ is in the total. No
hand-made, third-party, or engine-default art exists in the project.

Every license is UNKNOWN, so nothing in this table ships until the provider's
terms are confirmed: logged as D-02 to D-04 in `design/decisions.md`.

## Consistency rules

These are the L4 art acceptance criteria for `p3`.

1. **Grid and density:** every gameplay sprite is authored for a 128×128 px tile,
   generated at 1K and downscaled once; no sprite is shown at a different scale
   from its neighbours.
2. **Proportions:** crate fills 85% of its tile; robot fills 70% and is never
   taller than the crate; goal ring fits within the inner 60% of the floor tile.
3. **Outline:** one outline weight, 4 px `#14161A` at 128 px, on robot and crate;
   floor and goal marker have no outline.
4. **Light direction:** top-left, one highlight step and one shadow step per
   object; no gradients, no cast shadows on the floor.
5. **Palette:** only the hex values in the palette table; a new color is a design
   change to this section, not an artist's choice.
6. **Facing:** robot is generated facing one direction and flipped/rotated at
   runtime (generators do not reliably honour left/right).

## Zelda's notes

- I'm writing art rules for a game with no brief, no pillars, and no PX Goals.
  The design reasons above are mine, not yours. Run `/gdd v1` before you trust
  this section; it will change the "why" column more than the "what".
- The asset files don't match the ledger. The ledger records 1K and 2K images and
  a completed Tripo3D model; the disk holds three identical 64×64 orange squares
  and a 3-byte stub. Either the files were swapped for placeholders after
  generation, or the outputs were lost. Until someone says which, the ledger's
  cost is real and the art is not. This is D-05.
- You paid 30¢ for a 3D robot and 2D sprites for everything else. That is either
  a mixed 2D/3D game nobody has written down, or a wasted call. Decide D-01 before
  the next generation pass, because it decides whether every remaining asset is a
  PNG or a GLB.
- Crate orange vs goal green, at the same grey value, is the classic red–green
  trap in a puzzle game where "is this crate on its goal?" is the win condition.
  The shape cue is not optional.
- The robot is not in the readability pairs as "hazard vs safe ground" because a
  pure Sokoban has no hazards. If you add any, they need their own row and their
  own palette entry before they get art.
